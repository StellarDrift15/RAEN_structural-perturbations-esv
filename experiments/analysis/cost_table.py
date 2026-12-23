r"""What each selector costs in money, not just in tokens.

The workshop paper reported cost as tokens and counted solver and checker tokens at equal weight,
which understates the real figure: one gpt-oss-120b completion token is 12x a mistral-nemo one. This
script prices every stored call at OpenRouter list prices and reports dollars per 1,000 instances, so
`CVS` can be compared against `just ask the checker` on the axis a practitioner actually spends.

No model calls. Every number comes from the `usage` field stored on each call, which is populated on
all 50,668 of them, so the table regenerates offline from the records.

Arms, and which calls each is charged for:
  CoT maj@k        the first k solver samples (k = common.K, default 8; --k 4 for the original budget).
                   The baseline every other arm is measured against.
  USC              maj@k + 1 checker call on gate-open instances (read from the solver's own
                   self-verify record, because cross-checker files deliberately skip USC).
  ESV v3           maj@k + 1 checker call on gate-open instances.
  judge-select     maj@k + 1 checker call on gate-open instances.
  CVS              identical to judge-select: Eq. (2) is applied offline to picks already made, so
                   the gate costs nothing. This is the point of the method and the row proves it.
  checker alone    the checker answering each problem directly, once. No solver calls at all.

Prices are frozen in PRICES below rather than fetched, so the table is reproducible without network
access and without an API key. They are list prices as served on the date recorded; a provider that
routes to a cheaper endpoint pays less, so treat every figure as an upper bound. Re-check them before
quoting the table in a paper, because providers change prices.

  python experiments/analysis/cost_table.py
  python experiments/analysis/cost_table.py --benchmarks math500 --out results/audit/cost.md
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]

import common  # noqa: E402

# USD per token, OpenRouter list prices recorded 2026-12-17. Keys are the identifiers the stored
# responses record, which is what a reproduction must request.
PRICES = {
    "google/gemma-3-4b-it":                     (0.00000005,  0.0000001),
    "google/gemma-3-12b-it":                    (0.00000005,  0.00000015),
    "google/gemma-3-27b-it":                    (0.00000008,  0.00000016),
    "mistralai/mistral-nemo":                   (0.000000029, 0.00000003),
    "mistralai/mistral-small-3.2-24b-instruct": (0.000000075, 0.0000002),
    "meta-llama/llama-3.1-8b-instruct":         (0.00000005,  0.00000008),
    "qwen/qwen3-14b":                           (0.00000012,  0.00000024),
    "openai/gpt-oss-20b":                       (0.00000003,  0.00000013),
    "openai/gpt-oss-120b":                      (0.00000009,  0.00000036),
    # Solvers added to the pool on 2026-12-21, priced that day.
    "ibm-granite/granite-4.2-8b":               (0.00000006,  0.00000015),
    "microsoft/phi-4":                          (0.00000007,  0.00000014),
    # Checker slot 7, first run 2026-12-22; list price from RUN_PLAN's checker table.
    "meta-llama/llama-3.3-70b-instruct":        (0.00000059,  0.00000079),
}
PRICE_DATE = "2026-12-17"


def price(call) -> float:
    """Dollars for one stored call, or 0.0 when it carries no usage (a skipped or unmade call)."""
    if not isinstance(call, dict):
        return 0.0
    usage, model = call.get("usage"), call.get("model")
    if not usage or model not in PRICES:
        return 0.0
    p_in, p_out = PRICES[model]
    return usage.get("prompt_tokens", 0) * p_in + usage.get("completion_tokens", 0) * p_out


def solver_cost(benchmark):
    """Dollars and tokens for the first k CoT samples, per (solver, instance)."""
    out = {}
    for solver in common.solvers_sampled(benchmark):
        path = common.records_path(solver, benchmark)
        if not path.exists():
            continue
        doc = json.loads(path.read_text(encoding="utf-8"))
        for iid, inst in doc.get("instances", {}).items():
            cot = common.first_k((inst.get("samples") or {}).get("cot"))
            if cot is None:
                continue
            out[(solver, iid)] = (sum(price(c) for c in cot),
                                  sum((c.get("usage") or {}).get("total_tokens", 0) for c in cot))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--benchmarks", nargs="*", default=["gsm8k", "math500", "jeebench"])
    ap.add_argument("--out", default=None, help="write the table here instead of stdout")
    common.add_k_arg(ap)
    args = ap.parse_args()
    common.set_k(args.k)
    maj = f"maj@{common.K}"

    doc = [f"# Cost per 1,000 instances (USD, OpenRouter list prices as of {PRICE_DATE}; k = {common.K})", "",
           "`CVS` is charged exactly what judge-select is charged: the threshold is applied offline to",
           "picks already made, so the gate itself costs nothing. `checker alone` buys no solver samples.",
           "Every figure is an upper bound: a provider routing to a cheaper endpoint pays less.", ""]

    for benchmark in args.benchmarks:
        solver = solver_cost(benchmark)
        if not solver:
            continue
        rows = []
        for checker in common.checkers_in(benchmark):
            agg = defaultdict(float)
            inst_seen, gate_open = set(), 0
            for sdir in common.solvers_verified(benchmark):
                path = common.verification_path(sdir, checker, benchmark)
                if not path.exists():
                    continue
                recs = json.loads(path.read_text(encoding="utf-8"))["instances"]
                self_path = common.verification_path(sdir, None, benchmark)
                selfrec = json.loads(self_path.read_text(encoding="utf-8"))["instances"] \
                    if self_path.exists() else {}
                for iid, inst in recs.items():
                    key = (sdir, iid)
                    if key not in solver:
                        continue
                    inst_seen.add(key)
                    base, _ = solver[key]
                    agg[maj] += base
                    methods = inst.get("methods") or {}
                    if (methods.get("esv3") or {}).get("decision") != "unanimous":
                        gate_open += 1
                    agg["ESV v3"] += base + price((methods.get("esv3") or {}).get("call"))
                    agg["judge-select"] += base + price((methods.get("judge_select") or {}).get("call"))
                    usc = (selfrec.get(iid) or {}).get("methods", {}).get("usc") or {}
                    agg["USC"] += base + price(usc.get("call"))
            n = len(inst_seen)
            if not n:
                continue
            # A solver that also appears as a self-checker has no checker_alone.json. Reporting $0.00
            # there would read as "free", so the cell is left blank instead.
            alone_path = common.checker_alone_path(checker, benchmark)
            alone = None
            if alone_path.exists():
                adoc = json.loads(alone_path.read_text(encoding="utf-8"))["instances"]
                per = [sum(price(s) for s in (a.get("samples") or [])) for a in adoc.values()]
                alone = (sum(per) / len(per)) if per else None
            rows.append((checker, n, gate_open / n,
                         1000 * agg[maj] / n, 1000 * agg["USC"] / n,
                         1000 * agg["ESV v3"] / n, 1000 * agg["judge-select"] / n,
                         None if alone is None else 1000 * alone))

        doc += [f"## {benchmark}", "",
                f"| checker | n | gate open | {maj} | USC | ESV v3 | judge-select / **CVS** | **checker alone** |",
                "|---|---|---|---|---|---|---|---|"]
        for ck, n, go, m, u, e, j, a in sorted(rows):
            alone_cell = "-" if a is None else f"**${a:.2f}**"
            doc.append(f"| {ck} | {n} | {go:.0%} | ${m:.2f} | ${u:.2f} | ${e:.2f} | "
                       f"**${j:.2f}** | {alone_cell} |")
        doc.append("")

    text = "\n".join(doc) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"wrote {out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
