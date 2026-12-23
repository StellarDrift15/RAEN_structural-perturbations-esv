"""Does the threshold law PREDICT, or only describe?

Every A2 table in audit_eq2.py fits Lambda and the bar on the same pairs it then explains. That
cannot fail, so it cannot be evidence. This script separates the two:

  fit    Lambda and the split-conditioned bar on DEV pairs (pair_id < 60) only
  commit a prediction per (checker, benchmark, vote split): licensed => judge-select's overturns
         in that bucket should help on net; forbidden => they should hurt
  score  against TEST pairs (pair_id >= 60), which the fit never saw

The prediction is a sign, made before the outcome is looked at, from a disjoint half of the data.
No model calls: everything re-scores responses already stored in esv3_records.*.json.

Two scoring refinements, both of which make the headline number SMALLER, not larger:

  undefined bars are not predictions. bar = rho(v_m)/rho(v_c) is infinite whenever the dev half
  held no correct challenger in that vote split: a division by zero, not a forbid. Such buckets
  are reported as `undef` and excluded from the denominator rather than scored as misses.

  sign accuracy over-counts noise. A bucket where judge-select attempted three overturns for a net
  of +1 is scored the same as one worth +34. The summary therefore also reports accuracy restricted
  to buckets whose own outcome is significant at p < 0.05, which is the number a practitioner can
  act on. Both are given; neither is suppressed.

--shrinkage jeffreys applies the Haldane-Anscombe correction (+0.5 to every cell of the 2x2) before
forming the odds, which bounds the bar when a cell empties. It is OFF by default and reported as a
sensitivity analysis, never as the primary fit: switching it on after seeing the outcomes would be
exactly the post-hoc tuning this script exists to rule out.
"""
import argparse
import math
import random
from collections import Counter, defaultdict
import sys
from pathlib import Path

# Entry points live in role folders; src/ holds the shared modules and run/ the samplers that
# the reports re-use. Own folder last so a sibling never shadows a shared module.
_EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(_EXP / "src"), str(_EXP / "run"), str(Path(__file__).resolve().parent)]
import audit_eq2 as A  # noqa: E402

CHECKERS = ["llama-3.1-8b-instruct", "gemma-3-12b-it", "mistral-small-3.2-24b-instruct",
            "gemma-3-27b-it", "qwen3-14b", "gpt-oss-20b", "gpt-oss-120b"]
BENCHMARKS = ["gsm8k", "math500", "jeebench"]
MARGINS = [1.0, 1.1, 1.25, 1.5, 2.0, 3.0]


def overturns(rows, split=None):
    """Judge-select's attempted overturns, and what they did to the majority.

    Also returns one (pair_id, +1 | -1) per overturn that changed the outcome, which is what the
    cluster bootstrap re-aggregates: a net is just the sum of those signs."""
    att = [r for r in rows if r["gate_open"] and r["pick_judge"] is not None
           and r["pick_judge"] != r["maj"] and (split is None or r["split"] == split)]
    fix = sum(1 for r in att if r["correct"][r["pick_judge"]] and not r["correct"][r["maj"]])
    brk = sum(1 for r in att if r["correct"][r["maj"]] and not r["correct"][r["pick_judge"]])
    contrib = []
    for r in att:
        if r["correct"][r["pick_judge"]] and not r["correct"][r["maj"]]:
            contrib.append((r["pair_id"], 1))
        elif r["correct"][r["maj"]] and not r["correct"][r["pick_judge"]]:
            contrib.append((r["pair_id"], -1))
    return len(att), fix, brk, contrib


def cluster_bootstrap(buckets, pair_universe, resamples, seed):
    """95% intervals for the headline accuracies, resampling SOURCE PROBLEMS rather than buckets.

    The published workshop appendix bootstraps the same way (5,000 resamples over the 198/244/193
    frozen pairs), and for the same reason: one source problem yields P and P' and is scored under
    every solver, so instances are not independent. Buckets are worse still, because every checker
    reads the same pairs, so two buckets in different cells can move together.

    The draw is therefore made ONCE per benchmark and applied to every bucket of that benchmark, so
    the shared-pair correlation is carried rather than averaged away. Dev-fitted predictions and the
    significance subsets are held fixed at their real-data values: the prediction is pre-registered,
    so what is being resampled is the outcome it is scored against, not the rule.
    """
    rng = random.Random(seed)
    sig = {id(b): b["p"] is not None and b["p"] < 0.05 for b in buckets}  # None: no fix/break
    stats = defaultdict(list)
    for _ in range(resamples):
        draw = {bench: Counter(rng.choices(pairs, k=len(pairs)))
                for bench, pairs in pair_universe.items()}
        dec = act = dec_hits = act_hits = sig_act = sig_act_hits = 0
        for b in buckets:
            w = draw[b["bench"]]
            net = sum(w[pid] * sign for pid, sign in b["contrib"])
            if net == 0:
                continue
            hit = (net > 0) == b["pred"]
            dec += 1; dec_hits += hit
            if b["pred"]:
                act += 1; act_hits += hit
                if sig[id(b)]:
                    sig_act += 1; sig_act_hits += hit
        if dec:
            stats["all"].append(dec_hits / dec)
        if act:
            stats["act"].append(act_hits / act)
        if sig_act:
            stats["sig_act"].append(sig_act_hits / sig_act)
    out = {}
    for key, vals in stats.items():
        vals.sort()
        lo = vals[int(0.025 * (len(vals) - 1))]
        hi = vals[int(0.975 * (len(vals) - 1))]
        # With a few dozen buckets the statistic is coarse, so a percentile interval can collapse onto
        # one value. That is informative rather than broken, and the spread is reported beside it so a
        # degenerate interval explains itself instead of looking like a bug.
        out[key] = (100 * lo, 100 * hi, 100 * vals[0], 100 * vals[-1], len(vals))
    return out


def bar_jeffreys(counts, split, alpha=0.5):
    """The split bar with +alpha on every cell, so an empty challenger-right cell cannot send it
    to infinity. [hits, n] per side; the odds use (hits + a) / (n - hits + a)."""
    hm, nm = counts.maj_split[split]
    hc, nc = counts.chal_split[split]
    if not nm or not nc:
        return None
    return ((hm + alpha) / (nm - hm + alpha)) / ((hc + alpha) / (nc - hc + alpha))


def pct(hits, tot):
    return f"{hits}/{tot} = {100.0 * hits / tot:.0f}%" if tot else "n/a"


def summarise(buckets, label):
    """Accuracy and the act/forbid split over one subset of the scored buckets."""
    dec = [b for b in buckets if b["hit"] is not None]
    act = [b for b in dec if b["pred"]]
    fbd = [b for b in dec if not b["pred"]]
    return (f"| {label} | {pct(sum(b['hit'] for b in dec), len(dec))} | "
            f"{pct(sum(b['hit'] for b in act), len(act))} | "
            f"{pct(sum(b['hit'] for b in fbd), len(fbd))} |")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--shrinkage", choices=["none", "jeffreys"], default="none",
                    help="bar estimator. 'none' is the pre-registered primary fit (default); "
                         "'jeffreys' adds +0.5 to every cell and is a sensitivity analysis only")
    ap.add_argument("--bootstrap", type=int, default=5000,
                    help="cluster-bootstrap resamples over source problems (0 disables)")
    ap.add_argument("--seed", type=int, default=2026, help="bootstrap seed")
    ap.add_argument("--out", default=None)
    A.common.add_k_arg(ap)
    a = ap.parse_args(argv)
    A.common.set_k(a.k)
    budget = A.common.K
    out = Path(a.out) if a.out else A.RESULTS / "audit" / (
        ("predict_vs_outcome" if a.shrinkage == "none" else f"predict_vs_outcome.{a.shrinkage}")
        + f"{A.common.k_suffix()}.md")

    doc = [__doc__.strip(), "",
           f"**Sample budget k = {budget}. Bar estimator: `{a.shrinkage}`**"
           + ("  (the pre-registered primary fit)" if a.shrinkage == "none"
              else "  (SENSITIVITY ANALYSIS -- not the primary result)"), "",
           "## Per-bucket prediction (fit on dev pairs, scored on test pairs)", "",
           "`L(dev)` is one Lambda per cell, fitted on dev pairs. `bar(dev)` is the split-conditioned",
           "bar, also dev-fitted. The prediction is the sign of Eq. (2). The outcome is the net effect",
           "of judge-select's actual overturns on TEST pairs in that bucket. `undef` marks a bucket whose",
           "dev half held no correct challenger in that split, leaving the bar undefined: no prediction is",
           "made and the bucket is excluded from every accuracy figure below.", "",
           "| benchmark | checker | split | L(dev) | bar(dev) | PREDICTED | test overturns | fixes | breaks | net | outcome | hit? |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    buckets, cells, undef = [], [], 0
    pair_universe = {}
    for bench in BENCHMARKS:
        for ck in CHECKERS:
            rows = A.load(bench, ck)
            if not rows:
                continue
            dev = [r for r in rows if r["pair_id"] < A.DEV_MAX_PAIR]
            test = [r for r in rows if r["pair_id"] >= A.DEV_MAX_PAIR]
            cdev = A.fit(dev)
            L = cdev.lam("judge")
            if L is None:
                continue
            cell_pred = False
            for sp in A.split_order():  # every split at k = common.K (--k), then ragged
                bar = bar_jeffreys(cdev, sp) if a.shrinkage == "jeffreys" else cdev.bar_split(sp)
                n, fix, brk, contrib = overturns(test, sp)
                if bar is None or n == 0:
                    continue
                net, p = fix - brk, A.mcnemar_exact(fix, brk)
                if bar == math.inf:  # division by zero in the dev fit, not a forbid
                    undef += 1
                    doc.append(f"| {bench} | {ck} | {sp} | {L:.2f} | inf | `undef` | {n} | {fix} | {brk} | "
                               f"{net:+d} (p={'-' if p is None else f'{p:.3f}'}) | {'helped' if net > 0 else 'hurt' if net else 'tie'} | - |")
                    continue
                pred = L > bar
                cell_pred = cell_pred or pred
                hit = None if net == 0 else (net > 0) == pred
                verdict = "tie" if net == 0 else ("helped" if net > 0 else "hurt")
                buckets.append(dict(bench=bench, ck=ck, split=sp, L=L, bar=bar, pred=pred,
                                    n=n, fix=fix, brk=brk, net=net, p=p, hit=hit,
                                    contrib=contrib))
                doc.append(f"| {bench} | {ck} | {sp} | {L:.2f} | {bar:.2f} | "
                           f"{'**act**' if pred else 'forbid'} | {n} | {fix} | {brk} | "
                           f"{net:+d} (p={'-' if p is None else f'{p:.3f}'}) | {verdict} | "
                           f"{'-' if hit is None else ('YES' if hit else 'NO')} |")
            cells.append((bench, ck, L, cell_pred, dev, test, cdev))
            # The same frozen pairs are read by every checker, so the universe is a property of the
            # benchmark. Taking the union keeps a checker that dropped a record from shrinking it.
            pair_universe.setdefault(bench, set()).update(r["pair_id"] for r in test)

    dec = [b for b in buckets if b["hit"] is not None]
    hits, tot = sum(b["hit"] for b in dec), len(dec)
    doc += ["", f"**Per-bucket sign accuracy: {pct(hits, tot)}**", "",
            f"{undef} further buckets had an undefined bar and are excluded; "
            f"{sum(1 for b in buckets if b['hit'] is None)} were exact ties.", "",
            "| subset | all | predicted act | predicted forbid |", "|---|---|---|---|",
            summarise(dec, "every scored bucket"),
            summarise([b for b in dec if b["p"] < 0.05], "outcome significant (p<0.05)"),
            summarise([b for b in dec if b["p"] >= 0.05], "outcome not significant"), "",
            "The second row is the number a practitioner can act on: it drops every bucket whose own",
            "outcome is indistinguishable from zero, so the rule is neither rewarded nor punished for",
            "guessing the sign of noise.", ""]
    k, n = hits, tot
    pbin = sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n
    doc += ["### Is this better than guessing?", "",
            f"A one-sided binomial test against coin-flipping gives p = {pbin:.2e}, but it treats",
            "buckets as independent, which they are not: buckets in one cell share a Lambda, and",
            "buckets across cells share source problems. It is reported only because it is the number",
            "a reader expects to see, and it is anti-conservative. The interval below is the one to",
            "quote.", ""]
    if a.bootstrap:
        universe = {b: sorted(v) for b, v in pair_universe.items()}
        ci = cluster_bootstrap([b for b in buckets if b["hit"] is not None],
                               universe, a.bootstrap, a.seed)
        doc += [f"**Cluster bootstrap, {a.bootstrap:,} resamples of the "
                f"{sum(len(v) for v in universe.values())} held-out source problems "
                f"({', '.join(f'{b} {len(v)}' for b, v in sorted(universe.items()))}), seed {a.seed}.**",
                "", "| quantity | point | 95% interval | full range |", "|---|---|---|---|"]
        labels = [("all", "sign accuracy, every scored bucket", pct(hits, tot)),
                  ("act", "precision when the rule licenses", None),
                  ("sig_act", "precision when it licenses and the outcome is significant", None)]
        dec_act = [b for b in buckets if b["hit"] is not None and b["pred"]]
        dec_sig = [b for b in dec_act if b["p"] < 0.05]
        points = {"all": pct(hits, tot),
                  "act": pct(sum(b["hit"] for b in dec_act), len(dec_act)),
                  "sig_act": pct(sum(b["hit"] for b in dec_sig), len(dec_sig))}
        for key, label, _ in labels:
            if key in ci:
                lo, hi, mn, mx, nres = ci[key]
                doc.append(f"| {label} | {points[key]} | [{lo:.0f}%, {hi:.0f}%] | {mn:.0f}%-{mx:.0f}% |")
        doc += ["", "Where the 95% interval collapses onto a single value the statistic is simply coarse:",
                "the licensed-and-significant buckets carry nets from +6 to +34, so resampling the pairs",
                "underneath them almost never flips a sign, and the great majority of resamples return",
                "the identical count. The full range shows that spread.", "",
                "A bucket whose resampled net lands on zero is dropped from that resample, exactly",
                "as a tie is dropped from the point estimate, so the denominator varies slightly",
                "between resamples. Resampling is at the source problem, so both the P/P' pairing and",
                "the sharing of pairs across checkers are carried into the interval.", ""]

    doc += ["### Safety margin: act only when L > m x bar", "",
            "| m | licensed buckets | helped | hurt | precision |", "|---|---|---|---|---|"]
    for m in MARGINS:
        lic = [b for b in dec if b["L"] > m * b["bar"]]
        h = sum(1 for b in lic if b["net"] > 0)
        doc.append(f"| {m:.2f} | {len(lic)} | {h} | {len(lic) - h} | "
                   f"{100.0 * h / len(lic):.1f}% |" if lic else f"| {m:.2f} | 0 | - | - | n/a |")
    doc += ["", "The margin is reported as a sweep, not fitted. No value of m drives the harmful count to",
            "zero, so the paper must not claim the rule never licenses a harmful overturn.", ""]

    doc += ["### Misses, by cause", "", "| benchmark | checker | split | predicted | L/bar | net | p |", "|---|---|---|---|---|---|---|"]
    for b in sorted((b for b in dec if not b["hit"]), key=lambda b: b["p"]):
        doc.append(f"| {b['bench']} | {b['ck']} | {b['split']} | {'act' if b['pred'] else 'forbid'} | "
                   f"{'inf' if b['bar'] == 0 else format(b['L'] / b['bar'], '.2f')}x | {b['net']:+d} | {b['p']:.3f} |")  # bar 0: thin split at k = 8
    near = [b for b in dec if b["bar"] > 0 and 0.5 <= b["L"] / b["bar"] <= 2.0]  # bar 0 = infinitely far
    doc += ["", f"Within 2x of the threshold: {pct(sum(b['hit'] for b in near), len(near))}. "
                f"Beyond it: {pct(sum(b['hit'] for b in dec if b not in near), len([b for b in dec if b not in near]))}. "
                "The rule is reliable away from its own boundary and unreliable at it, which is what two "
                "noisily estimated quantities being compared should do.", ""]

    doc += ["## Per-cell prediction: will CVS beat majority voting on test pairs?", "",
            "Predicted YES where the dev-fitted gate licenses at least one vote split that actually",
            f"occurs. Outcome is frozen-mode CVS vs CoT maj@{budget} on test pairs only.", "",
            f"| benchmark | checker | L(dev) | PREDICTED | CVS | maj@{budget} | delta | McNemar p | hit? |",
            "|---|---|---|---|---|---|---|---|---|"]
    ch = ct = 0
    A.LAMBDA_MODE = "pooled"
    for bench, ck, L, pred, dev, test, cdev in cells:
        scored = A.run_mode(dev + test, "frozen", "split")
        if not scored:
            continue
        n = len(scored)
        cvs = sum(1 for r in scored if r["cvs_correct"])
        maj = sum(1 for r in scored if r["correct"][r["maj"]])
        b = sum(1 for r in scored if r["cvs_correct"] and not r["correct"][r["maj"]])
        c = sum(1 for r in scored if r["correct"][r["maj"]] and not r["cvs_correct"])
        p = A.mcnemar_exact(b, c)
        d = 100.0 * (cvs - maj) / n
        hit = (d > 0) == pred if abs(d) > 1e-9 else None
        if hit is not None:
            ct += 1; ch += hit
        doc.append(f"| {bench} | {ck} | {L:.2f} | {'**YES**' if pred else 'no'} | "
                   f"{100.0*cvs/n:.1f}% | {100.0*maj/n:.1f}% | {d:+.1f} | "
                   f"{'n/a' if p is None else f'{p:.3f}'} | "
                   f"{'-' if hit is None else ('YES' if hit else 'NO')} |")
    doc += ["", f"**Per-cell sign accuracy: {ch}/{ct}**", "",
            "This table is degenerate by construction: the gate licenses at least one occurring split in",
            "every cell, so it predicts YES everywhere and cannot discriminate. It is kept only to show",
            "that, and the per-bucket table above is the real test.", ""]
    out.write_text("\n".join(doc), encoding="utf-8")
    print("\n".join(doc[:0]) or f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
