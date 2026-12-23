#!/usr/bin/env python3
"""ESV v3, gold-free, built stage by stage (design: results/analysis/esv_bottleneck_analysis.md).

Starts from the first k CoT samples (common.K, default 8; --k 4 for the original budget) in the solver's
records.json; no new samples. Per instance:
  stage 1     group the k CoT answers into distinct candidates. If they all agree (fewer than 2 readable candidates),
              keep the CoT majority answer: no call.
  stages 2-4  one call (T = 0) on the distinct candidates, one representative solution each, in order of first
              appearance and without vote counts: per candidate the strategy, its bindings to the problem text
              (MATCHES / MISMATCH), the method's conditions (HOLDS / VIOLATED), then the divergence point, then SOUND or
              FLAWED with the failure type (BINDING / METHOD / COMPUTATION), the first flawed step and the corrected fact.
  decision    (code, no call) a candidate counts as SOUND only if its verdict is SOUND and it lists no MISMATCH and no
              VIOLATED. Exactly one SOUND -> choose it; several -> the one with most votes (then the initial answer);
              none -> stage 4, NOT BUILT YET: the initial answer is kept.
  usc         control, Universal Self-Consistency: the same disagreeing instances, all k samples (duplicates
              included), one "select the most consistent response" call. USC asks the SOLVER, not the verifier, so
              it is run only in the self-verify condition; with --verifier-model its arm is marked `skipped` and left
              unscored, and analyze_esv3.py reads it from esv3_records.json instead.
The gold answer is used only to score the final answers and the candidates (for the report), never in a decision.

Output: results/<benchmark>/verification/<solver>/<checker>.k8.json (k = 4: <checker>.json, the original files,
which a k = 8 run never touches). Report: analysis/audit_eq2.py.

Run (from the repo root):
  python experiments/run_esv3.py --limit-pairs 30      # dev pilot, the three current solvers
  python experiments/run_esv3.py --limit-pairs 60 --verifier-model openai/gpt-oss-120b   # independent-verifier test
                                                       # (writes esv3_records.<verifier>.json next to the self-verify file)
  python experiments/run_esv3.py --benchmark math500 --verifier-model openai/gpt-oss-120b --models <small solvers>
"""

import argparse
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import common  # noqa: E402
from common import (  # noqa: E402
    SOLVER_MODELS, answers_match, final_fields, load_json, majority_answer, make_client, modal_index,
    model_slug, normalize_answer, reasoning_setting, save_json, score_answer, utc_now, verdict_value,
)
import method_prompts as mp  # noqa: E402
import run_methods as rm  # noqa: E402

# Bump when a prompt or sampling setting changes: resume only reuses records of the same version.
V3_VERSION = "jee_esv3_v1_2026-11-03"
# The decision is recomputed from the stored verdicts on every load, so changing it needs no calls.
DECISION_RULE = "stages1-3_strict_v1_2026-11-03"
METHODS = ("esv3", "usc", "judge_select")  # judge_select only when --judge-select was passed


def candidates_of(cot: List[Dict[str, Any]], answer_format: str) -> List[Dict[str, Any]]:
    """Distinct readable CoT answers in order of first appearance, with their vote counts."""
    initial = majority_answer([s["normalized_answer"] for s in cot], answer_format)
    out: List[Dict[str, Any]] = []
    for i, s in enumerate(cot):
        a = s["normalized_answer"]
        if a is None:
            continue
        for c in out:
            if answers_match(c["normalized"], a, answer_format):
                c["votes"] += 1
                break
        else:
            out.append({"normalized": a, "answer": s["answer"], "votes": 1, "sample_index": i})
    for c in out:
        c["is_initial"] = answers_match(c["normalized"], initial, answer_format)
    return out


def parse_checks(parsed: Dict[str, str], n: int) -> List[Dict[str, Any]]:
    out = []
    for i in range(1, n + 1):
        get = lambda name: parsed.get(f"s{i}_{name}", "") or ""
        out.append({
            "verdict": verdict_value(get("verdict"), ("FLAWED", "SOUND")),
            "failure_type": verdict_value(get("failure_type"), ("COMPUTATION", "BINDING", "METHOD")),
            "matches": len(re.findall(r"\bMATCHES\b", get("bindings").upper())),
            "mismatches": len(re.findall(r"\bMISMATCH(?:ES)?\b", get("bindings").upper())),
            "holds": len(re.findall(r"\bHOLDS\b", get("conditions").upper())),
            "violations": len(re.findall(r"\bVIOLATED\b", get("conditions").upper())),
            "flawed_step": get("flawed_step"),
            "corrected_fact": get("corrected_fact"),
        })
    return out


def is_sound(check: Dict[str, Any], strict: bool = True) -> bool:
    """SOUND as the prompt defines it: the verdict, and (strict) no MISMATCH binding and no VIOLATED condition."""
    return check["verdict"] == "SOUND" and (not strict or (check["mismatches"] == 0 and check["violations"] == 0))


def decide(candidates: List[Dict[str, Any]], checks: List[Dict[str, Any]], strict: bool = True) -> Tuple[str, Optional[int]]:
    """(decision, index of the chosen candidate or None = keep the initial answer). Pure: no gold, no calls."""
    if len(candidates) < 2:
        return "unanimous", None
    if not checks or all(c["verdict"] is None for c in checks):
        return "unreadable", None
    sound = [i for i, c in enumerate(checks) if is_sound(c, strict)]
    if len(sound) == 1:
        return "one_sound", sound[0]
    if sound:
        return "several_sound", max(sound, key=lambda i: (candidates[i]["votes"], candidates[i]["is_initial"], -i))
    return "none_sound", None  # stage 4 (diagnosis-driven repair) is not built yet


def usc_choice(call: Optional[Dict[str, Any]], cot: List[Dict[str, Any]],
               answer_format: Optional[str] = None) -> Tuple[Optional[int], Optional[str]]:
    """USC's selection, as (index, how). Solvers answer this tag two ways: with the response label (1..n) as asked,
    or with the selected answer's VALUE ("35"), because the original tag label was ambiguous. A value identifies a
    response just as unambiguously, so it is honoured and recorded as such rather than discarded.

    how: "label" | "value" | "ambiguous" (reads as both a label and an answer value, and they disagree) |
         "unresolved" (neither; USC made no usable selection and the caller falls back to the initial answer).
    """
    if not call:
        return None, None
    raw = (((call.get("parsed") or {}).get("selected_response")) or "").strip()
    match = re.search(r"\d+", raw)
    index = int(match.group(0)) - 1 if match else -1
    by_label = index if 0 <= index < len(cot) else None
    by_value = None
    if answer_format and raw:
        picked = normalize_answer(raw, answer_format)
        hits = [i for i, s in enumerate(cot) if s["normalized"] and picked
                and answers_match(picked, s["normalized"], answer_format)]
        # Several samples giving that answer is not ambiguity: they are the same selection.
        if hits and all(answers_match(cot[i]["normalized"], cot[hits[0]]["normalized"], answer_format) for i in hits):
            by_value = hits[0]
    if by_label is None:
        return (by_value, "value") if by_value is not None else (None, "unresolved")
    if by_value is None or answers_match(cot[by_label]["normalized"], cot[by_value]["normalized"], answer_format):
        return by_label, "label"
    return by_label, "ambiguous"  # the tag asked for a label, so the label wins; reported separately


USC_SKIPPED = "not run in this condition: USC is a solver-only control, measured in esv3_records.json"


def judge_choice(call: Optional[Dict[str, Any]], candidates: List[Dict[str, Any]],
                 answer_format: Optional[str] = None) -> Tuple[Optional[int], Optional[str]]:
    """The judge-select control's pick, as (index into candidates, how). Mirrors usc_choice, over the SAME distinct
    candidates ESV saw rather than over the k raw samples, and with one extra outcome: the prompt lets the judge
    reject every candidate, so an explicit NONE is a decision, not a parse failure.

    how: "none" (declined every candidate - the counterpart of ESV's `none_sound`) | "label" | "value" |
         "ambiguous" | "unresolved" (no usable selection; the caller falls back to the initial answer).
    Only "none" and "unresolved" keep the initial answer, and they are reported apart because they mean
    opposite things: a judgement that nothing holds up, versus no judgement at all.
    """
    if not call:
        return None, None
    raw = (((call.get("parsed") or {}).get("selected_solution")) or "").strip()
    if re.fullmatch(r"(?i)\s*none\.?\s*", raw):
        return None, "none"
    match = re.search(r"\d+", raw)
    index = int(match.group(0)) - 1 if match else -1
    by_label = index if 0 <= index < len(candidates) else None
    by_value = None
    if answer_format and raw:
        picked = normalize_answer(raw, answer_format)
        hits = [i for i, c in enumerate(candidates) if c["normalized"] and picked
                and answers_match(picked, c["normalized"], answer_format)]
        by_value = hits[0] if len(hits) == 1 else None  # candidates are distinct, so a value names at most one
    if by_label is None:
        return (by_value, "value") if by_value is not None else (None, "unresolved")
    if by_value is None or by_label == by_value:
        return by_label, "label"
    return by_label, "ambiguous"  # the tag asked for a label, so the label wins; reported separately


def redecide(record: Dict[str, Any]) -> Dict[str, Any]:
    """Recomputes both finals from the stored calls under DECISION_RULE (no calls)."""
    fmt_, gold, init = record["answer_format"], record["gold"], record["initial"]
    cands = record["candidates"]
    e = record["methods"]["esv3"]
    e["decision"], e["chosen"] = decide(cands, e["checks"])
    e.update(final_fields(gold, fmt_, init, cands[e["chosen"]]["answer"] if e["chosen"] is not None else None))
    u = record["methods"]["usc"]
    # USC is a solver-only control: it shows the solver its own samples and has no verifier, so run_esv3.py runs it
    # only in the self-verify condition. In an independent-verifier record the arm is ABSENT, which is not the same
    # as "USC kept the initial answer" - scoring it as the initial answer would silently report CoT maj@k as USC
    # (the initial answer IS the modal sample). Disagreeing instances with no call in a verifier record are left
    # unscored; unanimous ones keep the answer in every condition, so they stay scored.
    if u.get("skipped") or (record.get("verifier_model") and u["call"] is None and len(cands) >= 2):
        u["skipped"] = USC_SKIPPED
        u.update(chosen_sample=None, final_answer=None, final_normalized=None, final_correct=None, changed=False)
    else:
        pick, how = usc_choice(u["call"], record["cot_answers"], fmt_)
        u["chosen_sample"], u["selection"] = pick, how
        # `unresolved` keeps the initial answer, which is USC's documented fallback - but it makes USC look exactly
        # like CoT maj@k, so analyze_esv3.py reports the rate instead of letting it pass unseen.
        u.update(final_fields(gold, fmt_, init, record["cot_answers"][pick]["answer"] if pick is not None else None))
    # The judge-select control is opt-in (--judge-select), so most records simply do not carry the arm.
    j = record["methods"].get("judge_select")
    if j is not None:
        pick, how = judge_choice(j["call"], cands, fmt_)
        j["chosen"], j["selection"] = pick, how
        j.update(final_fields(gold, fmt_, init, cands[pick]["answer"] if pick is not None else None))
    record["decision_rule"] = DECISION_RULE
    return record


class V3Runner(rm.Runner):
    # None = self-verification (the solver checks its own candidates). Set to another model to test whether an
    # independent checker separates right from wrong candidates better than the solver itself does.
    verifier_model: Optional[str] = None
    verifier_reasoning: Optional[Dict[str, Any]] = None
    judge_select: bool = False  # also run the judge-select control, on the same candidates and the same checker

    def checker_call(self, stage: str, prompt: str, fields: List[str], required: List[str]) -> Dict[str, Any]:
        """One call to whichever model is checking in this condition: the solver, or --verifier-model. ESV and the
        judge-select control share it, so the two arms differ only by their prompt."""
        if not self.verifier_model:
            return self.solver(stage, prompt, fields, required)
        call = rm.call_stage(self.client, self.verifier_model, stage, prompt, fields, required,
                             self.verifier_reasoning, common.solver_max_tokens())
        if rm.is_api_failure(call):
            raise rm.ApiFailure(f"{stage}[{self.verifier_model}]: {call['errors'][-1] if call['errors'] else 'api error'}")
        return call

    def verify_call(self, prompt: str, fields: List[str], required: List[str]) -> Dict[str, Any]:
        return self.checker_call("esv3_verify", prompt, fields, required)

    def judge_call(self, inst: Dict[str, Any], solutions: List[Dict[str, str]]) -> Dict[str, Any]:
        fields = list(mp.judge_select_fields(len(solutions)))
        return self.checker_call("judge_select", mp.build_judge_select_prompt(inst, solutions),
                                 fields, ["selected_solution"])

    @staticmethod
    def solutions_for(cands: List[Dict[str, Any]], cot: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """One representative solution per distinct candidate, in order of first appearance. Shared by the ESV
        prompt and the judge-select control so both see byte-identical candidate text."""
        return [{"reasoning": cot[c["sample_index"]]["parsed"].get("reasoning", ""), "answer": c["answer"]} for c in cands]

    def add_judge_select(self, record: Dict[str, Any], inst: Dict[str, Any],
                         cot: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Add the judge-select arm to a record that already has its ESV verification call, without repeating it.
        Unanimous instances need no call: every method keeps the majority answer there."""
        cands = record["candidates"]
        call = self.judge_call(inst, self.solutions_for(cands, cot)) if len(cands) >= 2 else None
        record["methods"]["judge_select"] = {"call": call}
        return redecide(record)

    def run(self, inst: Dict[str, Any], cot: List[Dict[str, Any]]) -> Dict[str, Any]:
        fmt_ = inst["answer_format"]
        chosen = modal_index([s["normalized_answer"] for s in cot], fmt_)
        start = score_answer(cot[chosen]["answer"], inst["gold"], fmt_)
        initial = {"context_sample": chosen, "answer": cot[chosen]["answer"], "normalized": start["normalized_answer"],
                   "correct": start["correct"]}
        cands = candidates_of(cot, fmt_)
        verify = usc = judge = None
        checks: List[Dict[str, Any]] = []
        if len(cands) >= 2:
            solutions = self.solutions_for(cands, cot)
            fields = list(mp.v3_verify_fields(len(cands)))
            verify = self.verify_call(mp.build_v3_verify_prompt(inst, solutions), fields,
                                      [f"s{i}_verdict" for i in range(1, len(cands) + 1)])
            checks = parse_checks(verify["parsed"], len(cands))
            if self.judge_select:
                judge = self.judge_call(inst, solutions)
            if not self.verifier_model:  # USC stays a self-model control; rerunning it would just duplicate records
                responses = [{"reasoning": s["parsed"].get("reasoning", ""), "answer": s["answer"]} for s in cot]
                usc = self.solver("usc", mp.build_usc_prompt(inst, responses), list(mp.USC_FIELDS), ["selected_response"])
        for c in cands:  # for the report only: scored after every call is made
            c["correct"] = score_answer(c["answer"], inst["gold"], fmt_)["correct"]
        record = {
            "instance_id": inst["instance_id"], "pair_id": inst["pair_id"], "problem_type": inst["problem_type"],
            "perturbation_type": inst["perturbation_type"], "answer_format": fmt_, "gold": inst["gold"],
            "model": self.model, "verifier_model": self.verifier_model, "version": V3_VERSION, "k": len(cot),
            "initial": initial, "candidates": cands,
            "cot_answers": [{"answer": s["answer"], "normalized": s["normalized_answer"]} for s in cot],
            "methods": {"esv3": {"call": verify, "checks": checks},
                        "usc": {"call": usc, **({"skipped": USC_SKIPPED} if self.verifier_model and len(cands) >= 2 else {})},
                        **({"judge_select": {"call": judge}} if self.judge_select else {})},
        }
        return redecide(record)


def run_model(client, model: str, pairs: List[Dict[str, Any]], args) -> None:
    k = common.K
    base = (load_json(common.records_path(model), {}) or {}).get("instances", {})
    vslug = model_slug(args.verifier_model) if args.verifier_model else None
    path = common.verification_path(model, args.verifier_model)
    saved = (load_json(path, {}) or {}).get("instances", {})
    instances = [rm.make_instance(p, kind) for p in pairs for kind in ("original", "perturbed")]
    by_id = {i["instance_id"]: i for i in instances}
    # A record is reusable only if it was built from the same k samples: its candidates and vote split depend on k.
    records = {iid: redecide(r) for iid, r in saved.items() if r.get("version") == V3_VERSION and iid in by_id
               and len(r.get("cot_answers") or []) == k}
    untouched = {iid: r for iid, r in saved.items() if iid not in by_id}
    cot_k = {iid: common.first_k((base.get(iid) or {}).get("samples", {}).get("cot"), k) for iid in by_id}
    missing = [iid for iid in by_id if cot_k[iid] is None]
    todo = [iid for iid in by_id if iid not in records and iid not in missing]
    # --judge-select is additive: a record that already has its ESV call only needs the control's one extra call,
    # so it is topped up in place rather than re-run. Re-running would pay for the verification call twice.
    topup = ([iid for iid in by_id
              if iid in records and "judge_select" not in records[iid]["methods"]] if args.judge_select else [])
    print(f"\n=== {model} | k={k} | {len(instances)} instances | done {len(records)} | to run {len(todo)}"
          + (f" | {len(topup)} to top up with judge-select" if topup else "")
          + (f" | {len(missing)} skipped: CoT samples incomplete (run run_methods.py --k {k} first)" if missing else ""), flush=True)

    metadata = {"model": model, "verifier_model": args.verifier_model, "version": V3_VERSION, "k": k,
                "decision_rule": DECISION_RULE, "frozen_dataset": common.dataset_ref(), "pairs": len(pairs), "provider_sort": common.PROVIDER_SORT}
    lock = threading.Lock()
    last_save = [time.time()]

    def save(force: bool = False) -> None:
        if force or time.time() - last_save[0] > 20:
            save_json(path, {"metadata": {**metadata, "saved_at": utc_now()}, "instances": {**untouched, **records}})
            last_save[0] = time.time()

    runner = V3Runner(client, model, reasoning_setting(common.solver_reasoning(model, args.reasoning)))
    runner.verifier_model = args.verifier_model
    runner.verifier_reasoning = reasoning_setting(args.verifier_reasoning)
    runner.judge_select = args.judge_select

    existing = dict(records)  # snapshot: worker threads must not read `records` while others write to it

    def job(iid: str) -> Optional[Dict[str, Any]]:
        if rm.STOP.is_set():
            return None
        try:
            if iid in existing:  # top-up: the ESV call is already stored, only the control is missing
                return runner.add_judge_select(existing[iid], by_id[iid], cot_k[iid])
            return runner.run(by_id[iid], cot_k[iid])
        except rm.ApiFailure as exc:
            print(f"    API failure ({exc}); will retry on the next run", flush=True)
        except Exception as exc:  # one broken call must not kill the run
            print(f"    unexpected error {type(exc).__name__}: {exc}", flush=True)
        return None

    yn = lambda ok: "Y" if ok else "N"
    queue = todo + topup
    with ThreadPoolExecutor(max(1, args.workers)) as ex:
        futures = {ex.submit(job, iid): iid for iid in queue}
        for done, fut in enumerate(as_completed(futures), start=1):
            out = fut.result()
            if out is None:
                continue
            with lock:
                records[out["instance_id"]] = out
                save()
            e, u = out["methods"]["esv3"], out["methods"]["usc"]
            j = out["methods"].get("judge_select")
            answers = "/".join(f"{c['normalized']}x{c['votes']}" for c in out["candidates"]) or "-"
            print(f"  [{done}/{len(queue)}] {out['instance_id']}: candidates {answers} initial={out['initial']['normalized']} "
                  f"{yn(out['initial']['correct'])} | esv3 {e['decision']} -> {e['final_normalized']} {yn(e['final_correct'])} | "
                  f"usc -> {u['final_normalized']} {yn(u['final_correct'])}"
                  + (f" | judge {j['selection']} -> {j['final_normalized']} {yn(j['final_correct'])}" if j else ""), flush=True)
    save(force=True)


def main(argv: Optional[List[str]] = None, client=None) -> int:
    parser = argparse.ArgumentParser(description="ESV v3 (gold-free) and Universal Self-Consistency.")
    common.add_benchmark_arg(parser)
    common.add_k_arg(parser)
    parser.add_argument("--models", nargs="+", default=list(SOLVER_MODELS))
    parser.add_argument("--reasoning", default="default", choices=["default", "off", "low", "medium", "high"])
    parser.add_argument("--verifier-model", default=None,
                        help="Check the candidates with THIS model instead of the solver itself (independent verification)")
    parser.add_argument("--verifier-reasoning", default="medium", choices=["default", "off", "low", "medium", "high"])
    parser.add_argument("--judge-select", action="store_true",
                        help="Also run the judge-select control: the same checker on the same candidates, asked to "
                             "reason freely and pick one (or NONE) instead of filling in ESV's structured form. "
                             "Isolates ESV's structure from the checker's capability. Adds one call per disagreeing "
                             "instance; records that already exist are topped up without repeating the ESV call")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--limit-pairs", type=int, default=None)
    args = parser.parse_args(argv)
    common.select_benchmark(args.benchmark)
    common.set_k(args.k)

    dataset = load_json(common.FROZEN_DATASET)
    if not dataset or not dataset.get("pairs"):
        print(f"ERROR: no pairs in {common.FROZEN_DATASET}; run build_dataset.py --benchmark {common.BENCHMARK} first.", file=sys.stderr)
        return 2
    pairs = dataset["pairs"][: args.limit_pairs] if args.limit_pairs else dataset["pairs"]
    client = client or make_client()
    for model in args.models:
        run_model(client, model, pairs, args)
        if rm.STOP.is_set():
            print("\nStopped: the API key was rejected (401/expired). Fix the key and rerun to resume.")
            return 1
    print(f"\nDone. Audit with: python experiments/analysis/audit_eq2.py --k {common.K} --benchmarks {common.BENCHMARK}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
