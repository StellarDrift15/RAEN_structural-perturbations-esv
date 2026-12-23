"""Combined results matrix: benchmark x solver x checker x method.

Offline re-scoring of stored records. No model calls.
Writes results/audit/matrix.md
"""
import argparse, json, sys
from pathlib import Path

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
from math import comb

import common
import audit_eq2 as A


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / (2 ** n))

RESULTS = common.RESULTS_ROOT
BENCHES = ["gsm8k", "math500", "jeebench"]


def solver_baselines(benchmark, solver_slug):
    """DQA and CoT baselines straight from the solver's own records.json, over the first k samples (common.K);
    `cot_maj_ref` / `pass_ref` are maj@4 / pass@4 from the first four of the same samples."""
    p = common.records_path(solver_slug, benchmark)
    if not p.exists():
        return None
    inst = json.loads(p.read_text(encoding="utf-8"))["instances"]
    keys = ("dqa1", "dqa_maj", "cot1", "cot_maj", "pass", "dqa_pass", "cot_maj_ref", "pass_ref")
    out = {k: [0, 0] for k in keys}

    def tally(calls, rec, maj, pk):
        af = rec["answer_format"]
        m = common.majority_answer([c.get("normalized_answer") for c in calls], af)
        out[maj][1] += 1
        out[maj][0] += int(common.answers_match(
            m, common.normalize_answer(rec["gold"], af), af)) if m is not None else 0
        out[pk][1] += 1
        out[pk][0] += int(any(bool(c.get("correct")) for c in calls))

    for rec in inst.values():
        s = rec.get("samples") or {}
        for fam, one, maj, pk in (("dqa", "dqa1", "dqa_maj", "dqa_pass"),
                                  ("cot", "cot1", "cot_maj", "pass")):
            calls = common.first_k(s.get(fam), common.K)
            if calls is None:
                continue
            out[one][1] += 1
            out[one][0] += int(bool(calls[0].get("correct")))
            tally(calls, rec, maj, pk)
            if fam == "cot":
                tally(calls[:common.REFERENCE_K], rec, "cot_maj_ref", "pass_ref")
    return {k: tuple(v) for k, v in out.items() if v[1]}


def checker_alone(benchmark, checker_slug):
    p = common.checker_alone_path(checker_slug, benchmark)
    if not p.exists():
        return None
    inst = json.loads(p.read_text(encoding="utf-8"))["instances"]
    n = c = 0
    for rec in inst.values():
        v = (rec.get("solve") or {}).get("correct")
        if v is None:
            v = rec.get("final_correct")
        n += 1
        c += int(bool(v))
    return (c, n) if n else None


def arm_accuracies(rows, counts_by_bench, benchmark, arm="judge"):
    """maj@k, arm ungated, CVS (licensed only), USC, pass@k over the same instances."""
    c = counts_by_bench[benchmark]
    out = {k: [0, 0] for k in ("maj", "usc", "esv3", "judge", "cvs", "pass")}
    extra = {"licensed": 0, "attempted": 0, "cvs_better": 0, "cvs_worse": 0}
    for r in rows:
        out["maj"][1] += 1
        out["maj"][0] += int(bool(r["correct"][r["maj"]])) if r["maj"] is not None else 0
        out["pass"][1] += 1
        out["pass"][0] += int(any(r["correct"]))
        for a in ("esv3", "judge"):
            v = r[f"{a}_correct"]
            if v is not None:
                out[a][1] += 1
                out[a][0] += int(v)
        if r["usc_correct"] is not None:
            out["usc"][1] += 1
            out["usc"][0] += int(r["usc_correct"])
        lic, _, _ = A.licensed(r, c, arm, "split")
        if lic is True:
            pick = r[f"pick_{arm}"]
        else:
            pick = r["maj"]
        out["cvs"][1] += 1
        cvs_ok = bool(r["correct"][pick]) if pick is not None else False
        out["cvs"][0] += int(cvs_ok)
        if lic is not None:
            extra["attempted"] += 1
            if lic:
                extra["licensed"] += 1
        jd = r[f"{arm}_correct"]
        if jd is not None:
            if cvs_ok and not jd:
                extra["cvs_better"] += 1
            elif jd and not cvs_ok:
                extra["cvs_worse"] += 1
    res = {k: tuple(v) for k, v in out.items() if v[1]}
    res["_extra"] = extra
    return res


def pct(t):
    if not t or not t[1]:
        return "-"
    return f"{100.0 * t[0] / t[1]:.1f}%"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmarks", nargs="*", default=BENCHES)
    ap.add_argument("--out", default=None)
    common.add_k_arg(ap)
    args = ap.parse_args()
    common.set_k(args.k)
    k, r = common.K, common.REFERENCE_K
    args.out = args.out or str(RESULTS / "audit" / f"matrix{common.k_suffix()}.md")

    L = [f"# Combined results matrix (k = {k})", "",
         "Offline re-scoring of stored records; no model calls. `CVS` = the checker's",
         "free-form judge-select pick committed only where Eq. (2) licenses overturning",
         "the vote majority; elsewhere the majority stands. Bars and Lambda fitted per",
         "benchmark over all pairs (`all` mode).", ""]

    # --- Part 1: solver baselines (checker-free) -----------------------------
    L += ["## 1. Solver baselines (no checker involved)", "",
          f"| benchmark | solver | n | DQA (1 sample) | DQA maj@{k} | CoT (1 sample) | CoT maj@{k} | pass@{k} (CoT) |"
          + (f" CoT maj@{r} (ref) | pass@{r} (ref) |" if k != r else ""),
          "|---|---|---|---|---|---|---|---|" + ("---|---|" if k != r else "")]
    for b in args.benchmarks:
        for slug in common.solvers_sampled(b):
            sb = solver_baselines(b, slug)
            if not sb:
                continue
            n = sb.get("cot_maj", sb.get("dqa_maj", (0, 0)))[1]
            L.append(f"| {b} | {slug} | {n} | {pct(sb.get('dqa1'))} | {pct(sb.get('dqa_maj'))} "
                     f"| {pct(sb.get('cot1'))} | {pct(sb.get('cot_maj'))} | {pct(sb.get('pass'))} |"
                     + (f" {pct(sb.get('cot_maj_ref'))} | {pct(sb.get('pass_ref'))} |" if k != r else ""))
    L.append("")

    # --- Part 2: checker-alone ----------------------------------------------
    L += ["## 2. Checker solving alone (direct Q&A, no ESV structure, no voting)", "",
          "| benchmark | model | n | accuracy |", "|---|---|---|---|"]
    for b in args.benchmarks:
        for slug in common.checkers_alone_in(b):
            ca = checker_alone(b, slug)
            if ca:
                L.append(f"| {b} | {slug} | {ca[1]} | **{pct(ca)}** |")
    L.append("")

    # --- Part 3: the selection matrix ---------------------------------------
    L += ["## 3. Selection methods, by benchmark x checker", "",
          "Solver pool = every solver verified by that checker, pooled. `Lambda` is the",
          f"judge-select selection likelihood ratio. `Delta` is CVS minus CoT maj@{k}.", "",
          f"| benchmark | checker | solver pool | n | Lambda | licensed / attempted | CoT maj@{k} | USC (own n) | ESV v3 | judge-select | **CVS** | **CVS - maj@{k}** | CVS vs judge (better/worse, p) | pass@{k} | weak-vote share |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]

    checkers = {ck for b in args.benchmarks for ck in common.checkers_in(b)}
    for b in args.benchmarks:
        for ck in sorted(checkers):
            try:
                rows = A.load(b, ck)
            except Exception:
                continue
            if not rows:
                continue
            counts = {b: A.Counts()}
            for r in rows:
                counts[b].add(r)
            acc = arm_accuracies(rows, counts, b)
            if "judge" not in acc:
                continue
            lam = counts[b].lam("judge")
            pool = sorted({r["solver"] for r in rows}) if "solver" in rows[0] else []
            weak = sum(1 for row in rows if A.bucket(row["split"]) == "weak vote")
            d_cvs = (100.0 * acc["cvs"][0] / acc["cvs"][1]) - (100.0 * acc["maj"][0] / acc["maj"][1])
            mark = "**+%.1f**" % d_cvs if d_cvs > 0 else "%.1f" % d_cvs
            x = acc["_extra"]
            uscn = acc.get("usc", (0, 0))[1]
            usc_s = f"{pct(acc.get('usc'))} (n={uscn})" if uscn else "-"
            pj = mcnemar(x["cvs_better"], x["cvs_worse"])
            lic_s = f"{x['licensed']}/{x['attempted']} ({100.0*x['licensed']/max(1,x['attempted']):.0f}%)"
            L.append(f"| {b} | {ck} | {', '.join(pool) or '-'} | {acc['maj'][1]} "
                     f"| {('%.1f' % lam) if lam else '-'} | {lic_s} "
                     f"| {pct(acc['maj'])} | {usc_s} | {pct(acc.get('esv3'))} "
                     f"| {pct(acc['judge'])} | **{pct(acc['cvs'])}** | {mark} "
                     f"| {x['cvs_better']}/{x['cvs_worse']}, p={pj:.3f} "
                     f"| {pct(acc.get('pass'))} | {100.0*weak/len(rows):.0f}% |")
    L += ["",
          "**USC caveat:** USC is skipped on gate-open instances in independent-checker",
          "records, so it is joined from each solver's own self-check file. JEEBench's",
          "`qwen-2.5-7b-instruct` has no self-check file, so USC in the two cross-checker",
          "rows covers only the other solver in the pool and is NOT comparable to the",
          "772-instance columns beside it.", ""]

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
