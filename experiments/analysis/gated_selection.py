"""Does the threshold law rescue a weak, cheap checker?

A weak checker used freely is harmful: it overturns majorities it has no business overturning.
The law says its opinion should only be allowed where the vote is worth less than the checker's
likelihood ratio. This script measures what happens when you enforce that.

  maj@k        the baseline the checker has to beat (k = common.K, default 8; --k 4 for the original budget)
  ungated      the checker's pick taken wherever it commits (what ESV v3 did)
  GATED        the checker's pick taken only where Lambda clears that split's bar
  pass@k       oracle: credit if ANY of the k samples was right. The ceiling.

Lambda and the bar are both fitted out-of-sample: leave-one-source-pair-out by default, or on
development pairs only (--mode frozen). No model calls; this re-scores stored records.
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import audit_eq2 as A


def fits_for(rows: List[Dict[str, Any]], mode: str):
    if mode == "cv":
        pairs = {r["pair_id"] for r in rows}
        return {p: A.fit([r for r in rows if r["pair_id"] != p]) for p in pairs}, (lambda r: r["pair_id"])
    if mode == "frozen":
        return {None: A.fit([r for r in rows if r["pair_id"] < A.DEV_MAX_PAIR])}, (lambda r: None)
    return {None: A.fit(rows)}, (lambda r: None)


def score(rows: List[Dict[str, Any]], mode: str, arm: str = "esv3") -> Dict[str, Any]:
    fits, key = fits_for(rows, mode)
    scored = [r for r in rows if not (mode == "frozen" and r["pair_id"] < A.DEV_MAX_PAIR)]
    tally = {k: 0 for k in ("maj", "pass", "ungated", "gated", "usc")}
    usc_n = 0
    per_bucket: Dict[str, List[int]] = defaultdict(lambda: [0, 0, 0, 0])  # n, maj, ungated, gated
    licensed_buckets: Dict[str, int] = defaultdict(int)
    seen_buckets: Dict[str, int] = defaultdict(int)
    for r in scored:
        maj_ok = r["correct"][r["maj"]]
        tally["maj"] += maj_ok
        tally["pass"] += any(r["correct"])
        un_ok = r[f"{arm}_correct"]
        tally["ungated"] += bool(un_ok)
        lic, bar, lam = A.licensed(r, fits[key(r)], arm, "split")
        if lic is None:
            g_ok = bool(un_ok)          # no overturn attempted: gating cannot change anything
        else:
            g_ok = r["correct"][r[f"pick_{arm}"]] if lic else maj_ok
            seen_buckets[A.bucket(r["split"])] += 1
            licensed_buckets[A.bucket(r["split"])] += int(lic)
        tally["gated"] += g_ok
        if r["usc_correct"] is not None:
            tally["usc"] += r["usc_correct"]
            usc_n += 1
        b = per_bucket[A.bucket(r["split"]) if r["gate_open"] else "gate closed"]
        b[0] += 1; b[1] += maj_ok; b[2] += bool(un_ok); b[3] += g_ok
    return {"n": len(scored), "tally": tally, "usc_n": usc_n, "per_bucket": per_bucket,
            "licensed": licensed_buckets, "seen": seen_buckets,
            "lambda": A.fit(rows).lam(arm)}


def gap_closed(acc: float, base: float, oracle: float) -> str:
    return f"{100 * (acc - base) / (oracle - base):.0f}%" if oracle > base else "-"


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--benchmarks", nargs="+", default=["gsm8k", "math500", "jeebench"])
    ap.add_argument("--checkers", nargs="+",
                    default=[*A.common.POOL, "qwen-2.5-7b-instruct", "gpt-oss-120b"])
    ap.add_argument("--mode", default="cv", choices=["cv", "frozen", "all"])
    ap.add_argument("--out", default=None)
    A.common.add_k_arg(ap)
    a = ap.parse_args(argv)
    A.common.set_k(a.k)
    k = A.common.K

    doc = [f"# Does the threshold law rescue a weak checker?  (fit mode: `{a.mode}`, k = {k})", "",
           "`ungated` takes the checker's pick wherever it commits, which is what ESV v3 did. "
           "`GATED` takes it only where Lambda clears that vote split's bar. Both Lambda and the bar "
           f"are fitted without the pair being decided. `pass@{k}` is the oracle ceiling.", ""]
    head = ["benchmark", "checker", "n", "Lambda", f"maj@{k}", "ungated", "**GATED**", f"pass@{k}",
            f"gated - maj@{k}", "gap closed", "McNemar p"]
    rows_out: List[List[Any]] = []
    detail: List[str] = []
    for checker in a.checkers:
        for bench in a.benchmarks:
            try:
                rows = A.load(bench, checker)
            except Exception:
                continue
            if not rows or not any(r["gate_open"] for r in rows):
                continue
            s = score(rows, a.mode)
            n, t = s["n"], s["tally"]
            base, ung, gat, orc = (100 * t["maj"] / n, 100 * t["ungated"] / n,
                                   100 * t["gated"] / n, 100 * t["pass"] / n)
            fits, key = fits_for(rows, a.mode)
            scored = [r for r in rows if not (a.mode == "frozen" and r["pair_id"] < A.DEV_MAX_PAIR)]
            pr = []
            for r in scored:
                lic, _, _ = A.licensed(r, fits[key(r)], "esv3", "split")
                g = bool(r["esv3_correct"]) if lic is None else (
                    r["correct"][r["pick_esv3"]] if lic else r["correct"][r["maj"]])
                pr.append({"a": g, "b": r["correct"][r["maj"]]})
            f, b, p = A.paired(pr, "a", "b")
            rows_out.append([bench, checker, n, A.fmt(s["lambda"]), f"{base:.1f}%", f"{ung:.1f}%",
                             f"**{gat:.1f}%**", f"{orc:.1f}%", f"{gat - base:+.1f}",
                             gap_closed(gat, base, orc), A.fmt(p, 3)])
            lic_txt = ", ".join(f"{k}: {s['licensed'][k]}/{s['seen'][k]}" for k in A.BUCKET_ORDER
                                if s["seen"].get(k))
            pb = A.table(["bucket", "n", f"maj@{k}", "ungated", "GATED"],
                         [[k, v[0], f"{100*v[1]/v[0]:.1f}%", f"{100*v[2]/v[0]:.1f}%",
                           f"{100*v[3]/v[0]:.1f}%"]
                          for k in ["gate closed"] + A.BUCKET_ORDER if (v := s["per_bucket"].get(k))])
            detail += [f"### {bench} / {checker}", "",
                       f"Lambda = {A.fmt(s['lambda'])}. Overturns licensed by bucket: {lic_txt}", "",
                       pb, ""]
    doc += [A.table(head, rows_out), "", "## Per-bucket detail", ""] + detail
    dest = Path(a.out) if a.out else A.RESULTS / "audit" / f"gated_selection.{a.mode}{A.common.k_suffix()}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(doc), encoding="utf-8")
    print(f"wrote {dest}")
    print()
    print(A.table(head, rows_out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
