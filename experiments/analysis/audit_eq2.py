"""Eq. (2) audit: is the threshold law predictive, or only descriptive?

Everything here re-scores responses already stored in esv3_records.*.json. No model calls.

Two quantities, both of which the paper currently estimates on the data it then explains:

  bar    = rho(v_m) / rho(v_c), the prior ODDS ratio favouring the vote majority over a challenger.
           "How much is the vote worth here."
  Lambda = P(this candidate is picked | it is correct) / P(picked | it is wrong).
           "How much is the checker's choice worth."

Eq. (2) licenses overturning the majority only where Lambda > bar.

Everything is fitted PER BENCHMARK, because the bar differs by an order of magnitude between them
(a 3-1 majority is worth ~44x on GSM8K and ~3.6x on JEEBench). Pooled figures are reported as a
diagnostic only, never used to decide.

The sample budget k (--k, default common.K = 8) picks which verification files are read: k = 4 reads the original
<checker>.json records, k = 8 the <checker>.k8.json ones. Vote splits and their strong / moderate / weak buckets are
defined for any k in common.vote_split / common.vote_bucket (k = 4 reproduces 3-1 / 2-1-1 / 2-2 + 1-1-1-1).

Three fitting modes:

  all     fit on every pair, decide every pair      (in-sample upper bound; cannot fail)
  cv      fit on every pair but i, decide pair i    (out-of-sample, full power)  <- primary
  frozen  fit on pairs < 60, decide pairs >= 60     (pre-registered, underpowered)

Lambda is measured separately for each arm's own selection: ESV v3's licensing is judged against
ESV's Lambda, judge-select's against judge-select's. CVS = judge-select's pick, committed only
where Eq. (2) licenses abandoning the majority.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import common  # noqa: E402

RESULTS = common.RESULTS_ROOT
DEV_MAX_PAIR = 60
BOOTSTRAP = 2000
BUCKET_ORDER = ["strong vote", "moderate vote", "weak vote", "ragged"]
ARMS = ("esv3", "judge")


def bucket(split: str) -> str:
    """strong / moderate / weak vote, or ragged, at the current k (common.vote_bucket)."""
    return common.vote_bucket(split)


def split_order() -> List[str]:
    """Every split pattern at the current k, strongest bucket first, then `ragged`."""
    return common.split_patterns() + ["ragged"]


def maj_label() -> str:
    return f"maj@{common.K}"


def split_label(cands: Sequence[Dict[str, Any]]) -> str:
    return common.vote_split([c["votes"] for c in cands])


def evidence_config(check: Optional[Dict[str, Any]]) -> str:
    """How strong the checker's stated evidence about this candidate is."""
    if check is None or check.get("verdict") is None:
        return "unreadable"
    flags = (check.get("mismatches") or 0) + (check.get("violations") or 0)
    if check["verdict"] == "SOUND":
        return "SOUND, 0 flags" if flags == 0 else "SOUND, flagged"
    step = (check.get("flawed_step") or "NONE").strip().upper()
    fact = (check.get("corrected_fact") or "NONE").strip().upper()
    if step != "NONE" and fact != "NONE":
        return "FLAWED, step + fact"
    if step != "NONE" or fact != "NONE":
        return "FLAWED, step or fact"
    return "FLAWED, unlocalised"


# How Lambda is estimated. "pooled" is the original behaviour: one Lambda per checker, compared
# against a bar that IS conditioned on the vote split. That asymmetry is a real defect -- a judge
# only challenges a 3-1 majority when it is confident, so its reliability on those items is not its
# pooled reliability. "split" conditions both sides of Eq. (2) on the same vote split, backing off
# to the pooled estimate wherever a stratum has too few picks to estimate from.
LAMBDA_MODE = "pooled"
MIN_STRATUM_PICKS = 10


def load(benchmark: str, checker: str) -> List[Dict[str, Any]]:
    """One row per instance. USC is joined from the solver's own self-verify records, because in the
    independent-checker records it is deliberately skipped on gate-open instances (USC_SKIPPED)."""
    rows: List[Dict[str, Any]] = []
    root = common.verification_root(benchmark)
    for folder in sorted(p for p in root.iterdir() if p.is_dir()) if root.is_dir() else []:
        path = common.verification_path(folder.name, checker, benchmark)
        if not path.exists():
            continue
        usc: Dict[str, Optional[bool]] = {}
        self_path = common.verification_path(folder.name, None, benchmark)
        if self_path.exists():
            for iid, inst in json.loads(self_path.read_text(encoding="utf-8"))["instances"].items():
                u = (inst.get("methods") or {}).get("usc") or {}
                usc[iid] = None if u.get("skipped") or u.get("final_correct") is None \
                    else bool(u["final_correct"])
        for inst in json.loads(path.read_text(encoding="utf-8"))["instances"].values():
            cands = inst.get("candidates") or []
            maj = next((i for i, c in enumerate(cands) if c.get("is_initial")), None)
            if not cands or maj is None:
                continue
            methods = inst.get("methods") or {}
            esv, judge = methods.get("esv3") or {}, methods.get("judge_select") or {}
            checks = esv.get("checks") or []
            rows.append({
                "benchmark": benchmark, "solver": folder.name,
                "pair_id": int(inst["pair_id"]), "instance_id": inst["instance_id"],
                "split": split_label(cands), "gate_open": len(cands) > 1, "maj": maj,
                "correct": [bool(c.get("correct")) for c in cands],
                "votes": [int(c["votes"]) for c in cands],
                "cfg": [evidence_config(checks[i] if i < len(checks) else None) for i in range(len(cands))],
                "pick_esv3": esv.get("chosen"),
                "pick_judge": judge.get("chosen"),
                "esv3_correct": bool(esv.get("final_correct")),
                "judge_correct": bool(judge.get("final_correct")) if "judge_select" in methods else None,
                "usc_correct": usc.get(inst["instance_id"]),
            })
    return rows


# ---------------------------------------------------------------- counting

def odds(hits: int, n: int) -> Optional[float]:
    if n == 0:
        return None
    p = hits / n
    return 0.0 if p <= 0.0 else (None if p >= 1.0 else p / (1 - p))


def ratio(right: Sequence[int], wrong: Sequence[int]) -> Optional[float]:
    (hr, nr), (hw, nw) = right, wrong
    if not nr or not nw:
        return None
    pr, pw = hr / nr, hw / nw
    if pw <= 0:
        return math.inf if pr > 0 else None
    return pr / pw


class Counts:
    """Sufficient statistics for the bar and for Lambda."""

    def __init__(self) -> None:
        self.maj_split: Dict[str, List[int]] = defaultdict(lambda: [0, 0])
        self.chal_split: Dict[str, List[int]] = defaultdict(lambda: [0, 0])
        self.by_votes: Dict[int, List[int]] = defaultdict(lambda: [0, 0])
        self.verdict: Dict[bool, List[int]] = {True: [0, 0], False: [0, 0]}
        self.select: Dict[str, Dict[bool, List[int]]] = {a: {True: [0, 0], False: [0, 0]} for a in ARMS}
        self.cfg: Dict[Tuple[str, str, bool], List[int]] = defaultdict(lambda: [0, 0])
        self.select_split: Dict[Tuple[str, str, bool], List[int]] = defaultdict(lambda: [0, 0])

    def add(self, row: Dict[str, Any]) -> None:
        if not row["gate_open"]:
            return
        split, maj = row["split"], row["maj"]
        for i, ok in enumerate(row["correct"]):
            tgt = self.maj_split[split] if i == maj else self.chal_split[split]
            tgt[0] += int(ok); tgt[1] += 1
            bv = self.by_votes[row["votes"][i]]
            bv[0] += int(ok); bv[1] += 1
            cfg = row["cfg"][i]
            v = self.verdict[ok]
            v[0] += int(cfg.startswith("SOUND")); v[1] += 1
            for arm in ARMS:
                s = self.select[arm][ok]
                s[0] += int(row[f"pick_{arm}"] == i); s[1] += 1
                c = self.cfg[(arm, cfg, ok)]
                c[0] += int(row[f"pick_{arm}"] == i); c[1] += 1
                ss = self.select_split[(arm, split, ok)]
                ss[0] += int(row[f"pick_{arm}"] == i); ss[1] += 1

    def bar_split(self, split: str) -> Optional[float]:
        om, oc = (odds(*self.maj_split[split]) if self.maj_split[split][1] else None,
                  odds(*self.chal_split[split]) if self.chal_split[split][1] else None)
        return None if om is None or oc is None else (math.inf if oc == 0 else om / oc)

    def bar_votes(self, v_m: int, v_c: int) -> Optional[float]:
        om, oc = (odds(*self.by_votes[v_m]) if self.by_votes[v_m][1] else None,
                  odds(*self.by_votes[v_c]) if self.by_votes[v_c][1] else None)
        return None if om is None or oc is None else (math.inf if oc == 0 else om / oc)

    def lambda_verdict(self) -> Optional[float]:
        return ratio(self.verdict[True], self.verdict[False])

    def lam(self, arm: str) -> Optional[float]:
        return ratio(self.select[arm][True], self.select[arm][False])

    def lam_split(self, arm: str, split: str) -> Tuple[Optional[float], bool]:
        """Lambda for this arm within one vote split. Returns (Lambda, backed_off).

        Backs off to the pooled estimate when the stratum holds fewer than MIN_STRATUM_PICKS picks:
        a likelihood ratio from three events is noise, and noise here silently licenses overturns."""
        r = self.select_split[(arm, split, True)]
        w = self.select_split[(arm, split, False)]
        if r[0] + w[0] < MIN_STRATUM_PICKS or not r[1] or not w[1]:
            return self.lam(arm), True
        L = ratio(r, w)
        return (self.lam(arm), True) if L is None else (L, False)

    def lambda_cfg(self, arm: str, cfg: str) -> Tuple[Optional[float], List[int], List[int]]:
        r, w = self.cfg[(arm, cfg, True)], self.cfg[(arm, cfg, False)]
        return ratio(r, w), r, w


def fit(rows: Sequence[Dict[str, Any]]) -> Counts:
    c = Counts()
    for r in rows:
        c.add(r)
    return c


# ---------------------------------------------------------------- the rule

def licensed(row: Dict[str, Any], c: Counts, arm: str, bar_mode: str
             ) -> Tuple[Optional[bool], Optional[float], Optional[float]]:
    """Does Eq. (2) license abandoning the majority for this arm's pick? (None = no overturn attempted)"""
    maj, pick = row["maj"], row[f"pick_{arm}"]
    if not row["gate_open"] or pick is None or pick == maj:
        return None, None, None
    bar = c.bar_split(row["split"]) if bar_mode == "split" \
        else c.bar_votes(row["votes"][maj], row["votes"][pick])
    L = c.lam_split(arm, row["split"])[0] if LAMBDA_MODE == "split" else c.lam(arm)
    if bar is None or L is None:
        return False, bar, L
    return bool(L > bar), bar, L


def run_mode(rows: List[Dict[str, Any]], mode: str, bar_mode: str) -> List[Dict[str, Any]]:
    """Attach a CVS decision to every row, fitting per benchmark as the mode dictates."""
    out: List[Dict[str, Any]] = []
    for bench in sorted({r["benchmark"] for r in rows}):
        sub = [r for r in rows if r["benchmark"] == bench]
        if mode == "all":
            fits: Dict[Any, Counts] = {None: fit(sub)}
            key = lambda r: None
        elif mode == "frozen":
            fits = {None: fit([r for r in sub if r["pair_id"] < DEV_MAX_PAIR])}
            key = lambda r: None
        elif mode == "cv":
            pairs = {r["pair_id"] for r in sub}
            fits = {p: fit([r for r in sub if r["pair_id"] != p]) for p in pairs}
            key = lambda r: r["pair_id"]
        else:
            raise ValueError(mode)
        for r in sub:
            if mode == "frozen" and r["pair_id"] < DEV_MAX_PAIR:
                continue
            c = fits[key(r)]
            lic, bar, L = licensed(r, c, "judge", bar_mode)
            chosen = r["pick_judge"] if (lic or (lic is None and r["pick_judge"] is not None)) else r["maj"]
            if chosen is None:
                chosen = r["maj"]
            d = dict(r)
            d["licensed"] = lic
            d["bar"] = bar
            d["fit_lambda"] = L
            d["cvs_correct"] = r["correct"][chosen]
            out.append(d)
    return out


# ---------------------------------------------------------------- statistics

def mcnemar_exact(b: int, c: int) -> Optional[float]:
    n = b + c
    if n == 0:
        return None
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n))


def paired(rows: Sequence[Dict[str, Any]], a: str, b: str) -> Tuple[int, int, Optional[float]]:
    f = sum(1 for r in rows if r[a] and not r[b])
    k = sum(1 for r in rows if r[b] and not r[a])
    return f, k, mcnemar_exact(f, k)


def boot_lambda(rows: Sequence[Dict[str, Any]], arm: str, resamples: int = BOOTSTRAP,
                seed: int = 11) -> Tuple[Optional[float], Optional[float]]:
    """Percentile interval, resampling whole source problems (P and P' travel together)."""
    by_pair: Dict[Tuple[str, int], List[Dict[str, Any]]] = defaultdict(list)
    for r in rows:
        if r["gate_open"]:
            by_pair[(r["benchmark"], r["pair_id"])].append(r)
    keys = list(by_pair)
    if len(keys) < 5:
        return None, None
    rng = random.Random(seed)
    draws = []
    for _ in range(resamples):
        sample: List[Dict[str, Any]] = []
        for _ in keys:
            sample.extend(by_pair[keys[rng.randrange(len(keys))]])
        L = fit(sample).lam(arm)
        if L is not None and math.isfinite(L):
            draws.append(L)
    if len(draws) < resamples // 4:
        return None, None
    draws.sort()
    return draws[int(0.025 * len(draws))], draws[max(0, int(0.975 * len(draws)) - 1)]


# ---------------------------------------------------------------- rendering

def fmt(x: Optional[float], nd: int = 1) -> str:
    return "n/a" if x is None else ("inf" if math.isinf(x) else f"{x:.{nd}f}")


def table(header: Sequence[str], rows: Sequence[Sequence[Any]]) -> str:
    if not rows:
        return "_(no data)_"
    return "\n".join(["| " + " | ".join(map(str, header)) + " |",
                      "|" + "|".join("---" for _ in header) + "|"] +
                     ["| " + " | ".join(map(str, r)) + " |" for r in rows])


def pct(n: int, d: int) -> str:
    return f"{n}/{d} ({100 * n / d:.1f}%)" if d else "-"


# ---------------------------------------------------------------- sections

def corpus_section(rows: List[Dict[str, Any]]) -> str:
    out = []
    for split in split_order():
        sub = [r for r in rows if r["gate_open"] and r["split"] == split]
        if sub:
            dev = sum(1 for r in sub if r["pair_id"] < DEV_MAX_PAIR)
            out.append([split, bucket(split), dev, len(sub) - dev, len(sub)])
    closed = sum(1 for r in rows if not r["gate_open"])
    return (table(["vote split", "bucket", "dev (<60)", "test (>=60)", "total"], out) +
            f"\n\nGate closed (unanimous, no call): {closed}. Gate open: {len(rows) - closed}.")


def bar_section(rows: List[Dict[str, Any]]) -> str:
    dev, test, allc = (fit([r for r in rows if r["pair_id"] < DEV_MAX_PAIR]),
                       fit([r for r in rows if r["pair_id"] >= DEV_MAX_PAIR]), fit(rows))
    out = []
    for split in split_order():
        if allc.maj_split[split][1]:
            out.append([split, bucket(split), fmt(dev.bar_split(split)),
                        fmt(test.bar_split(split)), fmt(allc.bar_split(split)),
                        f"{allc.maj_split[split][0]}/{allc.maj_split[split][1]}",
                        f"{allc.chal_split[split][0]}/{allc.chal_split[split][1]}"])
    a = table(["vote split", "bucket", "bar (dev fit)", "bar (test fit)", "bar (all fit)",
               "majority right", "challengers right"], out)
    b = table(["to lift...", "bar (dev fit)", "bar (test fit)", "bar (all fit)"],
              [[f"{vc}-vote over a {vm}-vote majority", fmt(dev.bar_votes(vm, vc)),
                fmt(test.bar_votes(vm, vc)), fmt(allc.bar_votes(vm, vc))]
               for vm, vc in vote_pairs()])
    return ("**Conditioned on the split pattern** (Table 9 convention):\n\n" + a +
            "\n\n**Conditioned on vote count alone** (Fig. 2 convention):\n\n" + b)


def vote_pairs() -> List[Tuple[int, int]]:
    """(majority votes, challenger votes) classes for the vote-count bar: k - 1 >= vm > vc >= 1. bar_votes compares
    the two vote-count classes across instances, so a pair need not co-occur in one instance (k = 4: (3, 2)).
    k = 4 gives the original (3, 1), (3, 2), (2, 1)."""
    k = common.K
    return [(vm, vc) for vm in range(k - 1, 1, -1) for vc in range(1, vm)]


def lambda_section(rows: List[Dict[str, Any]]) -> str:
    groups = [(b, [r for r in rows if r["benchmark"] == b]) for b in sorted({r["benchmark"] for r in rows})]
    groups.append(("pooled (diagnostic only)", rows))
    out = []
    for name, sub in groups:
        for sl, s in (("dev", [r for r in sub if r["pair_id"] < DEV_MAX_PAIR]),
                      ("test", [r for r in sub if r["pair_id"] >= DEV_MAX_PAIR]), ("all", sub)):
            c = fit(s)
            lo, hi = boot_lambda(s, "judge") if sl == "all" else (None, None)
            out.append([name, sl, c.select["judge"][True][1], c.select["judge"][False][1],
                        fmt(c.lambda_verdict()), fmt(c.lam("esv3")), fmt(c.lam("judge")),
                        f"[{fmt(lo)}, {fmt(hi)}]" if lo is not None else "",
                        c.select["judge"][False][0]])
    return table(["corpus", "slice", "right cands", "wrong cands", "Lambda (SOUND verdict)",
                  "Lambda (ESV pick)", "Lambda (judge pick)", "95% CI (judge, all)",
                  "wrong cands picked"], out)


def licensing_section(rows: List[Dict[str, Any]], arm: str, bar_mode: str, mode: str) -> str:
    """A2: do overturns Eq. (2) licenses pay off, and do unlicensed ones not?"""
    correct_key = "judge_correct" if arm == "judge" else "esv3_correct"
    cells: Dict[Tuple[str, bool], List[int]] = defaultdict(lambda: [0, 0, 0])
    for bench in sorted({r["benchmark"] for r in rows}):
        sub = [r for r in rows if r["benchmark"] == bench]
        if mode == "all":
            fits, key = {None: fit(sub)}, (lambda r: None)
        elif mode == "frozen":
            fits, key = {None: fit([r for r in sub if r["pair_id"] < DEV_MAX_PAIR])}, (lambda r: None)
        else:
            fits = {p: fit([r for r in sub if r["pair_id"] != p]) for p in {r["pair_id"] for r in sub}}
            key = lambda r: r["pair_id"]
        for r in sub:
            if mode == "frozen" and r["pair_id"] < DEV_MAX_PAIR:
                continue
            lic, _, _ = licensed(r, fits[key(r)], arm, bar_mode)
            if lic is None or r.get(correct_key) is None:
                continue
            cell = cells[(bucket(r["split"]), lic)]
            cell[0] += 1
            got, was = bool(r[correct_key]), r["correct"][r["maj"]]
            cell[1] += int(got and not was)
            cell[2] += int(was and not got)
    out = []
    for bkt in BUCKET_ORDER:
        for lic in (True, False):
            n, f, b = cells[(bkt, lic)]
            if n:
                out.append([bkt, "licensed" if lic else "NOT licensed", n, f, b, f"{f - b:+d}",
                            fmt(mcnemar_exact(f, b), 3)])
    for lic, label in ((True, "licensed"), (False, "NOT licensed")):
        n, f, b = [sum(cells[(k, lic)][i] for k in BUCKET_ORDER) for i in range(3)]
        if n:
            out.append([f"**all buckets**", f"**{label}**", n, f, b, f"**{f - b:+d}**",
                        fmt(mcnemar_exact(f, b), 3)])
    return table(["bucket", "Eq. (2) says", "overturns", "fixes", "breaks", "net", "McNemar p"], out)


def config_section(rows: List[Dict[str, Any]], arm: str = "esv3") -> str:
    """A3: is one scalar Lambda too crude? Each arm's own evidence against its own choice."""
    out = []
    for bench in sorted({r["benchmark"] for r in rows}) + ["pooled"]:
        sub = rows if bench == "pooled" else [r for r in rows if r["benchmark"] == bench]
        c = fit(sub)
        for cfg in sorted({k[1] for k in c.cfg if k[0] == arm}):
            L, r, w = c.lambda_cfg(arm, cfg)
            if r[1] + w[1]:
                out.append([bench, cfg, r[1], w[1], pct(r[0], r[1]), pct(w[0], w[1]), fmt(L)])
    return table(["corpus", "evidence configuration", "right cands", "wrong cands",
                  "picked when right", "picked when wrong", "Lambda"], out)


def accuracy_section(scored: List[Dict[str, Any]]) -> str:
    arms = [(f"CoT {maj_label()}", lambda r: r["correct"][r["maj"]]),
            ("Universal Self-Consistency", lambda r: r["usc_correct"]),
            ("ESV v3 (strict SOUND)", lambda r: r["esv3_correct"]),
            ("Judge-select", lambda r: r["judge_correct"]),
            ("CVS (licensed selection)", lambda r: r["cvs_correct"])]
    out, avail = [], []
    for name, f in arms:
        vals = [(f(r), r["correct"][r["maj"]]) for r in scored]
        usable = [(a, b) for a, b in vals if a is not None]
        if len(usable) < len(vals):
            out.append([name, f"n/a ({len(vals) - len(usable)} not run)", "-", "-", "-", "-"])
            continue
        avail.append((name, f))
        pr = [{"a": a, "b": b} for a, b in usable]
        fx, bk, p = paired(pr, "a", "b")
        out.append([name, pct(sum(1 for a, _ in usable if a), len(usable)), fx, bk,
                    f"{fx - bk:+d}", fmt(p, 3)])
    a = table(["arm", "accuracy", f"fixes vs {maj_label()}", f"breaks vs {maj_label()}", "net", "McNemar p"], out)
    h = []
    for name, f in avail:
        if name in (f"CoT {maj_label()}", "CVS (licensed selection)"):
            continue
        pr = [{"a": r["cvs_correct"], "b": f(r)} for r in scored]
        fx, bk, p = paired(pr, "a", "b")
        h.append([f"CVS vs {name}", fx, bk, fmt(p, 3)])
    return a + "\n\n" + table(["comparison", "CVS better", "CVS worse", "McNemar p"], h)


# ---------------------------------------------------------------- main

def report(benchmarks: List[str], checker: str, bar_mode: str) -> str:
    pooled: List[Dict[str, Any]] = []
    doc = [f"# Eq. (2) audit (checker `{checker}`, k = {common.K}, bar conditioned on {bar_mode})", "",
           "Offline re-scoring of stored records; no model calls. Dev pairs are < "
           f"{DEV_MAX_PAIR}, test pairs >= {DEV_MAX_PAIR}. Every fit is **per benchmark**.", ""]
    for b in benchmarks:
        rows = load(b, checker)
        if not rows:
            doc += [f"## {b}", "", "_no records_", ""]
            continue
        pooled += rows
        doc += [f"## {b}", "",
                f"Solvers: {', '.join(sorted({r['solver'] for r in rows}))}. Instances: {len(rows)}.", "",
                "### Corpus", "", corpus_section(rows), "",
                "### The bar, fitted three ways", "", bar_section(rows), ""]
    doc += ["## Lambda", "",
            "`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the "
            "selection likelihood ratios each arm's own licensing needs. The final column is the "
            "event count the false-positive rate rests on.", "", lambda_section(pooled), ""]
    for mode in ("all", "cv", "frozen"):
        doc += [f"## Mode `{mode}`", ""]
        for arm, label in (("judge", "Judge-select"), ("esv3", "ESV v3")):
            doc += [f"### A2: {label} overturns, by whether Eq. (2) licenses them", "",
                    licensing_section(pooled, arm, bar_mode, mode), ""]
        scored = run_mode(pooled, mode, bar_mode)
        lic = sum(1 for r in scored if r["licensed"])
        att = sum(1 for r in scored if r["licensed"] is not None)
        doc += [f"### A4: CVS accuracy ({len(scored)} scored; {lic}/{att} attempted overturns licensed)",
                "", accuracy_section(scored), ""]
        for b in sorted({r["benchmark"] for r in scored}):
            doc += [f"**{b}**", "", accuracy_section([r for r in scored if r["benchmark"] == b]), ""]
    doc += ["## A3: Lambda by evidence configuration", "",
            "Each arm's own structured evidence about a candidate against its own choice of that "
            "candidate. If one scalar Lambda is too crude, the configurations separate.", "",
            "**ESV v3's verdicts vs ESV v3's picks:**", "", config_section(pooled, "esv3"), "",
            "**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether "
            "the structured labels predict a separate selector's choice):", "",
            config_section(pooled, "judge"), ""]
    return "\n".join(doc)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--benchmarks", nargs="+", default=["gsm8k", "math500", "jeebench"])
    ap.add_argument("--checker", default="gpt-oss-120b")
    common.add_k_arg(ap)
    ap.add_argument("--bar-mode", choices=["split", "votes"], default="split")
    ap.add_argument("--lambda-mode", choices=["pooled", "split"], default="pooled",
                    help="pooled: one Lambda per checker (original). split: condition Lambda on the "
                         "same vote split the bar is conditioned on, backing off to pooled where a "
                         "stratum holds fewer than %d picks." % MIN_STRATUM_PICKS)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    common.set_k(a.k)
    global LAMBDA_MODE
    LAMBDA_MODE = a.lambda_mode
    dest = Path(a.out) if a.out else RESULTS / "audit" / f"audit_eq2.{a.checker}.{a.bar_mode}{common.k_suffix()}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(report(a.benchmarks, a.checker, a.bar_mode), encoding="utf-8")
    print(f"wrote {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
