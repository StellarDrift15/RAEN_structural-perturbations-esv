"""C1 decision map: benchmark x checker x solver.

Offline. Decides, per cell, whether verified selection is even in scope:

  regime 1  checker_acc <  maj@k    voting already beats the checker solving
  regime 2  maj@k <= acc < pass@k   crossover zone: selection must earn its place
  regime 3  checker_acc >= pass@k   out of scope: even perfect selection loses

k = common.K (default 8; --k 4 for the original budget). The solver table also carries maj@4 / pass@4 from the
first four samples of the same records, as a reference row.

Writes results/audit/c1_map.md
"""
import argparse, json, sys
from pathlib import Path

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import common

RESULTS = common.RESULTS_ROOT
BENCHES = ["gsm8k", "math500", "jeebench"]
POOL = list(common.POOL)          # the fixed solver pool
REGIME = {1: "voting wins", 2: "CROSSOVER", 3: "out of scope"}


def maj_pass(calls, rec):
    """(majority right, any sample right) over these samples."""
    af = rec["answer_format"]
    m = common.majority_answer([c.get("normalized_answer") for c in calls], af)
    maj = m is not None and common.answers_match(m, common.normalize_answer(rec["gold"], af), af)
    return int(maj), int(any(bool(c.get("correct")) for c in calls))


def solver_stats(benchmark, slug, k=None):
    """CoT 1x, maj@k and pass@k over instances with all k samples, plus maj@4 / pass@4 (the reference budget) on
    the same instances. Keys: maj, pass (at k), maj_ref, pass_ref (at REFERENCE_K)."""
    k = common.K if k is None else k
    p = common.records_path(slug, benchmark)
    if not p.exists():
        return None
    inst = json.loads(p.read_text(encoding="utf-8"))["instances"]
    n = maj = pk = one = maj_r = p_r = 0
    for rec in inst.values():
        calls = common.first_k((rec.get("samples") or {}).get("cot"), k)
        if calls is None:
            continue
        n += 1
        one += int(bool(calls[0].get("correct")))
        a, b = maj_pass(calls, rec)
        maj += a; pk += b
        a, b = maj_pass(calls[:common.REFERENCE_K], rec)
        maj_r += a; p_r += b
    if not n:
        return None
    return {"n": n, "k": k, "cot1": 100.0*one/n, "maj": 100.0*maj/n, "pass": 100.0*pk/n,
            "maj_ref": 100.0*maj_r/n, "pass_ref": 100.0*p_r/n}


def checker_stats(benchmark, slug):
    p = common.checker_alone_path(slug, benchmark)
    if not p.exists():
        return None
    j = json.loads(p.read_text(encoding="utf-8"))
    inst = j["instances"]
    fin = [r for r in inst.values() if r.get("final_correct") is not None]
    if not fin:
        return None
    calls = [s for r in inst.values() for s in r["samples"] if s]
    rd = sum(1 for s in calls if s.get("answer_readable"))
    return {"n": len(fin), "acc": 100.0*sum(1 for r in fin if r["final_correct"])/len(fin),
            "readable": 100.0*rd/len(calls) if calls else 0.0,
            "reasoning": j["metadata"].get("reasoning"),
            "cap": j["metadata"].get("max_tokens")}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    common.add_k_arg(ap)
    common.set_k(ap.parse_args(argv).k)
    k, r = common.K, common.REFERENCE_K
    L = [f"# C1 decision map (k = {k})", "",
         "Offline re-scoring of stored records. `C1` asks whether verified selection is in",
         "scope at all: a checker that already solves better than the pool's oracle ceiling",
         "has nothing to harvest. Regimes:", "",
         f"- **voting wins** - the checker solves *worse* than plain maj@{k}. Selection is not",
         "  needed; CVS only has to avoid breaking the vote. This is the weak-checker rescue.",
         f"- **CROSSOVER** - the checker sits between maj@{k} and pass@{k}. Selection must earn its",
         "  place, and the share of the oracle gap it must capture is given.",
         f"- **out of scope** - the checker solves at or above pass@{k}. Even a perfect selector",
         "  loses. Report and exclude.", ""]

    solvers = {}
    for b in BENCHES:
        for s in POOL:
            st = solver_stats(b, s)
            if st:
                solvers[(b, s)] = st

    L += ["## Solver pool (the left-hand side of C1)", "",
          f"| benchmark | solver | n | CoT 1x | CoT maj@{k} | pass@{k} | oracle gap |"
          + (f" maj@{r} (ref) | pass@{r} (ref) |" if k != r else ""),
          "|---|---|---|---|---|---|---|" + ("---|---|" if k != r else "")]
    for (b, s), st in solvers.items():
        L.append(f"| {b} | {s} | {st['n']} | {st['cot1']:.1f}% | {st['maj']:.1f}% "
                 f"| **{st['pass']:.1f}%** | {st['pass']-st['maj']:+.1f} |"
                 + (f" {st['maj_ref']:.1f}% | {st['pass_ref']:.1f}% |" if k != r else ""))
    L.append("")

    checkers = sorted({ck for b in BENCHES for ck in common.checkers_alone_in(b)})

    L += ["## Checkers solving alone (the right-hand side of C1)", "",
          "| checker | " + " | ".join(BENCHES) + " | readable (min) |", "|---|" + "---|"*(len(BENCHES)+1)]
    for ck in checkers:
        cells, reads = [], []
        for b in BENCHES:
            st = checker_stats(b, ck)
            cells.append(f"{st['acc']:.1f}%" if st else "-")
            if st:
                reads.append(st["readable"])
        L.append(f"| {ck} | " + " | ".join(cells) + f" | {min(reads):.1f}% |" if reads
                 else f"| {ck} | " + " | ".join(cells) + " | - |")
    L.append("")

    L += ["## The map", "",
          f"| benchmark | checker | solver | checker solves | maj@{k} | pass@{k} | regime | needs |",
          "|---|---|---|---|---|---|---|---|"]
    tally = {1: 0, 2: 0, 3: 0}
    rows = []
    for b in BENCHES:
        for ck in checkers:
            cs = checker_stats(b, ck)
            if not cs:
                continue
            for s in POOL:
                ss = solvers.get((b, s))
                if not ss:
                    continue
                a, maj, p4 = cs["acc"], ss["maj"], ss["pass"]
                if a < maj:
                    r, need = 1, "-"
                elif a < p4:
                    r, need = 2, f"{100.0*(a-maj)/(p4-maj):.0f}% of gap"
                else:
                    r, need = 3, "impossible"
                tally[r] += 1
                rows.append((b, ck, s, a, maj, p4, r, need))
    for b, ck, s, a, maj, p4, r, need in rows:
        mark = f"**{REGIME[r]}**" if r == 2 else REGIME[r]
        L.append(f"| {b} | {ck} | {s} | {a:.1f}% | {maj:.1f}% | {p4:.1f}% | {mark} | {need} |")
    L += ["", f"**Tally:** voting wins {tally[1]}, CROSSOVER {tally[2]}, out of scope {tally[3]}"
          f" (of {sum(tally.values())} cells).", ""]

    out = RESULTS / "audit" / f"c1_map{common.k_suffix()}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
