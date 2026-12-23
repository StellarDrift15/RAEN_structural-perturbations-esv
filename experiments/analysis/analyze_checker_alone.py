#!/usr/bin/env python3
"""Reads the checker-alone baseline and answers two questions about it.

1. ACCURACY. Does the checker, solving unaided, match or beat what it achieves when shown four
   candidates to verify (ESV v3) or to choose between (judge-select)? If it does, selection is not
   the mechanism and the comparison against the smaller solvers is a model-size comparison.

2. SOLVE-THEN-MATCH. On the instances where judge-select committed to a candidate, does that
   candidate carry the same answer the checker produced here, blind? Chance agreement is roughly
   1/(number of candidates), so a rate far above that means the selector decided by solving the
   problem and matching, not by reading the solutions. The table also splits by whether the blind
   answer was right, which separates "solves then matches, correctly" from "solves then matches,
   and the error propagates".

No model calls. Run run_checker_alone.py first.

  python experiments/analyze_checker_alone.py --benchmark gsm8k
  python experiments/analyze_checker_alone.py --benchmark gsm8k --solvers mistralai/mistral-nemo
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import common  # noqa: E402
from common import answers_match, load_json, model_slug  # noqa: E402


def table(header, rows) -> str:
    if not rows:
        return "_(no data)_"
    return "\n".join(["| " + " | ".join(map(str, header)) + " |",
                      "|" + "|".join("---" for _ in header) + "|"] +
                     ["| " + " | ".join(map(str, r)) + " |" for r in rows])


def pct(n: int, d: int) -> str:
    return f"{n}/{d} ({100 * n / d:.1f}%)" if d else "-"


def load_alone(checker: str, samples: int = 1) -> Dict[str, Dict[str, Any]]:
    path = common.checker_alone_path(checker, samples=samples)
    blob = load_json(path, None)
    if not blob:
        raise SystemExit(f"ERROR: no checker-alone records at {path}. Run run_checker_alone.py first.")
    return blob["instances"]


def load_esv(solver: str, checker: str) -> Dict[str, Dict[str, Any]]:
    for path in (common.verification_path(solver, checker), common.verification_path(solver, None)):
        blob = load_json(path, None)
        if blob:
            return blob["instances"]
    return {}


def accuracy_section(alone: Dict[str, Dict[str, Any]], solvers: List[str], checker: str) -> str:
    done = [r for r in alone.values() if r.get("final_correct") is not None]
    n_ok = sum(1 for r in done if r["final_correct"])
    rows = [["**checker alone (no candidates)**", f"**{checker}**", pct(n_ok, len(done))]]
    for solver in solvers:
        esv = load_esv(solver, checker)
        if not esv:
            continue
        ids = [i for i in esv if i in alone and alone[i].get("final_correct") is not None]
        if not ids:
            continue
        maj = sum(1 for i in ids if any(c.get("is_initial") and c.get("correct")
                                        for c in esv[i].get("candidates") or []))
        p4 = sum(1 for i in ids if any(c.get("correct") for c in esv[i].get("candidates") or []))
        e3 = sum(1 for i in ids if (esv[i]["methods"].get("esv3") or {}).get("final_correct"))
        js = [i for i in ids if "judge_select" in esv[i].get("methods", {})]
        rows += [[f"CoT maj@{common.K}", solver, pct(maj, len(ids))],
                 [f"CoT pass@{common.K} (oracle)", solver, pct(p4, len(ids))],
                 [f"ESV v3", f"{solver} + {checker}", pct(e3, len(ids))]]
        if js:
            rows.append(["Judge-select", f"{solver} + {checker}",
                         pct(sum(1 for i in js if esv[i]["methods"]["judge_select"].get("final_correct")),
                             len(js))])
        rows.append(["checker alone, same instances", checker,
                     pct(sum(1 for i in ids if alone[i]["final_correct"]), len(ids))])
    return table(["arm", "model(s)", "accuracy"], rows)


def match_section(alone: Dict[str, Dict[str, Any]], solvers: List[str], checker: str) -> str:
    """Does judge-select's pick carry the checker's own blind answer?"""
    rows = []
    for solver in solvers:
        esv = load_esv(solver, checker)
        cells: Dict[Any, int] = defaultdict(int)
        chance_num = chance_den = 0
        for iid, rec in esv.items():
            blind = alone.get(iid, {}).get("final_normalized")
            if blind is None:
                continue
            cands = rec.get("candidates") or []
            js = (rec.get("methods") or {}).get("judge_select") or {}
            pick = js.get("chosen")
            if len(cands) < 2 or pick is None:
                continue
            fmt = rec["answer_format"]
            same = answers_match(cands[pick].get("normalized"), blind, fmt)
            # chance agreement: how many of the candidates carry the blind answer anyway
            hits = sum(1 for c in cands if answers_match(c.get("normalized"), blind, fmt))
            chance_num += hits
            chance_den += len(cands)
            cells[(same, bool(alone[iid]["final_correct"]), bool(js.get("final_correct")))] += 1
        n = sum(cells.values())
        if not n:
            continue
        agree = sum(v for k, v in cells.items() if k[0])
        rows.append([solver, n, pct(agree, n), f"{100 * chance_num / chance_den:.1f}%",
                     pct(sum(v for k, v in cells.items() if k[0] and k[1]), max(1, agree)),
                     pct(sum(v for k, v in cells.items() if not k[0] and k[2]),
                         max(1, n - agree))])
    return table(["solver", "judge committed", "pick == checker's blind answer",
                  "chance agreement", "of those, blind answer right",
                  "where they DIFFER, judge still right"], rows)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    common.add_benchmark_arg(ap)
    ap.add_argument("--checker", default="openai/gpt-oss-120b")
    ap.add_argument("--solvers", nargs="+", default=None,
                    help="default: every solver folder that has ESV records for this checker")
    ap.add_argument("--samples", type=int, default=1,
                    help="which checker-alone run to read: 1 = checker_alone.json, k = the maj@k run (checker_alone.s<k>.json)")
    ap.add_argument("--out", default=None)
    common.add_k_arg(ap)
    a = ap.parse_args(argv)
    common.select_benchmark(a.benchmark)
    common.set_k(a.k)

    alone = load_alone(a.checker, a.samples)
    solvers = a.solvers
    if not solvers:
        slug = model_slug(a.checker)
        solvers = [s for s in common.solvers_verified()
                   if s != slug and (common.verification_path(s, slug).exists()
                                     or common.verification_path(s, None).exists())]

    doc = [f"# Checker-alone baseline ({a.checker}, {a.benchmark})", "",
           f"Checker-alone instances scored: {sum(1 for r in alone.values() if r.get('final_correct') is not None)}"
           f" of {len(alone)}. Samples per instance: {load_json(common.checker_alone_path(a.checker, samples=a.samples), {}).get('metadata', {}).get('samples')}.", "",
           "## 1. Accuracy: is selection doing any work?", "",
           "If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the "
           "verification arms are not buying anything that solving unaided does not already buy.", "",
           accuracy_section(alone, solvers, a.checker), "",
           "## 2. Solve-then-match: did the selector solve rather than select?", "",
           "`chance agreement` is the share of all candidates that happen to carry the checker's blind "
           "answer, which is what a selector ignoring its own opinion would hit. A commit rate far above "
           "it means the pick is being driven by the checker's own solution.", "",
           match_section(alone, solvers, a.checker), ""]
    text = "\n".join(doc)
    dest = Path(a.out) if a.out else common.analysis_dir() / f"checker_alone.{model_slug(a.checker)}{'' if a.samples == 1 else f'.s{a.samples}'}{common.k_suffix()}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    print(text)
    print(f"\nwrote {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
