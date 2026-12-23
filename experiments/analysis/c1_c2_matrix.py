"""The joint C1 x C2 matrix: is selection in scope, and is it licensed?

Offline. Re-scores stored records only; no model calls. This script exists because the two
conditions the paper rests on currently live in different files and are never shown together:

  C1  headroom      pass@k(solver) > checker_alone.  Is there anything to harvest at all?
                    A checker that already solves above the pool's oracle ceiling cannot be
                    helped by ANY selector -- report and exclude.          (analysis/c1_map.py)
  C2  harvestable   Lambda > bar = rho(v_m)/rho(v_c).  Does Eq. (2) license abandoning the
                    majority for the checker's pick?             (analysis/predict_vs_outcome.py)

The join is awkward because the two have different natural units, and pretending otherwise is the
one mistake to avoid:

  C1 is per (benchmark, checker, SOLVER) and has no vote-split dimension -- headroom is a property
     of how well the solver pool and the checker each do on the benchmark, not of how the four
     samples happened to vote.
  C2 is per (benchmark, checker, SPLIT) and pools solvers -- the bar is estimated per vote split,
     and Lambda needs more picks than one solver's half of a cell provides.

A row is therefore one (benchmark, checker, split) with solvers POOLED, and C1 is carried as a
count: `x/N` is how many of the N pool solvers (common.POOL) satisfy C1 in that cell. The two can and do
disagree (on GSM8K with gemma-3-12b-it, gemma-3-4b-it is out of scope while mistral-nemo is a
crossover), so a single cell-level C1 label would have to misreport one of them.

Pooling solvers for Lambda and the bar is the established convention here -- audit_eq2.fit() pools,
and the published workshop appendix reports its per-split bars "pooled over solvers" -- but it IS an
approximation, because rho(v) is estimated from candidates and those are solver-specific, so a
pooled bar mixes two p(v) curves. `--per-solver` quantifies that: it refits both sides within each
solver and reports how many licensing decisions flip. It is a sensitivity check, never the primary.

Fitting follows the pre-registered split used everywhere else: the bar and Lambda come from dev
pairs (pair_id < 60) and the outcome is judge-select's actual overturns on test pairs (>= 60), so
no row is scored on data its own prediction was fitted to.

Writes results/audit/c1_c2_matrix.md
"""
from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import audit_eq2 as A  # noqa: E402
import c1_map  # noqa: E402

BENCHMARKS = ["gsm8k", "math500", "jeebench"]
CHECKERS = ["llama-3.1-8b-instruct", "gemma-3-12b-it", "mistral-small-3.2-24b-instruct",
            "gemma-3-27b-it", "qwen3-14b", "gpt-oss-20b", "gpt-oss-120b"]
POOL = c1_map.POOL                      # the fixed solver pool (common.POOL); off-grid solvers are dropped
N = len(POOL)


def splits():
    """Every split pattern at the current k (common.K), strongest bucket first, then `ragged`."""
    return A.split_order()
REGIME_SHORT = {1: "vote", 2: "cross", 3: "out"}


def c1_table():
    """C1 per (benchmark, checker, solver), plus the per-cell `x/N` in-scope count.

    Returns (per_solver, in_scope) where per_solver[(b, ck, s)] = (regime, checker_acc, maj@k, pass@k)
    and in_scope[(b, ck)] = how many of the pool's solvers satisfy C1 (regime 1 or 2).
    """
    solvers = {}
    for b in BENCHMARKS:
        for s in POOL:
            st = c1_map.solver_stats(b, s)
            if st:
                solvers[(b, s)] = st
    per_solver, in_scope = {}, defaultdict(int)
    for b in BENCHMARKS:
        for ck in CHECKERS:
            cs = c1_map.checker_stats(b, ck)
            if not cs:
                continue
            in_scope[(b, ck)] += 0            # register the cell even when no solver qualifies
            for s in POOL:
                ss = solvers.get((b, s))
                if not ss:
                    continue
                acc, maj, p4 = cs["acc"], ss["maj"], ss["pass"]
                regime = 1 if acc < maj else (2 if acc < p4 else 3)
                per_solver[(b, ck, s)] = (regime, acc, maj, p4)
                in_scope[(b, ck)] += int(regime in (1, 2))
    return per_solver, in_scope


def scored_rows(bench, ck, solver=None):
    """Dev/test rows for one cell, restricted to the fixed pool (and optionally one solver)."""
    rows = [r for r in A.load(bench, ck) if r["solver"] in POOL
            and (solver is None or r["solver"] == solver)]
    return ([r for r in rows if r["pair_id"] < A.DEV_MAX_PAIR],
            [r for r in rows if r["pair_id"] >= A.DEV_MAX_PAIR])


def bucket(dev, test, split):
    """One (split) bucket: the dev-fitted prediction and the test outcome it is scored against.

    Returns None when the split never occurs on test, or when the dev half cannot define a bar.
    `pred` is None for an infinite bar -- a division by zero in the fit, not a forbid.
    """
    cdev = A.fit(dev)
    L = cdev.lam("judge")
    bar = cdev.bar_split(split)
    if L is None or bar is None:
        return None
    n, fix, brk = _overturns(test, split)
    if n == 0:
        return None
    net = fix - brk
    return {"L": L, "bar": bar, "pred": None if bar == math.inf else L > bar,
            "n": n, "fix": fix, "brk": brk, "net": net, "p": A.mcnemar_exact(fix, brk)}


def _overturns(rows, split):
    """Judge-select's attempted overturns in one split, and what they did to the majority."""
    att = [r for r in rows if r["gate_open"] and r["pick_judge"] is not None
           and r["pick_judge"] != r["maj"] and r["split"] == split]
    fix = sum(1 for r in att if r["correct"][r["pick_judge"]] and not r["correct"][r["maj"]])
    brk = sum(1 for r in att if r["correct"][r["maj"]] and not r["correct"][r["pick_judge"]])
    return len(att), fix, brk


def fmt_bar(bar):
    return "inf" if bar == math.inf else f"{bar:.2f}"


def fmt_p(p):
    """McNemar p, or '-' when the overturns hold no fix and no break (only wrong -> wrong swaps, common at k = 8)."""
    return "-" if p is None else f"{p:.3f}"


def row_line(b, ck, sp, scope, bk):
    pred = {None: "`undef`", True: "**act**", False: "forbid"}[bk["pred"]]
    outcome = "tie" if bk["net"] == 0 else ("helped" if bk["net"] > 0 else "hurt")
    hit = "-" if bk["pred"] is None or bk["net"] == 0 else \
        ("YES" if (bk["net"] > 0) == bk["pred"] else "NO")
    return (f"| {b} | {ck} | {sp} | {scope}/{N} | {bk['L']:.2f} | {fmt_bar(bk['bar'])} | {pred} "
            f"| {bk['n']} | {bk['fix']} | {bk['brk']} | {bk['net']:+d} | {fmt_p(bk['p'])} "
            f"| {outcome} | {hit} |")


HEADER = ("| benchmark | checker | split | C1 in scope | L(dev) | bar(dev) | C2 licensed "
          "| test overturns | fixes | breaks | net | p | outcome | hit? |")
RULE = "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--per-solver", action="store_true",
                    help="also refit the bar and Lambda within each solver and report how many "
                         "licensing decisions flip (sensitivity analysis, not the primary fit)")
    ap.add_argument("--out", default=None)
    A.common.add_k_arg(ap)
    a = ap.parse_args(argv)
    A.common.set_k(a.k)
    k = A.common.K
    out = Path(a.out) if a.out else A.RESULTS / "audit" / f"c1_c2_matrix{A.common.k_suffix()}.md"

    per_solver, in_scope = c1_table()

    doc = [__doc__.strip(), "", "---", "", f"Sample budget k = {k}.", "",
           "## 1. How to read a row", "",
           f"- **C1 in scope `x/{N}`** -- how many of the {N} pool solvers "
           f"({', '.join(POOL)}) have `pass@{k} > checker_alone` in this cell. `0/{N}` means even a",
           f"  perfect selector loses to simply asking the checker; `{N}/{N}` means every solver has",
           "  headroom. The per-solver regimes behind the count are in Section 5 and in `c1_map.md`.",
           "- **L(dev), bar(dev)** -- Lambda of judge-select's *selection* and the split-conditioned",
           "  bar, both fitted on dev pairs only (pair_id < 60), solvers pooled.",
           "- **C2 licensed** -- the sign of Eq. (2): `act` where `L > bar`, `forbid` otherwise,",
           "  `undef` where the dev half held no correct challenger in that split, leaving the bar",
           "  infinite. An `undef` row makes no prediction and is excluded from every tally.",
           "- **outcome / hit?** -- what judge-select's overturns actually did on the held-out test",
           "  pairs, and whether that matched the row's own dev-fitted prediction.", ""]

    rows, cells = [], []
    for b in BENCHMARKS:
        for ck in CHECKERS:
            if (b, ck) not in in_scope:
                continue
            dev, test = scored_rows(b, ck)
            if not dev or not test:
                continue
            got = False
            for sp in splits():
                bk = bucket(dev, test, sp)
                if bk is None:
                    continue
                rows.append((b, ck, sp, in_scope[(b, ck)], bk))
                got = True
            if got:
                cells.append((b, ck, in_scope[(b, ck)]))

    head = [r for r in rows if r[3] > 0]
    doc += ["## 2. Headline: cells where C1 holds for at least one solver", "",
            f"{sum(1 for c in cells if c[2] > 0)} of {len(cells)} cells, "
            f"{len(head)} buckets. These are the only cells where verified selection can beat",
            "asking the checker directly, so they carry the paper's positive claim.", "",
            HEADER, RULE]
    doc += [row_line(*r) for r in head] or ["| - | - | - | - | - | - | - | - | - | - | - | - | - | - |"]
    doc += ["", "## 3. The full matrix, all cells", "",
            f"All {len(cells)} cells, {len(rows)} buckets. The out-of-scope majority is kept in",
            f"view deliberately: a `0/{N}` row that still shows `act` and a positive net is selection",
            "working where it cannot pay, which is the scissors finding rather than a defect.", "",
            HEADER, RULE]
    doc += [row_line(*r) for r in rows]

    # ---- the joint crosstab: the whole point of putting C1 and C2 in one table
    cross = defaultdict(lambda: {"n": 0, "helped": 0, "hurt": 0, "tie": 0, "net": 0})
    for b, ck, sp, scope, bk in rows:
        if bk["pred"] is None:
            continue
        c = cross[(scope, bk["pred"])]
        c["n"] += 1
        c["net"] += bk["net"]
        c["helped" if bk["net"] > 0 else "hurt" if bk["net"] < 0 else "tie"] += 1
    doc += ["", "## 4. Joint crosstab: scope against licence", "",
            "Buckets by how many solvers are in scope and what Eq. (2) said, with what the overturns",
            "then did. `undef` buckets are excluded.", "",
            "| C1 in scope | C2 | buckets | helped | hurt | tie | total net |",
            "|---|---|---|---|---|---|---|"]
    for scope in range(N, -1, -1):
        for pred in (True, False):
            c = cross.get((scope, pred))
            if not c:
                continue
            doc.append(f"| {scope}/{N} | {'act' if pred else 'forbid'} | {c['n']} | {c['helped']} "
                       f"| {c['hurt']} | {c['tie']} | {c['net']:+d} |")

    # ---- Section 5: the per-solver C1 detail the x/N count compresses
    doc += ["", f"## 5. The C1 detail behind `x/{N}`", "",
            f"`vote` = checker solves below maj@{k} (the weak-checker rescue), `cross` = between maj@{k}",
            f"and pass@{k}, `out` = at or above pass@{k}.", "",
            "| benchmark | checker | checker solves | " + " | ".join(f"{s} (maj@{k} / pass@{k})" for s in POOL)
            + f" | x/{N} |", "|---|---|---|" + "---|" * (len(POOL) + 1)]
    for b, ck, scope in cells:
        acc = next((v[1] for k, v in per_solver.items() if k[:2] == (b, ck)), None)
        cellstr = []
        for s in POOL:
            v = per_solver.get((b, ck, s))
            cellstr.append("-" if not v else
                           f"{REGIME_SHORT[v[0]]} ({v[2]:.1f} / {v[3]:.1f})")
        doc.append(f"| {b} | {ck} | {acc:.1f}% | " + " | ".join(cellstr) + f" | {scope}/{N} |")

    # ---- Section 6: solver pooling sensitivity
    if a.per_solver:
        doc += ["", "## 6. Sensitivity: refitting both sides within each solver", "",
                "The primary fit pools solvers, which mixes two `p(v)` curves. Here the bar and",
                "Lambda are refitted inside each solver and the licence recomputed. A flip is a",
                "bucket whose per-solver licence differs from the pooled one; only buckets where",
                "both are defined can flip.", "",
                "| benchmark | checker | solver | split | pooled | per-solver | flip? |",
                "|---|---|---|---|---|---|---|"]
        flips = compared = 0
        pooled_pred = {(b, ck, sp): bk["pred"] for b, ck, sp, _, bk in rows}
        for b in BENCHMARKS:
            for ck in CHECKERS:
                if (b, ck) not in in_scope:
                    continue
                for s in POOL:
                    dev, test = scored_rows(b, ck, s)
                    if not dev or not test:
                        continue
                    for sp in splits():
                        bk = bucket(dev, test, sp)
                        if bk is None:
                            continue
                        pp = pooled_pred.get((b, ck, sp))
                        if pp is None or bk["pred"] is None:
                            continue
                        compared += 1
                        flip = pp != bk["pred"]
                        flips += flip
                        if flip:
                            doc.append(f"| {b} | {ck} | {s} | {sp} | "
                                       f"{'act' if pp else 'forbid'} | "
                                       f"{'act' if bk['pred'] else 'forbid'} | **FLIP** |")
        doc += ["", f"**{flips} of {compared} comparable buckets flip "
                f"({100.0 * flips / compared:.0f}%).**" if compared else "No comparable buckets.", ""]

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(doc) + "\n", encoding="utf-8")
    print("\n".join(doc))
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
