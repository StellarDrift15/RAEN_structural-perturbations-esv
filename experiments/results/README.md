# results/ layout

Every path here is built by a helper in `src/common.py` and nowhere else. If you need a new kind of
output, add a helper there rather than joining paths at the call site.

```
results/
  <benchmark>/                      gsm8k | math500 | jeebench
    solvers/<solver>/
      records.json                  4 CoT + 4 DQA samples per instance      (run/run_methods.py)
    verification/<solver>/
      self.json                     the solver verified its own candidates; the ONLY place the
                                    USC arm is measured, so the cross-check files depend on it
      <checker>.json                ESV v3 + judge-select by that checker   (run/run_esv3.py)
    checkers/<checker>/
      checker_alone.json            the checker solving the problem itself  (run/run_checker_alone.py)
    analysis/                       per-benchmark reports
  audit/                            cross-benchmark analysis                (analysis/*.py)
  archive/workshop/<benchmark>/     superseded AgenticSE-era reports, kept for provenance
```

## Why the role is in the directory name

The earlier layout was `results/<benchmark>/<model>/`, which could not say whether a folder held a
model's work as a *solver* or as a *checker*. `mistral-nemo` is both: a pool solver in the main grid
and a checker in several off-grid cells. The two namespaces shared one directory level and would have
collided outright had that model been given a solve-alone run.

## Reading a verification record

`verification/<solver>/<checker>.json` holds, per instance, the `esv3`, `judge_select` and `usc`
method blocks. In cross-check files the USC block carries `skipped: ...` and a null call — USC asks
the *solver*, not the checker, so it is measured once, in `self.json`. Analysis code must join it
from there; reading it from a cross-check file silently reports CoT maj@4 under USC's name.

## What is and is not in git

Tracking is currently mixed: some records are committed and some are not. This is unresolved and
should be settled before submission, together with the data-availability statement. The raw records
are ~400 MB in total; three JEEBench `records.json` files are 28-32 MB each.
