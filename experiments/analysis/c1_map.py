"""C1 decision map: benchmark x checker x solver.

Offline. Decides, per cell, whether verified selection is even in scope:

  regime 1  checker_acc <  maj@4    voting already beats the checker solving
  regime 2  maj@4 <= acc < pass@4   crossover zone: selection must earn its place
  regime 3  checker_acc >= pass@4   out of scope: even perfect selection loses

Writes results/audit/c1_map.md
"""
import json, sys
from pathlib import Path

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import common

RESULTS = common.RESULTS_ROOT
BENCHES = ["gsm8k", "math500", "jeebench"]
POOL = ["gemma-3-4b-it", "mistral-nemo"]          # the fixed solver pool
REGIME = {1: "voting wins", 2: "CROSSOVER", 3: "out of scope"}


def solver_stats(benchmark, slug):
    p = common.records_path(slug, benchmark)
    if not p.exists():
        return None
    inst = json.loads(p.read_text(encoding="utf-8"))["instances"]
    n = maj = p4 = one = 0
    for rec in inst.values():
        calls = (rec.get("samples") or {}).get("cot") or []
        if len(calls) < 4:
            continue
        af, gold = rec["answer_format"], rec["gold"]
        norm = [c.get("normalized_answer") for c in calls]
        n += 1
        one += int(bool(calls[0].get("correct")))
        m = common.majority_answer(norm, af)
        if m is not None and common.answers_match(m, common.normalize_answer(gold, af), af):
            maj += 1
        p4 += int(any(bool(c.get("correct")) for c in calls))
    if not n:
        return None
    return {"n": n, "cot1": 100.0*one/n, "maj4": 100.0*maj/n, "pass4": 100.0*p4/n}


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


def main():
    L = ["# C1 decision map", "",
         "Offline re-scoring of stored records. `C1` asks whether verified selection is in",
         "scope at all: a checker that already solves better than the pool's oracle ceiling",
         "has nothing to harvest. Regimes:", "",
         "- **voting wins** - the checker solves *worse* than plain maj@4. Selection is not",
         "  needed; CVS only has to avoid breaking the vote. This is the weak-checker rescue.",
         "- **CROSSOVER** - the checker sits between maj@4 and pass@4. Selection must earn its",
         "  place, and the share of the oracle gap it must capture is given.",
         "- **out of scope** - the checker solves at or above pass@4. Even a perfect selector",
         "  loses. Report and exclude.", ""]

    solvers = {}
    for b in BENCHES:
        for s in POOL:
            st = solver_stats(b, s)
            if st:
                solvers[(b, s)] = st

    L += ["## Solver pool (the left-hand side of C1)", "",
          "| benchmark | solver | n | CoT 1x | CoT maj@4 | pass@4 | oracle gap |",
          "|---|---|---|---|---|---|---|"]
    for (b, s), st in solvers.items():
        L.append(f"| {b} | {s} | {st['n']} | {st['cot1']:.1f}% | {st['maj4']:.1f}% "
                 f"| **{st['pass4']:.1f}%** | {st['pass4']-st['maj4']:+.1f} |")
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
          "| benchmark | checker | solver | checker solves | maj@4 | pass@4 | regime | needs |",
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
                a, maj, p4 = cs["acc"], ss["maj4"], ss["pass4"]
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

    out = RESULTS / "audit" / "c1_map.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
