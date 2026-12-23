"""Move C: is the checker's evidence worth more on some error types than others?

Lambda = P(picked | correct) / P(picked | wrong) is estimated per cell in audit_eq2 and then
applied to every instance in that cell alike. That assumes one checker has one Lambda. The paired
construction of this benchmark lets us test the assumption directly: each source problem appears
as an ORIGINAL and as a PERTURBED variant, and each pair carries a perturbation_type that says
whether the rewrite PRESERVES the solution strategy or BREAKS it. If Lambda differs across those
strata, Eq. (2) is being applied at the wrong granularity and a stratified bar is strictly better.

No model calls: this re-scores responses already stored in esv3_records.*.json.

  python experiments/analysis/lambda_by_perturbation.py jeebench [k]     (k defaults to common.K, i.e. 8)

The two bars reported are for the most frequent strong-vote and moderate-vote splits at that k
(k = 4: 3-1 and 2-1-1, the only split in each bucket).
"""
import json
import sys
from pathlib import Path

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import audit_eq2 as A  # noqa: E402

BENCH = sys.argv[1] if len(sys.argv) > 1 else "jeebench"
if len(sys.argv) > 2:
    A.common.set_k(int(sys.argv[2]))
OUT = A.common.audit_dir() / f"lambda_by_perturbation.{BENCH}{A.common.k_suffix()}.md"


def modal_split(rows, bucket):
    """The most frequent split pattern in this bucket among the gate-open rows (None if none occur)."""
    seen = [r["split"] for r in rows if A.bucket(r["split"]) == bucket]
    return max(set(seen), key=lambda sp: (seen.count(sp), sp)) if seen else None


def strata(benchmark):
    """instance_id -> stratum label, read from the records' own metadata."""
    lab = {}
    for path in A.common.verification_records(benchmark):  # at k = common.K
            for inst in json.loads(path.read_text(encoding="utf-8"))["instances"].values():
                pt = inst.get("problem_type")
                lab[inst["instance_id"]] = ("original" if pt == "original"
                                            else f"perturbed/{inst.get('perturbation_type')}")
    return lab


def counts_for(rows):
    c = A.Counts()
    for r in rows:
        c.add(r)
    return c


def main():
    lab = strata(BENCH)
    checkers = A.common.checkers_in(BENCH)
    out = [f"# Lambda by perturbation stratum -- {BENCH} (k = {A.common.K})", "",
           "`Lambda` is the judge-select selection likelihood ratio, estimated within the stratum.",
           "The two `bar(...)` columns are the prior odds ratios favouring the majority in the most",
           "frequent strong-vote and moderate-vote splits, also estimated within the stratum. Eq. (2) acts only where Lambda exceeds the bar, so a",
           "stratum where that comparison flips is a stratum the pooled estimate decides wrongly.", ""]
    for ck in checkers:
        rows = [r for r in A.load(BENCH, ck) if r["gate_open"]]
        if not rows:
            continue
        pooled = counts_for(rows)
        s1, s2 = modal_split(rows, "strong vote"), modal_split(rows, "moderate vote")
        out += [f"## checker: {ck}", "",
                f"| stratum | gate-open n | Lambda(judge) | bar({s1}) | bar({s2}) | acts on {s1}? | acts on {s2}? |",
                "|---|---|---|---|---|---|---|"]
        groups = [("ALL (pooled)", rows)]
        for s in ("original", "perturbed/preserving", "perturbed/breaking"):
            groups.append((s, [r for r in rows if lab.get(r["instance_id"]) == s]))
        for name, g in groups:
            if not g:
                continue
            c = pooled if name.startswith("ALL") else counts_for(g)
            L = c.lam("judge")
            b31 = c.bar_split(s1) if s1 else None
            b211 = c.bar_split(s2) if s2 else None
            f = lambda v: "-" if v is None else ("inf" if v == float("inf") else f"{v:.2f}")
            act = lambda b: "-" if (L is None or b is None) else ("YES" if L > b else "no")
            out.append(f"| {name} | {len(g)} | {f(L)} | {f(b31)} | {f(b211)} | {act(b31)} | {act(b211)} |")
        out.append("")
    OUT.write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))
    print(f"\nwrote {OUT}")


if __name__ == "__main__":
    main()
