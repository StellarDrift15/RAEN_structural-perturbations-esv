#!/usr/bin/env python3
"""The checker-alone baseline: the checker simply SOLVES every problem itself.

ESV v3 and judge-select both hand the checker four candidate solutions and ask it to verify or to
choose. This arm removes the candidates entirely. The checker gets the bare problem and a plain CoT
prompt - the same prompt the solvers get, no ESV form, no candidates, nothing to select from - and
answers it.

It settles two questions the verification results cannot settle on their own:

  1. Is selection doing any work at all? If the checker scores as well alone as it does when shown
     four candidates, then "verification beats voting" is really "a bigger model beats a smaller
     one", and the whole framing changes.

  2. Is the checker secretly solving instead of selecting? analyze_checker_alone.py cross-tabulates
     the candidate judge-select picked against the answer the checker produced here, blind. If the
     two coincide far more often than chance, the selector is solving the problem and then matching,
     which is a different mechanism with a different cost model.

Compute note: with --samples 1 this is ONE call per instance at temperature 0, which is cheaper than
any verification arm. --samples 4 gives a maj@k comparison at compute matched to the solvers.

Outputs: results/<benchmark>/checkers/<checker-slug>/checker_alone.json (k = 1), checker_alone.s<k>.json (--samples k)
Analysis: python experiments/analyze_checker_alone.py --benchmark <name>

Run (from the repo root):
  python experiments/run_checker_alone.py --benchmark gsm8k --limit-pairs 2     # smoke test, 4 calls
  python experiments/run_checker_alone.py --benchmark gsm8k                     # full run (resumes)
  python experiments/run/run_checker_alone.py --benchmark gsm8k --samples 8     # maj@8 variant (compute-matched to k = 8)
"""

import argparse
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import common  # noqa: E402
from common import (  # noqa: E402
    SAMPLE_TEMPERATURE, load_json, majority_answer, make_client, model_slug, reasoning_setting,
    save_json, score_answer, utc_now,
)
import method_prompts as mp  # noqa: E402
import run_methods as rm  # noqa: E402

# Bump whenever the prompt, sampling settings or scoring change: resume only reuses records of the same version.
CHECKER_ALONE_VERSION = "checker_alone_v1_2026-12-11"
DEFAULT_CHECKER = "openai/gpt-oss-120b"
# gpt-oss-120b is a reasoning model and is solving from scratch here, not reading four finished
# solutions, so it needs more headroom than the ESV check did. Overridable with --max-tokens.
MAX_TOKENS_MULTIPLIER = 2


class SolveRunner(rm.Runner):
    """Reuses Runner.solver()/scored() so retries, truncation handling and scoring are identical."""

    def __init__(self, client, model: str, reasoning, max_tokens: int):
        super().__init__(client, model, reasoning)
        self.max_tokens = max_tokens

    def solver(self, stage, prompt, fields, required, temperature=0.0, seed=None):
        call = rm.call_stage(self.client, self.model, stage, prompt, fields, required, self.reasoning,
                             self.max_tokens, temperature=temperature, seed=seed)
        if rm.is_api_failure(call):
            raise rm.ApiFailure(f"{stage}: {call['errors'][-1] if call['errors'] else 'api error'}")
        return call

    def solve(self, inst: Dict[str, Any], k: int, samples: int) -> Dict[str, Any]:
        prompt = mp.build_cot_prompt(inst["question"], inst["format_note"], inst["answer_format"])
        temperature = 0.0 if samples == 1 else SAMPLE_TEMPERATURE
        call = self.solver(f"checker_alone_{k}", prompt, mp.COT_FIELDS, ["final_answer"],
                           temperature, seed=None if samples == 1 else k)
        return self.scored(call, inst)


def dataset_ref() -> str:
    """Repo-relative path; see common.dataset_ref."""
    return common.dataset_ref()


def run_checker(client, model: str, pairs: List[Dict[str, Any]], args) -> Dict[str, Any]:
    path = common.checker_alone_path(model, samples=args.samples)
    if args.no_resume and path.exists():  # never silently discard a finished run
        backup = path.with_name(f"{path.stem}.backup-{time.strftime('%Y%m%d-%H%M%S')}.json")
        path.replace(backup)
        print(f"  --no-resume: previous results moved to {backup}")
    saved = {} if args.no_resume else (load_json(path, {}) or {}).get("instances", {})
    instances = [rm.make_instance(p, kind) for p in pairs for kind in ("original", "perturbed")]
    # A reasoning checker spends tokens on hidden reasoning before it writes the answer, so it
    # gets the 2x headroom. A non-reasoning checker does not, and handing it 2x only invites
    # it to write until the cap: llama-3.1-8b averaged 8.7k completion tokens at 8000 and hit
    # call_stage's truncation-doubling on a quarter of its calls. 1x also matches exactly what
    # the same model gets as a verifier in run_esv3 (common.solver_max_tokens()).
    reasons = args.reasoning not in ("default", "off")
    max_tokens = args.max_tokens or (MAX_TOKENS_MULTIPLIER if reasons else 1) * common.solver_max_tokens()

    records: Dict[str, Dict[str, Any]] = {}
    for inst in instances:
        old = saved.get(inst["instance_id"])
        reusable = (old and old.get("version") == CHECKER_ALONE_VERSION and old.get("model") == model
                    and old.get("gold") == inst["gold"] and len(old.get("samples", [])) == args.samples
                    # call_stage retries a truncated reply at up to 2x the cap and records that cap, so a
                    # sample at 2x is the SAME configuration. Accepting only 1x discarded all k samples of
                    # any instance with one retried reply on every resume, re-buying them each time.
                    and all(s.get("max_tokens") in (None, max_tokens, 2 * max_tokens) for s in old["samples"] if s))
        records[inst["instance_id"]] = old if reusable else {
            **{k: v for k, v in inst.items() if k not in ("question", "format_note")},
            "model": model, "version": CHECKER_ALONE_VERSION, "samples": [None] * args.samples,
        }
    metadata = {"model": model, "version": CHECKER_ALONE_VERSION, "samples": args.samples,
                "temperature": 0.0 if args.samples == 1 else SAMPLE_TEMPERATURE,
                "max_tokens": max_tokens, "reasoning": args.reasoning,
                "reasoning_enabled": reasons,
                "frozen_dataset": dataset_ref(), "pairs": len(pairs), "provider_sort": common.PROVIDER_SORT}
    lock = threading.Lock()
    last_save = [time.time()]
    untouched = {iid: r for iid, r in saved.items() if iid not in records}

    def save(force: bool = False) -> None:
        if force or time.time() - last_save[0] > 20:
            save_json(path, {"metadata": {**metadata, "saved_at": utc_now()},
                             "instances": {**untouched, **records}})
            last_save[0] = time.time()

    runner = SolveRunner(client, model, reasoning_setting(args.reasoning), max_tokens)
    by_id = {i["instance_id"]: i for i in instances}
    jobs = [(iid, k) for iid, r in records.items()
            for k in range(args.samples) if r["samples"][k] is None]
    print(f"\n=== checker-alone | {model} | {len(instances)} instances | {len(jobs)} calls to run "
          f"| max_tokens={max_tokens} | reasoning={args.reasoning} ===", flush=True)

    with ThreadPoolExecutor(max(1, args.workers)) as ex:
        futures = {ex.submit(_guard, runner.solve, by_id[iid], k, args.samples): (iid, k)
                   for iid, k in jobs}
        for done, fut in enumerate(as_completed(futures), start=1):
            iid, k = futures[fut]
            call = fut.result()
            if call is not None:
                with lock:
                    records[iid]["samples"][k] = call
                    save()
            if done % 50 == 0 or done == len(jobs):
                print(f"  {done}/{len(jobs)}", flush=True)
    save(force=True)

    # Aggregate per instance: the single answer, or the majority of the k samples.
    for iid, r in records.items():
        got = [s for s in r["samples"] if s]
        if not got:
            continue
        answers = [s.get("normalized_answer") for s in got]
        final = answers[0] if len(got) == 1 else majority_answer(answers, r["answer_format"])
        r["final_normalized"] = final
        r["final_correct"] = bool(score_answer(final, r["gold"], r["answer_format"])["correct"])
    save(force=True)
    solved = [r for r in records.values() if r.get("final_correct") is not None]
    if solved:
        n_ok = sum(1 for r in solved if r["final_correct"])
        print(f"  checker-alone accuracy: {n_ok}/{len(solved)} ({100 * n_ok / len(solved):.1f}%)")
    return records


def _guard(fn, *a):
    if rm.STOP.is_set():
        return None
    try:
        return fn(*a)
    except rm.ApiFailure as exc:
        print(f"    API failure ({exc}); will retry on the next run", flush=True)
    except Exception as exc:  # one broken call must not kill the run
        print(f"    unexpected error {type(exc).__name__}: {exc}", flush=True)
    return None


def main(argv: Optional[List[str]] = None, client=None) -> int:
    parser = argparse.ArgumentParser(description="The checker-alone baseline: the checker solves, unaided.")
    common.add_benchmark_arg(parser)
    parser.add_argument("--checker", default=DEFAULT_CHECKER, help="model that solves unaided")
    parser.add_argument("--samples", type=int, default=1,
                        help="1 (default) = one deterministic call per instance at temperature 0; "
                             "k > 1 = k samples at temperature 0.7 scored by maj@k")
    parser.add_argument("--reasoning", default="medium",
                        choices=["default", "off", "low", "medium", "high"],
                        help="matches --verifier-reasoning in run_esv3.py, so the checker is the same "
                             "configuration here as when it verified")
    parser.add_argument("--max-tokens", type=int, default=None,
                        help=f"reply cap (default: this benchmark's solver cap for a non-reasoning "
                             f"checker, {MAX_TOKENS_MULTIPLIER}x it for a reasoning one)")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--limit-pairs", type=int, default=None)
    parser.add_argument("--no-resume", action="store_true")
    args = parser.parse_args(argv)
    common.select_benchmark(args.benchmark)

    dataset = load_json(common.FROZEN_DATASET)
    if not dataset or not dataset.get("pairs"):
        print(f"ERROR: no pairs in {common.FROZEN_DATASET}; run build_dataset.py --benchmark "
              f"{common.BENCHMARK} first.", file=sys.stderr)
        return 2
    pairs = dataset["pairs"][: args.limit_pairs] if args.limit_pairs else dataset["pairs"]
    client = client or make_client()
    run_checker(client, args.checker, pairs, args)
    if rm.STOP.is_set():
        print("\nStopped: the API key was rejected (401/expired). Fix the key and rerun to resume.")
        return 1
    print(f"\nDone. Next: python experiments/analysis/analyze_checker_alone.py --benchmark {common.BENCHMARK}"
          + (f" --samples {args.samples}" if args.samples != 1 else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
