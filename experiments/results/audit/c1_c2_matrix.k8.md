The joint C1 x C2 matrix: is selection in scope, and is it licensed?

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

---

Sample budget k = 8.

## 1. How to read a row

- **C1 in scope `x/4`** -- how many of the 4 pool solvers (gemma-3-4b-it, mistral-nemo, granite-4.2-8b, phi-4) have `pass@8 > checker_alone` in this cell. `0/4` means even a
  perfect selector loses to simply asking the checker; `4/4` means every solver has
  headroom. The per-solver regimes behind the count are in Section 5 and in `c1_map.md`.
- **L(dev), bar(dev)** -- Lambda of judge-select's *selection* and the split-conditioned
  bar, both fitted on dev pairs only (pair_id < 60), solvers pooled.
- **C2 licensed** -- the sign of Eq. (2): `act` where `L > bar`, `forbid` otherwise,
  `undef` where the dev half held no correct challenger in that split, leaving the bar
  infinite. An `undef` row makes no prediction and is excluded from every tally.
- **outcome / hit?** -- what judge-select's overturns actually did on the held-out test
  pairs, and whether that matched the row's own dev-fitted prediction.

## 2. Headline: cells where C1 holds for at least one solver

20 of 21 cells, 390 buckets. These are the only cells where verified selection can beat
asking the checker directly, so they carry the paper's positive claim.

| benchmark | checker | split | C1 in scope | L(dev) | bar(dev) | C2 licensed | test overturns | fixes | breaks | net | p | outcome | hit? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 7-1 | 4/4 | 2.48 | 92.00 | forbid | 22 | 3 | 19 | -16 | 0.001 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 6-2 | 4/4 | 2.48 | 81.00 | forbid | 8 | 2 | 6 | -4 | 0.289 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 6-1-1 | 4/4 | 2.48 | 69.00 | forbid | 15 | 1 | 14 | -13 | 0.001 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 5-3 | 4/4 | 2.48 | 1.88 | **act** | 9 | 2 | 7 | -5 | 0.180 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 5-1-1-1 | 4/4 | 2.48 | 33.00 | forbid | 3 | 0 | 2 | -2 | 0.500 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 4-3-1 | 4/4 | 2.48 | 1.56 | **act** | 7 | 1 | 5 | -4 | 0.219 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 4-2-1-1 | 4/4 | 2.48 | 9.75 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| gsm8k | llama-3.1-8b-instruct | 4-1-1-1-1 | 4/4 | 2.48 | 0.00 | **act** | 4 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 4-4 | 4/4 | 2.48 | 0.17 | **act** | 4 | 1 | 2 | -1 | 1.000 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 3-3-1-1 | 4/4 | 2.48 | 0.00 | **act** | 2 | 0 | 1 | -1 | 1.000 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 3-2-2-1 | 4/4 | 2.48 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | llama-3.1-8b-instruct | 3-2-1-1-1 | 4/4 | 2.48 | 5.50 | forbid | 7 | 1 | 5 | -4 | 0.219 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 4/4 | 2.48 | 45.33 | forbid | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | llama-3.1-8b-instruct | 2-2-2-1-1 | 4/4 | 2.48 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 4/4 | 2.48 | 0.00 | **act** | 3 | 0 | 0 | +0 | - | tie | - |
| gsm8k | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 4/4 | 2.48 | 3.40 | forbid | 4 | 0 | 1 | -1 | 1.000 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 2.48 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gemma-3-12b-it | 7-1 | 4/4 | 5.86 | 92.00 | forbid | 17 | 4 | 13 | -9 | 0.049 | hurt | YES |
| gsm8k | gemma-3-12b-it | 6-2 | 4/4 | 5.86 | 81.00 | forbid | 12 | 3 | 8 | -5 | 0.227 | hurt | YES |
| gsm8k | gemma-3-12b-it | 6-1-1 | 4/4 | 5.86 | 69.00 | forbid | 6 | 0 | 4 | -4 | 0.125 | hurt | YES |
| gsm8k | gemma-3-12b-it | 5-3 | 4/4 | 5.86 | 1.88 | **act** | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| gsm8k | gemma-3-12b-it | 5-1-1-1 | 4/4 | 5.86 | 33.00 | forbid | 1 | 1 | 0 | +1 | 1.000 | helped | NO |
| gsm8k | gemma-3-12b-it | 4-3-1 | 4/4 | 5.86 | 1.56 | **act** | 5 | 2 | 3 | -1 | 1.000 | hurt | NO |
| gsm8k | gemma-3-12b-it | 4-2-1-1 | 4/4 | 5.86 | 9.75 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| gsm8k | gemma-3-12b-it | 4-1-1-1-1 | 4/4 | 5.86 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-12b-it | 4-4 | 4/4 | 5.86 | 0.17 | **act** | 5 | 1 | 3 | -2 | 0.625 | hurt | NO |
| gsm8k | gemma-3-12b-it | 3-2-2-1 | 4/4 | 5.86 | inf | `undef` | 3 | 1 | 2 | -1 | 1.000 | hurt | - |
| gsm8k | gemma-3-12b-it | 3-2-1-1-1 | 4/4 | 5.86 | 5.50 | **act** | 4 | 0 | 3 | -3 | 0.250 | hurt | NO |
| gsm8k | gemma-3-12b-it | 2-2-2-1-1 | 4/4 | 5.86 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-12b-it | 2-2-1-1-1-1 | 4/4 | 5.86 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gemma-3-12b-it | 2-1-1-1-1-1-1 | 4/4 | 5.86 | 3.40 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 4/4 | 5.86 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 7-1 | 4/4 | 6.13 | 92.00 | forbid | 11 | 4 | 7 | -3 | 0.549 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 6-2 | 4/4 | 6.13 | 81.00 | forbid | 9 | 2 | 6 | -4 | 0.289 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 6-1-1 | 4/4 | 6.13 | 69.00 | forbid | 6 | 1 | 4 | -3 | 0.375 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 5-3 | 4/4 | 6.13 | 1.88 | **act** | 8 | 2 | 6 | -4 | 0.289 | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 5-1-1-1 | 4/4 | 6.13 | 33.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 4-3-1 | 4/4 | 6.13 | 1.56 | **act** | 3 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 4-2-1-1 | 4/4 | 6.13 | 9.75 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 4/4 | 6.13 | 0.00 | **act** | 3 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 4-4 | 4/4 | 6.13 | 0.17 | **act** | 3 | 0 | 2 | -2 | 0.500 | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 3-2-2-1 | 4/4 | 6.13 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 4/4 | 6.13 | 5.50 | **act** | 4 | 1 | 2 | -1 | 1.000 | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 4/4 | 6.13 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 4/4 | 6.13 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 4/4 | 6.13 | 3.40 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 6.13 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gemma-3-27b-it | 7-1 | 3/4 | 5.55 | 92.00 | forbid | 5 | 3 | 2 | +1 | 1.000 | helped | NO |
| gsm8k | gemma-3-27b-it | 6-2 | 3/4 | 5.55 | 81.00 | forbid | 8 | 2 | 5 | -3 | 0.453 | hurt | YES |
| gsm8k | gemma-3-27b-it | 6-1-1 | 3/4 | 5.55 | 69.00 | forbid | 3 | 0 | 2 | -2 | 0.500 | hurt | YES |
| gsm8k | gemma-3-27b-it | 5-3 | 3/4 | 5.55 | 1.88 | **act** | 5 | 2 | 3 | -1 | 1.000 | hurt | NO |
| gsm8k | gemma-3-27b-it | 5-1-1-1 | 3/4 | 5.55 | 33.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | gemma-3-27b-it | 4-3-1 | 3/4 | 5.55 | 1.56 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gemma-3-27b-it | 4-2-1-1 | 3/4 | 5.55 | 9.75 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| gsm8k | gemma-3-27b-it | 4-1-1-1-1 | 3/4 | 5.55 | 0.00 | **act** | 3 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-27b-it | 4-4 | 3/4 | 5.55 | 0.17 | **act** | 3 | 1 | 2 | -1 | 1.000 | hurt | NO |
| gsm8k | gemma-3-27b-it | 3-2-2-1 | 3/4 | 5.55 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| gsm8k | gemma-3-27b-it | 3-2-1-1-1 | 3/4 | 5.55 | 5.50 | **act** | 4 | 0 | 3 | -3 | 0.250 | hurt | NO |
| gsm8k | gemma-3-27b-it | 2-2-2-1-1 | 3/4 | 5.55 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gemma-3-27b-it | 2-2-1-1-1-1 | 3/4 | 5.55 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-27b-it | 2-1-1-1-1-1-1 | 3/4 | 5.55 | 3.40 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 3/4 | 5.55 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| gsm8k | qwen3-14b | 7-1 | 2/4 | 12.57 | 92.00 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| gsm8k | qwen3-14b | 6-2 | 2/4 | 12.57 | 81.00 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| gsm8k | qwen3-14b | 6-1-1 | 2/4 | 12.57 | 69.00 | forbid | 1 | 0 | 1 | -1 | 1.000 | hurt | YES |
| gsm8k | qwen3-14b | 5-3 | 2/4 | 12.57 | 1.88 | **act** | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| gsm8k | qwen3-14b | 5-1-1-1 | 2/4 | 12.57 | 33.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | qwen3-14b | 4-3-1 | 2/4 | 12.57 | 1.56 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 4-2-1-1 | 2/4 | 12.57 | 9.75 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 4-1-1-1-1 | 2/4 | 12.57 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 4-4 | 2/4 | 12.57 | 0.17 | **act** | 4 | 1 | 3 | -2 | 0.625 | hurt | NO |
| gsm8k | qwen3-14b | 3-3-1-1 | 2/4 | 12.57 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 3-2-2-1 | 2/4 | 12.57 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | qwen3-14b | 3-2-1-1-1 | 2/4 | 12.57 | 5.50 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 2-2-2-1-1 | 2/4 | 12.57 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 2-2-1-1-1-1 | 2/4 | 12.57 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 2-1-1-1-1-1-1 | 2/4 | 12.57 | 3.40 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 1-1-1-1-1-1-1-1 | 2/4 | 12.57 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gpt-oss-20b | 7-1 | 2/4 | 15.30 | 92.00 | forbid | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| gsm8k | gpt-oss-20b | 6-2 | 2/4 | 15.30 | 81.00 | forbid | 9 | 4 | 5 | -1 | 1.000 | hurt | YES |
| gsm8k | gpt-oss-20b | 6-1-1 | 2/4 | 15.30 | 69.00 | forbid | 1 | 0 | 1 | -1 | 1.000 | hurt | YES |
| gsm8k | gpt-oss-20b | 5-3 | 2/4 | 15.30 | 1.88 | **act** | 5 | 3 | 2 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 5-1-1-1 | 2/4 | 15.30 | 33.00 | forbid | 2 | 1 | 0 | +1 | 1.000 | helped | NO |
| gsm8k | gpt-oss-20b | 4-3-1 | 2/4 | 15.30 | 1.56 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-20b | 4-2-1-1 | 2/4 | 15.30 | 9.75 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 4-1-1-1-1 | 2/4 | 15.30 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-20b | 4-4 | 2/4 | 15.30 | 0.17 | **act** | 4 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | gpt-oss-20b | 3-3-1-1 | 2/4 | 15.30 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 3-2-2-1 | 2/4 | 15.30 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| gsm8k | gpt-oss-20b | 3-2-1-1-1 | 2/4 | 15.30 | 5.50 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-20b | 3-1-1-1-1-1 | 2/4 | 15.30 | 45.33 | forbid | 1 | 1 | 0 | +1 | 1.000 | helped | NO |
| gsm8k | gpt-oss-20b | 2-2-2-1-1 | 2/4 | 15.30 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 2-2-1-1-1-1 | 2/4 | 15.30 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 2-1-1-1-1-1-1 | 2/4 | 15.30 | 3.40 | **act** | 3 | 2 | 0 | +2 | 0.500 | helped | YES |
| math500 | llama-3.1-8b-instruct | 7-1 | 4/4 | 2.48 | inf | `undef` | 35 | 0 | 30 | -30 | 0.000 | hurt | - |
| math500 | llama-3.1-8b-instruct | 6-2 | 4/4 | 2.48 | 64.00 | forbid | 13 | 3 | 7 | -4 | 0.344 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 6-1-1 | 4/4 | 2.48 | 465.00 | forbid | 19 | 1 | 14 | -13 | 0.001 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 5-3 | 4/4 | 2.48 | 10.00 | forbid | 8 | 5 | 1 | +4 | 0.219 | helped | NO |
| math500 | llama-3.1-8b-instruct | 5-2-1 | 4/4 | 2.48 | 5.50 | forbid | 11 | 3 | 6 | -3 | 0.508 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 5-1-1-1 | 4/4 | 2.48 | 8.00 | forbid | 11 | 1 | 5 | -4 | 0.219 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 4-3-1 | 4/4 | 2.48 | 5.00 | forbid | 16 | 6 | 5 | +1 | 1.000 | helped | NO |
| math500 | llama-3.1-8b-instruct | 4-2-2 | 4/4 | 2.48 | 0.00 | **act** | 3 | 1 | 2 | -1 | 1.000 | hurt | NO |
| math500 | llama-3.1-8b-instruct | 4-2-1-1 | 4/4 | 2.48 | inf | `undef` | 15 | 0 | 7 | -7 | 0.016 | hurt | - |
| math500 | llama-3.1-8b-instruct | 4-1-1-1-1 | 4/4 | 2.48 | 46.00 | forbid | 21 | 3 | 11 | -8 | 0.057 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 4-4 | 4/4 | 2.48 | 1.00 | **act** | 3 | 1 | 2 | -1 | 1.000 | hurt | NO |
| math500 | llama-3.1-8b-instruct | 3-3-2 | 4/4 | 2.48 | 0.00 | **act** | 3 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | llama-3.1-8b-instruct | 3-3-1-1 | 4/4 | 2.48 | 56.00 | forbid | 5 | 0 | 1 | -1 | 1.000 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 3-2-1-1-1 | 4/4 | 2.48 | 4.46 | forbid | 27 | 4 | 9 | -5 | 0.267 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 4/4 | 2.48 | inf | `undef` | 26 | 2 | 6 | -4 | 0.289 | hurt | - |
| math500 | llama-3.1-8b-instruct | 2-2-2-1-1 | 4/4 | 2.48 | 0.00 | **act** | 4 | 0 | 0 | +0 | - | tie | - |
| math500 | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 4/4 | 2.48 | 2.88 | forbid | 28 | 4 | 3 | +1 | 1.000 | helped | NO |
| math500 | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 4/4 | 2.48 | 7.00 | forbid | 43 | 3 | 8 | -5 | 0.227 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 2.48 | 1.17 | **act** | 40 | 4 | 1 | +3 | 0.375 | helped | YES |
| math500 | llama-3.1-8b-instruct | ragged | 4/4 | 2.48 | inf | `undef` | 19 | 4 | 6 | -2 | 0.754 | hurt | - |
| math500 | gemma-3-12b-it | 7-1 | 3/4 | 6.99 | inf | `undef` | 19 | 0 | 17 | -17 | 0.000 | hurt | - |
| math500 | gemma-3-12b-it | 6-2 | 3/4 | 6.99 | 64.00 | forbid | 8 | 3 | 4 | -1 | 1.000 | hurt | YES |
| math500 | gemma-3-12b-it | 6-1-1 | 3/4 | 6.99 | 465.00 | forbid | 6 | 0 | 4 | -4 | 0.125 | hurt | YES |
| math500 | gemma-3-12b-it | 5-3 | 3/4 | 6.99 | 10.00 | forbid | 8 | 7 | 1 | +6 | 0.070 | helped | NO |
| math500 | gemma-3-12b-it | 5-2-1 | 3/4 | 6.99 | 5.50 | **act** | 5 | 1 | 3 | -2 | 0.625 | hurt | NO |
| math500 | gemma-3-12b-it | 5-1-1-1 | 3/4 | 6.99 | 8.00 | forbid | 10 | 3 | 5 | -2 | 0.727 | hurt | YES |
| math500 | gemma-3-12b-it | 4-3-1 | 3/4 | 6.99 | 5.00 | **act** | 13 | 5 | 2 | +3 | 0.453 | helped | YES |
| math500 | gemma-3-12b-it | 4-2-2 | 3/4 | 6.99 | 0.00 | **act** | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-12b-it | 4-2-1-1 | 3/4 | 6.99 | inf | `undef` | 14 | 6 | 1 | +5 | 0.125 | helped | - |
| math500 | gemma-3-12b-it | 4-1-1-1-1 | 3/4 | 6.99 | 46.00 | forbid | 13 | 3 | 4 | -1 | 1.000 | hurt | YES |
| math500 | gemma-3-12b-it | 4-4 | 3/4 | 6.99 | 1.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gemma-3-12b-it | 3-3-2 | 3/4 | 6.99 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| math500 | gemma-3-12b-it | 3-3-1-1 | 3/4 | 6.99 | 56.00 | forbid | 2 | 0 | 2 | -2 | 0.500 | hurt | YES |
| math500 | gemma-3-12b-it | 3-2-1-1-1 | 3/4 | 6.99 | 4.46 | **act** | 23 | 10 | 4 | +6 | 0.180 | helped | YES |
| math500 | gemma-3-12b-it | 3-1-1-1-1-1 | 3/4 | 6.99 | inf | `undef` | 13 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-12b-it | 2-2-2-1-1 | 3/4 | 6.99 | 0.00 | **act** | 6 | 2 | 1 | +1 | 1.000 | helped | YES |
| math500 | gemma-3-12b-it | 2-2-1-1-1-1 | 3/4 | 6.99 | 2.88 | **act** | 18 | 7 | 2 | +5 | 0.180 | helped | YES |
| math500 | gemma-3-12b-it | 2-1-1-1-1-1-1 | 3/4 | 6.99 | 7.00 | forbid | 26 | 10 | 3 | +7 | 0.092 | helped | NO |
| math500 | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 3/4 | 6.99 | 1.17 | **act** | 28 | 7 | 0 | +7 | 0.016 | helped | YES |
| math500 | gemma-3-12b-it | ragged | 3/4 | 6.99 | inf | `undef` | 16 | 6 | 4 | +2 | 0.754 | helped | - |
| math500 | mistral-small-3.2-24b-instruct | 7-1 | 3/4 | 4.68 | inf | `undef` | 18 | 0 | 14 | -14 | 0.000 | hurt | - |
| math500 | mistral-small-3.2-24b-instruct | 6-2 | 3/4 | 4.68 | 64.00 | forbid | 16 | 4 | 9 | -5 | 0.267 | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 6-1-1 | 3/4 | 4.68 | 465.00 | forbid | 14 | 2 | 9 | -7 | 0.065 | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 5-3 | 3/4 | 4.68 | 10.00 | forbid | 10 | 8 | 2 | +6 | 0.109 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 5-2-1 | 3/4 | 4.68 | 5.50 | forbid | 8 | 4 | 3 | +1 | 1.000 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 5-1-1-1 | 3/4 | 4.68 | 8.00 | forbid | 7 | 2 | 2 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-3-1 | 3/4 | 4.68 | 5.00 | forbid | 9 | 5 | 2 | +3 | 0.453 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 4-2-2 | 3/4 | 4.68 | 0.00 | **act** | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-2-1-1 | 3/4 | 4.68 | inf | `undef` | 17 | 5 | 5 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 3/4 | 4.68 | 46.00 | forbid | 12 | 3 | 1 | +2 | 0.625 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 4-4 | 3/4 | 4.68 | 1.00 | **act** | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 3-3-2 | 3/4 | 4.68 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 3-3-1-1 | 3/4 | 4.68 | 56.00 | forbid | 4 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 3/4 | 4.68 | 4.46 | **act** | 26 | 7 | 9 | -2 | 0.804 | hurt | NO |
| math500 | mistral-small-3.2-24b-instruct | 3-1-1-1-1-1 | 3/4 | 4.68 | inf | `undef` | 14 | 3 | 3 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 2-2-2-2 | 3/4 | 4.68 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 3/4 | 4.68 | 0.00 | **act** | 6 | 1 | 2 | -1 | 1.000 | hurt | NO |
| math500 | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 3/4 | 4.68 | 2.88 | **act** | 23 | 7 | 3 | +4 | 0.344 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 3/4 | 4.68 | 7.00 | forbid | 41 | 10 | 7 | +3 | 0.629 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 3/4 | 4.68 | 1.17 | **act** | 35 | 4 | 1 | +3 | 0.375 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | ragged | 3/4 | 4.68 | inf | `undef` | 15 | 6 | 4 | +2 | 0.754 | helped | - |
| math500 | gemma-3-27b-it | 7-1 | 2/4 | 6.26 | inf | `undef` | 20 | 0 | 17 | -17 | 0.000 | hurt | - |
| math500 | gemma-3-27b-it | 6-2 | 2/4 | 6.26 | 64.00 | forbid | 8 | 4 | 2 | +2 | 0.688 | helped | NO |
| math500 | gemma-3-27b-it | 6-1-1 | 2/4 | 6.26 | 465.00 | forbid | 10 | 1 | 7 | -6 | 0.070 | hurt | YES |
| math500 | gemma-3-27b-it | 5-3 | 2/4 | 6.26 | 10.00 | forbid | 10 | 7 | 2 | +5 | 0.180 | helped | NO |
| math500 | gemma-3-27b-it | 5-2-1 | 2/4 | 6.26 | 5.50 | **act** | 7 | 3 | 2 | +1 | 1.000 | helped | YES |
| math500 | gemma-3-27b-it | 5-1-1-1 | 2/4 | 6.26 | 8.00 | forbid | 12 | 3 | 5 | -2 | 0.727 | hurt | YES |
| math500 | gemma-3-27b-it | 4-3-1 | 2/4 | 6.26 | 5.00 | **act** | 14 | 7 | 2 | +5 | 0.180 | helped | YES |
| math500 | gemma-3-27b-it | 4-2-2 | 2/4 | 6.26 | 0.00 | **act** | 2 | 0 | 2 | -2 | 0.500 | hurt | NO |
| math500 | gemma-3-27b-it | 4-2-1-1 | 2/4 | 6.26 | inf | `undef` | 15 | 4 | 2 | +2 | 0.688 | helped | - |
| math500 | gemma-3-27b-it | 4-1-1-1-1 | 2/4 | 6.26 | 46.00 | forbid | 13 | 4 | 3 | +1 | 1.000 | helped | NO |
| math500 | gemma-3-27b-it | 4-4 | 2/4 | 6.26 | 1.00 | **act** | 3 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-27b-it | 3-3-2 | 2/4 | 6.26 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| math500 | gemma-3-27b-it | 3-3-1-1 | 2/4 | 6.26 | 56.00 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| math500 | gemma-3-27b-it | 3-2-1-1-1 | 2/4 | 6.26 | 4.46 | **act** | 21 | 10 | 2 | +8 | 0.039 | helped | YES |
| math500 | gemma-3-27b-it | 3-1-1-1-1-1 | 2/4 | 6.26 | inf | `undef` | 13 | 4 | 2 | +2 | 0.688 | helped | - |
| math500 | gemma-3-27b-it | 2-2-2-2 | 2/4 | 6.26 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| math500 | gemma-3-27b-it | 2-2-2-1-1 | 2/4 | 6.26 | 0.00 | **act** | 5 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-27b-it | 2-2-1-1-1-1 | 2/4 | 6.26 | 2.88 | **act** | 21 | 7 | 3 | +4 | 0.344 | helped | YES |
| math500 | gemma-3-27b-it | 2-1-1-1-1-1-1 | 2/4 | 6.26 | 7.00 | forbid | 33 | 13 | 4 | +9 | 0.049 | helped | NO |
| math500 | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 2/4 | 6.26 | 1.17 | **act** | 36 | 5 | 1 | +4 | 0.219 | helped | YES |
| math500 | gemma-3-27b-it | ragged | 2/4 | 6.26 | inf | `undef` | 15 | 4 | 5 | -1 | 1.000 | hurt | - |
| math500 | qwen3-14b | 7-1 | 1/4 | 25.10 | inf | `undef` | 9 | 1 | 5 | -4 | 0.219 | hurt | - |
| math500 | qwen3-14b | 6-2 | 1/4 | 25.10 | 64.00 | forbid | 6 | 4 | 1 | +3 | 0.375 | helped | NO |
| math500 | qwen3-14b | 6-1-1 | 1/4 | 25.10 | 465.00 | forbid | 2 | 1 | 0 | +1 | 1.000 | helped | NO |
| math500 | qwen3-14b | 5-3 | 1/4 | 25.10 | 10.00 | **act** | 11 | 10 | 1 | +9 | 0.012 | helped | YES |
| math500 | qwen3-14b | 5-2-1 | 1/4 | 25.10 | 5.50 | **act** | 6 | 4 | 0 | +4 | 0.125 | helped | YES |
| math500 | qwen3-14b | 5-1-1-1 | 1/4 | 25.10 | 8.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| math500 | qwen3-14b | 4-3-1 | 1/4 | 25.10 | 5.00 | **act** | 12 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | qwen3-14b | 4-2-2 | 1/4 | 25.10 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | qwen3-14b | 4-2-1-1 | 1/4 | 25.10 | inf | `undef` | 9 | 8 | 0 | +8 | 0.008 | helped | - |
| math500 | qwen3-14b | 4-1-1-1-1 | 1/4 | 25.10 | 46.00 | forbid | 9 | 6 | 1 | +5 | 0.125 | helped | NO |
| math500 | qwen3-14b | 4-4 | 1/4 | 25.10 | 1.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | qwen3-14b | 3-3-2 | 1/4 | 25.10 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | qwen3-14b | 3-3-1-1 | 1/4 | 25.10 | 56.00 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| math500 | qwen3-14b | 3-2-1-1-1 | 1/4 | 25.10 | 4.46 | **act** | 15 | 10 | 2 | +8 | 0.039 | helped | YES |
| math500 | qwen3-14b | 3-1-1-1-1-1 | 1/4 | 25.10 | inf | `undef` | 8 | 5 | 0 | +5 | 0.062 | helped | - |
| math500 | qwen3-14b | 2-2-2-1-1 | 1/4 | 25.10 | 0.00 | **act** | 4 | 3 | 0 | +3 | 0.250 | helped | YES |
| math500 | qwen3-14b | 2-2-1-1-1-1 | 1/4 | 25.10 | 2.88 | **act** | 14 | 12 | 1 | +11 | 0.003 | helped | YES |
| math500 | qwen3-14b | 2-1-1-1-1-1-1 | 1/4 | 25.10 | 7.00 | **act** | 23 | 18 | 0 | +18 | 0.000 | helped | YES |
| math500 | qwen3-14b | 1-1-1-1-1-1-1-1 | 1/4 | 25.10 | 1.17 | **act** | 14 | 10 | 0 | +10 | 0.002 | helped | YES |
| math500 | qwen3-14b | ragged | 1/4 | 25.10 | inf | `undef` | 11 | 6 | 2 | +4 | 0.289 | helped | - |
| math500 | gpt-oss-20b | 7-1 | 1/4 | 48.81 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gpt-oss-20b | 6-2 | 1/4 | 48.81 | 64.00 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| math500 | gpt-oss-20b | 6-1-1 | 1/4 | 48.81 | 465.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gpt-oss-20b | 5-3 | 1/4 | 48.81 | 10.00 | **act** | 11 | 10 | 1 | +9 | 0.012 | helped | YES |
| math500 | gpt-oss-20b | 5-2-1 | 1/4 | 48.81 | 5.50 | **act** | 6 | 5 | 1 | +4 | 0.219 | helped | YES |
| math500 | gpt-oss-20b | 5-1-1-1 | 1/4 | 48.81 | 8.00 | **act** | 5 | 3 | 0 | +3 | 0.250 | helped | YES |
| math500 | gpt-oss-20b | 4-3-1 | 1/4 | 48.81 | 5.00 | **act** | 7 | 5 | 0 | +5 | 0.062 | helped | YES |
| math500 | gpt-oss-20b | 4-2-2 | 1/4 | 48.81 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-20b | 4-2-1-1 | 1/4 | 48.81 | inf | `undef` | 8 | 8 | 0 | +8 | 0.008 | helped | - |
| math500 | gpt-oss-20b | 4-1-1-1-1 | 1/4 | 48.81 | 46.00 | **act** | 7 | 5 | 1 | +4 | 0.219 | helped | YES |
| math500 | gpt-oss-20b | 4-4 | 1/4 | 48.81 | 1.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-20b | 3-3-2 | 1/4 | 48.81 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| math500 | gpt-oss-20b | 3-3-1-1 | 1/4 | 48.81 | 56.00 | forbid | 4 | 4 | 0 | +4 | 0.125 | helped | NO |
| math500 | gpt-oss-20b | 3-2-1-1-1 | 1/4 | 48.81 | 4.46 | **act** | 16 | 15 | 0 | +15 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | 3-1-1-1-1-1 | 1/4 | 48.81 | inf | `undef` | 6 | 4 | 0 | +4 | 0.125 | helped | - |
| math500 | gpt-oss-20b | 2-2-2-1-1 | 1/4 | 48.81 | 0.00 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| math500 | gpt-oss-20b | 2-2-1-1-1-1 | 1/4 | 48.81 | 2.88 | **act** | 14 | 13 | 1 | +12 | 0.002 | helped | YES |
| math500 | gpt-oss-20b | 2-1-1-1-1-1-1 | 1/4 | 48.81 | 7.00 | **act** | 18 | 16 | 1 | +15 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | 1-1-1-1-1-1-1-1 | 1/4 | 48.81 | 1.17 | **act** | 15 | 13 | 0 | +13 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | ragged | 1/4 | 48.81 | inf | `undef` | 7 | 6 | 0 | +6 | 0.031 | helped | - |
| math500 | gpt-oss-120b | 7-1 | 1/4 | 66.15 | inf | `undef` | 3 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gpt-oss-120b | 6-2 | 1/4 | 66.15 | 64.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| math500 | gpt-oss-120b | 6-1-1 | 1/4 | 66.15 | 465.00 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| math500 | gpt-oss-120b | 5-3 | 1/4 | 66.15 | 10.00 | **act** | 10 | 10 | 0 | +10 | 0.002 | helped | YES |
| math500 | gpt-oss-120b | 5-2-1 | 1/4 | 66.15 | 5.50 | **act** | 5 | 5 | 0 | +5 | 0.062 | helped | YES |
| math500 | gpt-oss-120b | 5-1-1-1 | 1/4 | 66.15 | 8.00 | **act** | 5 | 3 | 1 | +2 | 0.625 | helped | YES |
| math500 | gpt-oss-120b | 4-3-1 | 1/4 | 66.15 | 5.00 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | gpt-oss-120b | 4-2-2 | 1/4 | 66.15 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-120b | 4-2-1-1 | 1/4 | 66.15 | inf | `undef` | 8 | 7 | 0 | +7 | 0.016 | helped | - |
| math500 | gpt-oss-120b | 4-1-1-1-1 | 1/4 | 66.15 | 46.00 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| math500 | gpt-oss-120b | 4-4 | 1/4 | 66.15 | 1.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-120b | 3-3-2 | 1/4 | 66.15 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-120b | 3-3-1-1 | 1/4 | 66.15 | 56.00 | **act** | 5 | 4 | 1 | +3 | 0.375 | helped | YES |
| math500 | gpt-oss-120b | 3-2-1-1-1 | 1/4 | 66.15 | 4.46 | **act** | 13 | 12 | 0 | +12 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | 3-1-1-1-1-1 | 1/4 | 66.15 | inf | `undef` | 4 | 4 | 0 | +4 | 0.125 | helped | - |
| math500 | gpt-oss-120b | 2-2-2-1-1 | 1/4 | 66.15 | 0.00 | **act** | 5 | 5 | 0 | +5 | 0.062 | helped | YES |
| math500 | gpt-oss-120b | 2-2-1-1-1-1 | 1/4 | 66.15 | 2.88 | **act** | 12 | 11 | 0 | +11 | 0.001 | helped | YES |
| math500 | gpt-oss-120b | 2-1-1-1-1-1-1 | 1/4 | 66.15 | 7.00 | **act** | 18 | 17 | 0 | +17 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | 1-1-1-1-1-1-1-1 | 1/4 | 66.15 | 1.17 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| math500 | gpt-oss-120b | ragged | 1/4 | 66.15 | inf | `undef` | 6 | 6 | 0 | +6 | 0.031 | helped | - |
| jeebench | llama-3.1-8b-instruct | 7-1 | 4/4 | 2.02 | 173.71 | forbid | 24 | 2 | 19 | -17 | 0.000 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 6-2 | 4/4 | 2.02 | 0.74 | **act** | 17 | 5 | 7 | -2 | 0.774 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 6-1-1 | 4/4 | 2.02 | 6.31 | forbid | 7 | 2 | 3 | -1 | 1.000 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-3 | 4/4 | 2.02 | 10.00 | forbid | 8 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-2-1 | 4/4 | 2.02 | 29.29 | forbid | 17 | 2 | 10 | -8 | 0.039 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-1-1-1 | 4/4 | 2.02 | 6.00 | forbid | 17 | 1 | 8 | -7 | 0.039 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-3-1 | 4/4 | 2.02 | 1.00 | **act** | 24 | 7 | 10 | -3 | 0.629 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 4-2-2 | 4/4 | 2.02 | 4.38 | forbid | 9 | 1 | 6 | -5 | 0.125 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-2-1-1 | 4/4 | 2.02 | 1.67 | **act** | 13 | 3 | 3 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | 4-1-1-1-1 | 4/4 | 2.02 | 6.82 | forbid | 10 | 0 | 5 | -5 | 0.062 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-4 | 4/4 | 2.02 | 0.06 | **act** | 5 | 3 | 1 | +2 | 0.625 | helped | YES |
| jeebench | llama-3.1-8b-instruct | 3-3-2 | 4/4 | 2.02 | 0.60 | **act** | 7 | 2 | 1 | +1 | 1.000 | helped | YES |
| jeebench | llama-3.1-8b-instruct | 3-3-1-1 | 4/4 | 2.02 | 16.00 | forbid | 6 | 1 | 4 | -3 | 0.375 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 3-2-2-1 | 4/4 | 2.02 | 5.71 | forbid | 22 | 3 | 5 | -2 | 0.727 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 3-2-1-1-1 | 4/4 | 2.02 | 1.00 | **act** | 27 | 2 | 6 | -4 | 0.289 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 4/4 | 2.02 | 9.12 | forbid | 20 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 2-2-2-2 | 4/4 | 2.02 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| jeebench | llama-3.1-8b-instruct | 2-2-2-1-1 | 4/4 | 2.02 | 2.17 | forbid | 5 | 0 | 0 | +0 | - | tie | - |
| jeebench | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 4/4 | 2.02 | 1.28 | **act** | 22 | 0 | 4 | -4 | 0.125 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 4/4 | 2.02 | 3.19 | forbid | 38 | 1 | 6 | -5 | 0.125 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 2.02 | 0.00 | **act** | 16 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | ragged | 4/4 | 2.02 | 2.01 | **act** | 74 | 13 | 16 | -3 | 0.711 | hurt | NO |
| jeebench | gemma-3-12b-it | 7-1 | 4/4 | 2.39 | 173.71 | forbid | 39 | 4 | 29 | -25 | 0.000 | hurt | YES |
| jeebench | gemma-3-12b-it | 6-2 | 4/4 | 2.39 | 0.74 | **act** | 19 | 5 | 10 | -5 | 0.302 | hurt | NO |
| jeebench | gemma-3-12b-it | 6-1-1 | 4/4 | 2.39 | 6.31 | forbid | 13 | 3 | 5 | -2 | 0.727 | hurt | YES |
| jeebench | gemma-3-12b-it | 5-3 | 4/4 | 2.39 | 10.00 | forbid | 6 | 0 | 3 | -3 | 0.250 | hurt | YES |
| jeebench | gemma-3-12b-it | 5-2-1 | 4/4 | 2.39 | 29.29 | forbid | 21 | 5 | 13 | -8 | 0.096 | hurt | YES |
| jeebench | gemma-3-12b-it | 5-1-1-1 | 4/4 | 2.39 | 6.00 | forbid | 10 | 0 | 5 | -5 | 0.062 | hurt | YES |
| jeebench | gemma-3-12b-it | 4-3-1 | 4/4 | 2.39 | 1.00 | **act** | 23 | 8 | 3 | +5 | 0.227 | helped | YES |
| jeebench | gemma-3-12b-it | 4-2-2 | 4/4 | 2.39 | 4.38 | forbid | 7 | 1 | 3 | -2 | 0.625 | hurt | YES |
| jeebench | gemma-3-12b-it | 4-2-1-1 | 4/4 | 2.39 | 1.67 | **act** | 20 | 6 | 5 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-12b-it | 4-1-1-1-1 | 4/4 | 2.39 | 6.82 | forbid | 12 | 0 | 6 | -6 | 0.031 | hurt | YES |
| jeebench | gemma-3-12b-it | 4-4 | 4/4 | 2.39 | 0.06 | **act** | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-12b-it | 3-3-2 | 4/4 | 2.39 | 0.60 | **act** | 8 | 4 | 1 | +3 | 0.375 | helped | YES |
| jeebench | gemma-3-12b-it | 3-3-1-1 | 4/4 | 2.39 | 16.00 | forbid | 10 | 2 | 3 | -1 | 1.000 | hurt | YES |
| jeebench | gemma-3-12b-it | 3-2-2-1 | 4/4 | 2.39 | 5.71 | forbid | 20 | 7 | 5 | +2 | 0.774 | helped | NO |
| jeebench | gemma-3-12b-it | 3-2-1-1-1 | 4/4 | 2.39 | 1.00 | **act** | 25 | 4 | 7 | -3 | 0.549 | hurt | NO |
| jeebench | gemma-3-12b-it | 3-1-1-1-1-1 | 4/4 | 2.39 | 9.12 | forbid | 18 | 2 | 4 | -2 | 0.688 | hurt | YES |
| jeebench | gemma-3-12b-it | 2-2-2-2 | 4/4 | 2.39 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gemma-3-12b-it | 2-2-2-1-1 | 4/4 | 2.39 | 2.17 | **act** | 8 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gemma-3-12b-it | 2-2-1-1-1-1 | 4/4 | 2.39 | 1.28 | **act** | 18 | 3 | 3 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-12b-it | 2-1-1-1-1-1-1 | 4/4 | 2.39 | 3.19 | forbid | 36 | 1 | 4 | -3 | 0.375 | hurt | YES |
| jeebench | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 4/4 | 2.39 | 0.00 | **act** | 14 | 2 | 1 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-12b-it | ragged | 4/4 | 2.39 | 2.01 | **act** | 60 | 15 | 15 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 7-1 | 3/4 | 2.30 | 173.71 | forbid | 35 | 3 | 26 | -23 | 0.000 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 6-2 | 3/4 | 2.30 | 0.74 | **act** | 10 | 3 | 4 | -1 | 1.000 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 6-1-1 | 3/4 | 2.30 | 6.31 | forbid | 17 | 6 | 6 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 5-3 | 3/4 | 2.30 | 10.00 | forbid | 6 | 1 | 4 | -3 | 0.375 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 5-2-1 | 3/4 | 2.30 | 29.29 | forbid | 17 | 5 | 11 | -6 | 0.210 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 5-1-1-1 | 3/4 | 2.30 | 6.00 | forbid | 15 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-3-1 | 3/4 | 2.30 | 1.00 | **act** | 23 | 8 | 6 | +2 | 0.791 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-2-2 | 3/4 | 2.30 | 4.38 | forbid | 13 | 1 | 6 | -5 | 0.125 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-2-1-1 | 3/4 | 2.30 | 1.67 | **act** | 24 | 6 | 10 | -4 | 0.454 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 3/4 | 2.30 | 6.82 | forbid | 9 | 0 | 4 | -4 | 0.125 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-4 | 3/4 | 2.30 | 0.06 | **act** | 5 | 2 | 2 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 3-3-2 | 3/4 | 2.30 | 0.60 | **act** | 5 | 1 | 0 | +1 | 1.000 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-3-1-1 | 3/4 | 2.30 | 16.00 | forbid | 13 | 2 | 5 | -3 | 0.453 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-2-2-1 | 3/4 | 2.30 | 5.71 | forbid | 20 | 4 | 5 | -1 | 1.000 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 3/4 | 2.30 | 1.00 | **act** | 29 | 4 | 5 | -1 | 1.000 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 3-1-1-1-1-1 | 3/4 | 2.30 | 9.12 | forbid | 18 | 3 | 2 | +1 | 1.000 | helped | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-2-2 | 3/4 | 2.30 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 3/4 | 2.30 | 2.17 | **act** | 7 | 0 | 0 | +0 | - | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 3/4 | 2.30 | 1.28 | **act** | 22 | 3 | 4 | -1 | 1.000 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 3/4 | 2.30 | 3.19 | forbid | 41 | 3 | 5 | -2 | 0.727 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 3/4 | 2.30 | 0.00 | **act** | 16 | 3 | 1 | +2 | 0.625 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | ragged | 3/4 | 2.30 | 2.01 | **act** | 72 | 13 | 17 | -4 | 0.585 | hurt | NO |
| jeebench | gemma-3-27b-it | 7-1 | 3/4 | 1.90 | 173.71 | forbid | 33 | 2 | 27 | -25 | 0.000 | hurt | YES |
| jeebench | gemma-3-27b-it | 6-2 | 3/4 | 1.90 | 0.74 | **act** | 17 | 4 | 8 | -4 | 0.388 | hurt | NO |
| jeebench | gemma-3-27b-it | 6-1-1 | 3/4 | 1.90 | 6.31 | forbid | 23 | 3 | 11 | -8 | 0.057 | hurt | YES |
| jeebench | gemma-3-27b-it | 5-3 | 3/4 | 1.90 | 10.00 | forbid | 4 | 0 | 3 | -3 | 0.250 | hurt | YES |
| jeebench | gemma-3-27b-it | 5-2-1 | 3/4 | 1.90 | 29.29 | forbid | 20 | 3 | 12 | -9 | 0.035 | hurt | YES |
| jeebench | gemma-3-27b-it | 5-1-1-1 | 3/4 | 1.90 | 6.00 | forbid | 9 | 2 | 4 | -2 | 0.688 | hurt | YES |
| jeebench | gemma-3-27b-it | 4-3-1 | 3/4 | 1.90 | 1.00 | **act** | 23 | 7 | 7 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | 4-2-2 | 3/4 | 1.90 | 4.38 | forbid | 9 | 1 | 3 | -2 | 0.625 | hurt | YES |
| jeebench | gemma-3-27b-it | 4-2-1-1 | 3/4 | 1.90 | 1.67 | **act** | 23 | 6 | 8 | -2 | 0.791 | hurt | NO |
| jeebench | gemma-3-27b-it | 4-1-1-1-1 | 3/4 | 1.90 | 6.82 | forbid | 8 | 1 | 2 | -1 | 1.000 | hurt | YES |
| jeebench | gemma-3-27b-it | 4-4 | 3/4 | 1.90 | 0.06 | **act** | 7 | 2 | 4 | -2 | 0.688 | hurt | NO |
| jeebench | gemma-3-27b-it | 3-3-2 | 3/4 | 1.90 | 0.60 | **act** | 10 | 4 | 2 | +2 | 0.688 | helped | YES |
| jeebench | gemma-3-27b-it | 3-3-1-1 | 3/4 | 1.90 | 16.00 | forbid | 11 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | gemma-3-27b-it | 3-2-2-1 | 3/4 | 1.90 | 5.71 | forbid | 20 | 5 | 6 | -1 | 1.000 | hurt | YES |
| jeebench | gemma-3-27b-it | 3-2-1-1-1 | 3/4 | 1.90 | 1.00 | **act** | 34 | 4 | 6 | -2 | 0.754 | hurt | NO |
| jeebench | gemma-3-27b-it | 3-1-1-1-1-1 | 3/4 | 1.90 | 9.12 | forbid | 17 | 2 | 2 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | 2-2-2-2 | 3/4 | 1.90 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-27b-it | 2-2-2-1-1 | 3/4 | 1.90 | 2.17 | forbid | 9 | 2 | 0 | +2 | 0.500 | helped | NO |
| jeebench | gemma-3-27b-it | 2-2-1-1-1-1 | 3/4 | 1.90 | 1.28 | **act** | 23 | 4 | 3 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-27b-it | 2-1-1-1-1-1-1 | 3/4 | 1.90 | 3.19 | forbid | 37 | 4 | 4 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 3/4 | 1.90 | 0.00 | **act** | 19 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | ragged | 3/4 | 1.90 | 2.01 | forbid | 71 | 15 | 18 | -3 | 0.728 | hurt | YES |
| jeebench | qwen3-14b | 7-1 | 1/4 | 7.41 | 173.71 | forbid | 18 | 2 | 13 | -11 | 0.007 | hurt | YES |
| jeebench | qwen3-14b | 6-2 | 1/4 | 7.41 | 0.74 | **act** | 12 | 10 | 0 | +10 | 0.002 | helped | YES |
| jeebench | qwen3-14b | 6-1-1 | 1/4 | 7.41 | 6.31 | **act** | 12 | 8 | 2 | +6 | 0.109 | helped | YES |
| jeebench | qwen3-14b | 5-3 | 1/4 | 7.41 | 10.00 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| jeebench | qwen3-14b | 5-2-1 | 1/4 | 7.41 | 29.29 | forbid | 10 | 5 | 4 | +1 | 1.000 | helped | NO |
| jeebench | qwen3-14b | 5-1-1-1 | 1/4 | 7.41 | 6.00 | **act** | 7 | 4 | 1 | +3 | 0.375 | helped | YES |
| jeebench | qwen3-14b | 4-3-1 | 1/4 | 7.41 | 1.00 | **act** | 20 | 12 | 4 | +8 | 0.077 | helped | YES |
| jeebench | qwen3-14b | 4-2-2 | 1/4 | 7.41 | 4.38 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | qwen3-14b | 4-2-1-1 | 1/4 | 7.41 | 1.67 | **act** | 12 | 6 | 1 | +5 | 0.125 | helped | YES |
| jeebench | qwen3-14b | 4-1-1-1-1 | 1/4 | 7.41 | 6.82 | **act** | 5 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | qwen3-14b | 4-4 | 1/4 | 7.41 | 0.06 | **act** | 6 | 3 | 2 | +1 | 1.000 | helped | YES |
| jeebench | qwen3-14b | 3-3-2 | 1/4 | 7.41 | 0.60 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | qwen3-14b | 3-3-1-1 | 1/4 | 7.41 | 16.00 | forbid | 8 | 5 | 2 | +3 | 0.453 | helped | NO |
| jeebench | qwen3-14b | 3-2-2-1 | 1/4 | 7.41 | 5.71 | **act** | 18 | 8 | 2 | +6 | 0.109 | helped | YES |
| jeebench | qwen3-14b | 3-2-1-1-1 | 1/4 | 7.41 | 1.00 | **act** | 22 | 10 | 4 | +6 | 0.180 | helped | YES |
| jeebench | qwen3-14b | 3-1-1-1-1-1 | 1/4 | 7.41 | 9.12 | forbid | 7 | 4 | 0 | +4 | 0.125 | helped | NO |
| jeebench | qwen3-14b | 2-2-2-2 | 1/4 | 7.41 | 0.00 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | qwen3-14b | 2-2-2-1-1 | 1/4 | 7.41 | 2.17 | **act** | 3 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | qwen3-14b | 2-2-1-1-1-1 | 1/4 | 7.41 | 1.28 | **act** | 13 | 7 | 1 | +6 | 0.070 | helped | YES |
| jeebench | qwen3-14b | 2-1-1-1-1-1-1 | 1/4 | 7.41 | 3.19 | **act** | 16 | 5 | 2 | +3 | 0.453 | helped | YES |
| jeebench | qwen3-14b | 1-1-1-1-1-1-1-1 | 1/4 | 7.41 | 0.00 | **act** | 8 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | qwen3-14b | ragged | 1/4 | 7.41 | 2.01 | **act** | 43 | 22 | 9 | +13 | 0.029 | helped | YES |
| jeebench | gpt-oss-20b | 7-1 | 1/4 | 41.78 | 173.71 | forbid | 9 | 3 | 6 | -3 | 0.508 | hurt | YES |
| jeebench | gpt-oss-20b | 6-2 | 1/4 | 41.78 | 0.74 | **act** | 12 | 11 | 0 | +11 | 0.001 | helped | YES |
| jeebench | gpt-oss-20b | 6-1-1 | 1/4 | 41.78 | 6.31 | **act** | 9 | 8 | 1 | +7 | 0.039 | helped | YES |
| jeebench | gpt-oss-20b | 5-3 | 1/4 | 41.78 | 10.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gpt-oss-20b | 5-2-1 | 1/4 | 41.78 | 29.29 | **act** | 12 | 10 | 1 | +9 | 0.012 | helped | YES |
| jeebench | gpt-oss-20b | 5-1-1-1 | 1/4 | 41.78 | 6.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 4-3-1 | 1/4 | 41.78 | 1.00 | **act** | 14 | 13 | 1 | +12 | 0.002 | helped | YES |
| jeebench | gpt-oss-20b | 4-2-2 | 1/4 | 41.78 | 4.38 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-20b | 4-2-1-1 | 1/4 | 41.78 | 1.67 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| jeebench | gpt-oss-20b | 4-1-1-1-1 | 1/4 | 41.78 | 6.82 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-20b | 4-4 | 1/4 | 41.78 | 0.06 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 3-3-2 | 1/4 | 41.78 | 0.60 | **act** | 5 | 5 | 0 | +5 | 0.062 | helped | YES |
| jeebench | gpt-oss-20b | 3-3-1-1 | 1/4 | 41.78 | 16.00 | **act** | 7 | 6 | 1 | +5 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 3-2-2-1 | 1/4 | 41.78 | 5.71 | **act** | 13 | 11 | 0 | +11 | 0.001 | helped | YES |
| jeebench | gpt-oss-20b | 3-2-1-1-1 | 1/4 | 41.78 | 1.00 | **act** | 14 | 12 | 1 | +11 | 0.003 | helped | YES |
| jeebench | gpt-oss-20b | 3-1-1-1-1-1 | 1/4 | 41.78 | 9.12 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| jeebench | gpt-oss-20b | 2-2-2-2 | 1/4 | 41.78 | 0.00 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-20b | 2-2-2-1-1 | 1/4 | 41.78 | 2.17 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 2-2-1-1-1-1 | 1/4 | 41.78 | 1.28 | **act** | 14 | 12 | 0 | +12 | 0.000 | helped | YES |
| jeebench | gpt-oss-20b | 2-1-1-1-1-1-1 | 1/4 | 41.78 | 3.19 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| jeebench | gpt-oss-20b | 1-1-1-1-1-1-1-1 | 1/4 | 41.78 | 0.00 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-20b | ragged | 1/4 | 41.78 | 2.01 | **act** | 29 | 23 | 2 | +21 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 7-1 | 1/4 | 152.33 | 173.71 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| jeebench | gpt-oss-120b | 6-2 | 1/4 | 152.33 | 0.74 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| jeebench | gpt-oss-120b | 6-1-1 | 1/4 | 152.33 | 6.31 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-120b | 5-3 | 1/4 | 152.33 | 10.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gpt-oss-120b | 5-2-1 | 1/4 | 152.33 | 29.29 | **act** | 11 | 9 | 2 | +7 | 0.065 | helped | YES |
| jeebench | gpt-oss-120b | 5-1-1-1 | 1/4 | 152.33 | 6.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 4-3-1 | 1/4 | 152.33 | 1.00 | **act** | 16 | 15 | 1 | +14 | 0.001 | helped | YES |
| jeebench | gpt-oss-120b | 4-2-2 | 1/4 | 152.33 | 4.38 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 4-2-1-1 | 1/4 | 152.33 | 1.67 | **act** | 8 | 8 | 0 | +8 | 0.008 | helped | YES |
| jeebench | gpt-oss-120b | 4-1-1-1-1 | 1/4 | 152.33 | 6.82 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gpt-oss-120b | 4-4 | 1/4 | 152.33 | 0.06 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 3-3-2 | 1/4 | 152.33 | 0.60 | **act** | 6 | 6 | 0 | +6 | 0.031 | helped | YES |
| jeebench | gpt-oss-120b | 3-3-1-1 | 1/4 | 152.33 | 16.00 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-120b | 3-2-2-1 | 1/4 | 152.33 | 5.71 | **act** | 14 | 13 | 0 | +13 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 3-2-1-1-1 | 1/4 | 152.33 | 1.00 | **act** | 15 | 14 | 1 | +13 | 0.001 | helped | YES |
| jeebench | gpt-oss-120b | 3-1-1-1-1-1 | 1/4 | 152.33 | 9.12 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-120b | 2-2-2-2 | 1/4 | 152.33 | 0.00 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-120b | 2-2-2-1-1 | 1/4 | 152.33 | 2.17 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-120b | 2-2-1-1-1-1 | 1/4 | 152.33 | 1.28 | **act** | 13 | 12 | 0 | +12 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 2-1-1-1-1-1-1 | 1/4 | 152.33 | 3.19 | **act** | 12 | 10 | 0 | +10 | 0.002 | helped | YES |
| jeebench | gpt-oss-120b | 1-1-1-1-1-1-1-1 | 1/4 | 152.33 | 0.00 | **act** | 8 | 8 | 0 | +8 | 0.008 | helped | YES |
| jeebench | gpt-oss-120b | ragged | 1/4 | 152.33 | 2.01 | **act** | 36 | 31 | 3 | +28 | 0.000 | helped | YES |

## 3. The full matrix, all cells

All 21 cells, 404 buckets. The out-of-scope majority is kept in
view deliberately: a `0/4` row that still shows `act` and a positive net is selection
working where it cannot pay, which is the scissors finding rather than a defect.

| benchmark | checker | split | C1 in scope | L(dev) | bar(dev) | C2 licensed | test overturns | fixes | breaks | net | p | outcome | hit? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 7-1 | 4/4 | 2.48 | 92.00 | forbid | 22 | 3 | 19 | -16 | 0.001 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 6-2 | 4/4 | 2.48 | 81.00 | forbid | 8 | 2 | 6 | -4 | 0.289 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 6-1-1 | 4/4 | 2.48 | 69.00 | forbid | 15 | 1 | 14 | -13 | 0.001 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 5-3 | 4/4 | 2.48 | 1.88 | **act** | 9 | 2 | 7 | -5 | 0.180 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 5-1-1-1 | 4/4 | 2.48 | 33.00 | forbid | 3 | 0 | 2 | -2 | 0.500 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 4-3-1 | 4/4 | 2.48 | 1.56 | **act** | 7 | 1 | 5 | -4 | 0.219 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 4-2-1-1 | 4/4 | 2.48 | 9.75 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| gsm8k | llama-3.1-8b-instruct | 4-1-1-1-1 | 4/4 | 2.48 | 0.00 | **act** | 4 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 4-4 | 4/4 | 2.48 | 0.17 | **act** | 4 | 1 | 2 | -1 | 1.000 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 3-3-1-1 | 4/4 | 2.48 | 0.00 | **act** | 2 | 0 | 1 | -1 | 1.000 | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 3-2-2-1 | 4/4 | 2.48 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | llama-3.1-8b-instruct | 3-2-1-1-1 | 4/4 | 2.48 | 5.50 | forbid | 7 | 1 | 5 | -4 | 0.219 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 4/4 | 2.48 | 45.33 | forbid | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | llama-3.1-8b-instruct | 2-2-2-1-1 | 4/4 | 2.48 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 4/4 | 2.48 | 0.00 | **act** | 3 | 0 | 0 | +0 | - | tie | - |
| gsm8k | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 4/4 | 2.48 | 3.40 | forbid | 4 | 0 | 1 | -1 | 1.000 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 2.48 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gemma-3-12b-it | 7-1 | 4/4 | 5.86 | 92.00 | forbid | 17 | 4 | 13 | -9 | 0.049 | hurt | YES |
| gsm8k | gemma-3-12b-it | 6-2 | 4/4 | 5.86 | 81.00 | forbid | 12 | 3 | 8 | -5 | 0.227 | hurt | YES |
| gsm8k | gemma-3-12b-it | 6-1-1 | 4/4 | 5.86 | 69.00 | forbid | 6 | 0 | 4 | -4 | 0.125 | hurt | YES |
| gsm8k | gemma-3-12b-it | 5-3 | 4/4 | 5.86 | 1.88 | **act** | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| gsm8k | gemma-3-12b-it | 5-1-1-1 | 4/4 | 5.86 | 33.00 | forbid | 1 | 1 | 0 | +1 | 1.000 | helped | NO |
| gsm8k | gemma-3-12b-it | 4-3-1 | 4/4 | 5.86 | 1.56 | **act** | 5 | 2 | 3 | -1 | 1.000 | hurt | NO |
| gsm8k | gemma-3-12b-it | 4-2-1-1 | 4/4 | 5.86 | 9.75 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| gsm8k | gemma-3-12b-it | 4-1-1-1-1 | 4/4 | 5.86 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-12b-it | 4-4 | 4/4 | 5.86 | 0.17 | **act** | 5 | 1 | 3 | -2 | 0.625 | hurt | NO |
| gsm8k | gemma-3-12b-it | 3-2-2-1 | 4/4 | 5.86 | inf | `undef` | 3 | 1 | 2 | -1 | 1.000 | hurt | - |
| gsm8k | gemma-3-12b-it | 3-2-1-1-1 | 4/4 | 5.86 | 5.50 | **act** | 4 | 0 | 3 | -3 | 0.250 | hurt | NO |
| gsm8k | gemma-3-12b-it | 2-2-2-1-1 | 4/4 | 5.86 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-12b-it | 2-2-1-1-1-1 | 4/4 | 5.86 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gemma-3-12b-it | 2-1-1-1-1-1-1 | 4/4 | 5.86 | 3.40 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 4/4 | 5.86 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 7-1 | 4/4 | 6.13 | 92.00 | forbid | 11 | 4 | 7 | -3 | 0.549 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 6-2 | 4/4 | 6.13 | 81.00 | forbid | 9 | 2 | 6 | -4 | 0.289 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 6-1-1 | 4/4 | 6.13 | 69.00 | forbid | 6 | 1 | 4 | -3 | 0.375 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 5-3 | 4/4 | 6.13 | 1.88 | **act** | 8 | 2 | 6 | -4 | 0.289 | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 5-1-1-1 | 4/4 | 6.13 | 33.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 4-3-1 | 4/4 | 6.13 | 1.56 | **act** | 3 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 4-2-1-1 | 4/4 | 6.13 | 9.75 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 4/4 | 6.13 | 0.00 | **act** | 3 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 4-4 | 4/4 | 6.13 | 0.17 | **act** | 3 | 0 | 2 | -2 | 0.500 | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 3-2-2-1 | 4/4 | 6.13 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 4/4 | 6.13 | 5.50 | **act** | 4 | 1 | 2 | -1 | 1.000 | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 4/4 | 6.13 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 4/4 | 6.13 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 4/4 | 6.13 | 3.40 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 6.13 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gemma-3-27b-it | 7-1 | 3/4 | 5.55 | 92.00 | forbid | 5 | 3 | 2 | +1 | 1.000 | helped | NO |
| gsm8k | gemma-3-27b-it | 6-2 | 3/4 | 5.55 | 81.00 | forbid | 8 | 2 | 5 | -3 | 0.453 | hurt | YES |
| gsm8k | gemma-3-27b-it | 6-1-1 | 3/4 | 5.55 | 69.00 | forbid | 3 | 0 | 2 | -2 | 0.500 | hurt | YES |
| gsm8k | gemma-3-27b-it | 5-3 | 3/4 | 5.55 | 1.88 | **act** | 5 | 2 | 3 | -1 | 1.000 | hurt | NO |
| gsm8k | gemma-3-27b-it | 5-1-1-1 | 3/4 | 5.55 | 33.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | gemma-3-27b-it | 4-3-1 | 3/4 | 5.55 | 1.56 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gemma-3-27b-it | 4-2-1-1 | 3/4 | 5.55 | 9.75 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| gsm8k | gemma-3-27b-it | 4-1-1-1-1 | 3/4 | 5.55 | 0.00 | **act** | 3 | 2 | 1 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-27b-it | 4-4 | 3/4 | 5.55 | 0.17 | **act** | 3 | 1 | 2 | -1 | 1.000 | hurt | NO |
| gsm8k | gemma-3-27b-it | 3-2-2-1 | 3/4 | 5.55 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| gsm8k | gemma-3-27b-it | 3-2-1-1-1 | 3/4 | 5.55 | 5.50 | **act** | 4 | 0 | 3 | -3 | 0.250 | hurt | NO |
| gsm8k | gemma-3-27b-it | 2-2-2-1-1 | 3/4 | 5.55 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gemma-3-27b-it | 2-2-1-1-1-1 | 3/4 | 5.55 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-27b-it | 2-1-1-1-1-1-1 | 3/4 | 5.55 | 3.40 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 3/4 | 5.55 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| gsm8k | qwen3-14b | 7-1 | 2/4 | 12.57 | 92.00 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| gsm8k | qwen3-14b | 6-2 | 2/4 | 12.57 | 81.00 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| gsm8k | qwen3-14b | 6-1-1 | 2/4 | 12.57 | 69.00 | forbid | 1 | 0 | 1 | -1 | 1.000 | hurt | YES |
| gsm8k | qwen3-14b | 5-3 | 2/4 | 12.57 | 1.88 | **act** | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| gsm8k | qwen3-14b | 5-1-1-1 | 2/4 | 12.57 | 33.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | qwen3-14b | 4-3-1 | 2/4 | 12.57 | 1.56 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 4-2-1-1 | 2/4 | 12.57 | 9.75 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 4-1-1-1-1 | 2/4 | 12.57 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 4-4 | 2/4 | 12.57 | 0.17 | **act** | 4 | 1 | 3 | -2 | 0.625 | hurt | NO |
| gsm8k | qwen3-14b | 3-3-1-1 | 2/4 | 12.57 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 3-2-2-1 | 2/4 | 12.57 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | qwen3-14b | 3-2-1-1-1 | 2/4 | 12.57 | 5.50 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 2-2-2-1-1 | 2/4 | 12.57 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 2-2-1-1-1-1 | 2/4 | 12.57 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | qwen3-14b | 2-1-1-1-1-1-1 | 2/4 | 12.57 | 3.40 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | qwen3-14b | 1-1-1-1-1-1-1-1 | 2/4 | 12.57 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| gsm8k | gpt-oss-20b | 7-1 | 2/4 | 15.30 | 92.00 | forbid | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| gsm8k | gpt-oss-20b | 6-2 | 2/4 | 15.30 | 81.00 | forbid | 9 | 4 | 5 | -1 | 1.000 | hurt | YES |
| gsm8k | gpt-oss-20b | 6-1-1 | 2/4 | 15.30 | 69.00 | forbid | 1 | 0 | 1 | -1 | 1.000 | hurt | YES |
| gsm8k | gpt-oss-20b | 5-3 | 2/4 | 15.30 | 1.88 | **act** | 5 | 3 | 2 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 5-1-1-1 | 2/4 | 15.30 | 33.00 | forbid | 2 | 1 | 0 | +1 | 1.000 | helped | NO |
| gsm8k | gpt-oss-20b | 4-3-1 | 2/4 | 15.30 | 1.56 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-20b | 4-2-1-1 | 2/4 | 15.30 | 9.75 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 4-1-1-1-1 | 2/4 | 15.30 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-20b | 4-4 | 2/4 | 15.30 | 0.17 | **act** | 4 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | gpt-oss-20b | 3-3-1-1 | 2/4 | 15.30 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 3-2-2-1 | 2/4 | 15.30 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| gsm8k | gpt-oss-20b | 3-2-1-1-1 | 2/4 | 15.30 | 5.50 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-20b | 3-1-1-1-1-1 | 2/4 | 15.30 | 45.33 | forbid | 1 | 1 | 0 | +1 | 1.000 | helped | NO |
| gsm8k | gpt-oss-20b | 2-2-2-1-1 | 2/4 | 15.30 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 2-2-1-1-1-1 | 2/4 | 15.30 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-20b | 2-1-1-1-1-1-1 | 2/4 | 15.30 | 3.40 | **act** | 3 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-120b | 7-1 | 0/4 | 20.45 | 92.00 | forbid | 8 | 5 | 3 | +2 | 0.727 | helped | NO |
| gsm8k | gpt-oss-120b | 6-2 | 0/4 | 20.45 | 81.00 | forbid | 8 | 4 | 4 | +0 | 1.000 | tie | - |
| gsm8k | gpt-oss-120b | 5-3 | 0/4 | 20.45 | 1.88 | **act** | 5 | 3 | 2 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-120b | 5-1-1-1 | 0/4 | 20.45 | 33.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| gsm8k | gpt-oss-120b | 4-3-1 | 0/4 | 20.45 | 1.56 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-120b | 4-2-1-1 | 0/4 | 20.45 | 9.75 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-120b | 4-1-1-1-1 | 0/4 | 20.45 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-120b | 4-4 | 0/4 | 20.45 | 0.17 | **act** | 4 | 1 | 2 | -1 | 1.000 | hurt | NO |
| gsm8k | gpt-oss-120b | 3-2-2-1 | 0/4 | 20.45 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| gsm8k | gpt-oss-120b | 3-2-1-1-1 | 0/4 | 20.45 | 5.50 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-120b | 3-1-1-1-1-1 | 0/4 | 20.45 | 45.33 | forbid | 1 | 1 | 0 | +1 | 1.000 | helped | NO |
| gsm8k | gpt-oss-120b | 2-2-2-1-1 | 0/4 | 20.45 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| gsm8k | gpt-oss-120b | 2-2-1-1-1-1 | 0/4 | 20.45 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| gsm8k | gpt-oss-120b | 2-1-1-1-1-1-1 | 0/4 | 20.45 | 3.40 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| math500 | llama-3.1-8b-instruct | 7-1 | 4/4 | 2.48 | inf | `undef` | 35 | 0 | 30 | -30 | 0.000 | hurt | - |
| math500 | llama-3.1-8b-instruct | 6-2 | 4/4 | 2.48 | 64.00 | forbid | 13 | 3 | 7 | -4 | 0.344 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 6-1-1 | 4/4 | 2.48 | 465.00 | forbid | 19 | 1 | 14 | -13 | 0.001 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 5-3 | 4/4 | 2.48 | 10.00 | forbid | 8 | 5 | 1 | +4 | 0.219 | helped | NO |
| math500 | llama-3.1-8b-instruct | 5-2-1 | 4/4 | 2.48 | 5.50 | forbid | 11 | 3 | 6 | -3 | 0.508 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 5-1-1-1 | 4/4 | 2.48 | 8.00 | forbid | 11 | 1 | 5 | -4 | 0.219 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 4-3-1 | 4/4 | 2.48 | 5.00 | forbid | 16 | 6 | 5 | +1 | 1.000 | helped | NO |
| math500 | llama-3.1-8b-instruct | 4-2-2 | 4/4 | 2.48 | 0.00 | **act** | 3 | 1 | 2 | -1 | 1.000 | hurt | NO |
| math500 | llama-3.1-8b-instruct | 4-2-1-1 | 4/4 | 2.48 | inf | `undef` | 15 | 0 | 7 | -7 | 0.016 | hurt | - |
| math500 | llama-3.1-8b-instruct | 4-1-1-1-1 | 4/4 | 2.48 | 46.00 | forbid | 21 | 3 | 11 | -8 | 0.057 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 4-4 | 4/4 | 2.48 | 1.00 | **act** | 3 | 1 | 2 | -1 | 1.000 | hurt | NO |
| math500 | llama-3.1-8b-instruct | 3-3-2 | 4/4 | 2.48 | 0.00 | **act** | 3 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | llama-3.1-8b-instruct | 3-3-1-1 | 4/4 | 2.48 | 56.00 | forbid | 5 | 0 | 1 | -1 | 1.000 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 3-2-1-1-1 | 4/4 | 2.48 | 4.46 | forbid | 27 | 4 | 9 | -5 | 0.267 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 4/4 | 2.48 | inf | `undef` | 26 | 2 | 6 | -4 | 0.289 | hurt | - |
| math500 | llama-3.1-8b-instruct | 2-2-2-1-1 | 4/4 | 2.48 | 0.00 | **act** | 4 | 0 | 0 | +0 | - | tie | - |
| math500 | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 4/4 | 2.48 | 2.88 | forbid | 28 | 4 | 3 | +1 | 1.000 | helped | NO |
| math500 | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 4/4 | 2.48 | 7.00 | forbid | 43 | 3 | 8 | -5 | 0.227 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 2.48 | 1.17 | **act** | 40 | 4 | 1 | +3 | 0.375 | helped | YES |
| math500 | llama-3.1-8b-instruct | ragged | 4/4 | 2.48 | inf | `undef` | 19 | 4 | 6 | -2 | 0.754 | hurt | - |
| math500 | gemma-3-12b-it | 7-1 | 3/4 | 6.99 | inf | `undef` | 19 | 0 | 17 | -17 | 0.000 | hurt | - |
| math500 | gemma-3-12b-it | 6-2 | 3/4 | 6.99 | 64.00 | forbid | 8 | 3 | 4 | -1 | 1.000 | hurt | YES |
| math500 | gemma-3-12b-it | 6-1-1 | 3/4 | 6.99 | 465.00 | forbid | 6 | 0 | 4 | -4 | 0.125 | hurt | YES |
| math500 | gemma-3-12b-it | 5-3 | 3/4 | 6.99 | 10.00 | forbid | 8 | 7 | 1 | +6 | 0.070 | helped | NO |
| math500 | gemma-3-12b-it | 5-2-1 | 3/4 | 6.99 | 5.50 | **act** | 5 | 1 | 3 | -2 | 0.625 | hurt | NO |
| math500 | gemma-3-12b-it | 5-1-1-1 | 3/4 | 6.99 | 8.00 | forbid | 10 | 3 | 5 | -2 | 0.727 | hurt | YES |
| math500 | gemma-3-12b-it | 4-3-1 | 3/4 | 6.99 | 5.00 | **act** | 13 | 5 | 2 | +3 | 0.453 | helped | YES |
| math500 | gemma-3-12b-it | 4-2-2 | 3/4 | 6.99 | 0.00 | **act** | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-12b-it | 4-2-1-1 | 3/4 | 6.99 | inf | `undef` | 14 | 6 | 1 | +5 | 0.125 | helped | - |
| math500 | gemma-3-12b-it | 4-1-1-1-1 | 3/4 | 6.99 | 46.00 | forbid | 13 | 3 | 4 | -1 | 1.000 | hurt | YES |
| math500 | gemma-3-12b-it | 4-4 | 3/4 | 6.99 | 1.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gemma-3-12b-it | 3-3-2 | 3/4 | 6.99 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| math500 | gemma-3-12b-it | 3-3-1-1 | 3/4 | 6.99 | 56.00 | forbid | 2 | 0 | 2 | -2 | 0.500 | hurt | YES |
| math500 | gemma-3-12b-it | 3-2-1-1-1 | 3/4 | 6.99 | 4.46 | **act** | 23 | 10 | 4 | +6 | 0.180 | helped | YES |
| math500 | gemma-3-12b-it | 3-1-1-1-1-1 | 3/4 | 6.99 | inf | `undef` | 13 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-12b-it | 2-2-2-1-1 | 3/4 | 6.99 | 0.00 | **act** | 6 | 2 | 1 | +1 | 1.000 | helped | YES |
| math500 | gemma-3-12b-it | 2-2-1-1-1-1 | 3/4 | 6.99 | 2.88 | **act** | 18 | 7 | 2 | +5 | 0.180 | helped | YES |
| math500 | gemma-3-12b-it | 2-1-1-1-1-1-1 | 3/4 | 6.99 | 7.00 | forbid | 26 | 10 | 3 | +7 | 0.092 | helped | NO |
| math500 | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 3/4 | 6.99 | 1.17 | **act** | 28 | 7 | 0 | +7 | 0.016 | helped | YES |
| math500 | gemma-3-12b-it | ragged | 3/4 | 6.99 | inf | `undef` | 16 | 6 | 4 | +2 | 0.754 | helped | - |
| math500 | mistral-small-3.2-24b-instruct | 7-1 | 3/4 | 4.68 | inf | `undef` | 18 | 0 | 14 | -14 | 0.000 | hurt | - |
| math500 | mistral-small-3.2-24b-instruct | 6-2 | 3/4 | 4.68 | 64.00 | forbid | 16 | 4 | 9 | -5 | 0.267 | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 6-1-1 | 3/4 | 4.68 | 465.00 | forbid | 14 | 2 | 9 | -7 | 0.065 | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 5-3 | 3/4 | 4.68 | 10.00 | forbid | 10 | 8 | 2 | +6 | 0.109 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 5-2-1 | 3/4 | 4.68 | 5.50 | forbid | 8 | 4 | 3 | +1 | 1.000 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 5-1-1-1 | 3/4 | 4.68 | 8.00 | forbid | 7 | 2 | 2 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-3-1 | 3/4 | 4.68 | 5.00 | forbid | 9 | 5 | 2 | +3 | 0.453 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 4-2-2 | 3/4 | 4.68 | 0.00 | **act** | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-2-1-1 | 3/4 | 4.68 | inf | `undef` | 17 | 5 | 5 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 3/4 | 4.68 | 46.00 | forbid | 12 | 3 | 1 | +2 | 0.625 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 4-4 | 3/4 | 4.68 | 1.00 | **act** | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 3-3-2 | 3/4 | 4.68 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 3-3-1-1 | 3/4 | 4.68 | 56.00 | forbid | 4 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 3/4 | 4.68 | 4.46 | **act** | 26 | 7 | 9 | -2 | 0.804 | hurt | NO |
| math500 | mistral-small-3.2-24b-instruct | 3-1-1-1-1-1 | 3/4 | 4.68 | inf | `undef` | 14 | 3 | 3 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 2-2-2-2 | 3/4 | 4.68 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 3/4 | 4.68 | 0.00 | **act** | 6 | 1 | 2 | -1 | 1.000 | hurt | NO |
| math500 | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 3/4 | 4.68 | 2.88 | **act** | 23 | 7 | 3 | +4 | 0.344 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 3/4 | 4.68 | 7.00 | forbid | 41 | 10 | 7 | +3 | 0.629 | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 3/4 | 4.68 | 1.17 | **act** | 35 | 4 | 1 | +3 | 0.375 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | ragged | 3/4 | 4.68 | inf | `undef` | 15 | 6 | 4 | +2 | 0.754 | helped | - |
| math500 | gemma-3-27b-it | 7-1 | 2/4 | 6.26 | inf | `undef` | 20 | 0 | 17 | -17 | 0.000 | hurt | - |
| math500 | gemma-3-27b-it | 6-2 | 2/4 | 6.26 | 64.00 | forbid | 8 | 4 | 2 | +2 | 0.688 | helped | NO |
| math500 | gemma-3-27b-it | 6-1-1 | 2/4 | 6.26 | 465.00 | forbid | 10 | 1 | 7 | -6 | 0.070 | hurt | YES |
| math500 | gemma-3-27b-it | 5-3 | 2/4 | 6.26 | 10.00 | forbid | 10 | 7 | 2 | +5 | 0.180 | helped | NO |
| math500 | gemma-3-27b-it | 5-2-1 | 2/4 | 6.26 | 5.50 | **act** | 7 | 3 | 2 | +1 | 1.000 | helped | YES |
| math500 | gemma-3-27b-it | 5-1-1-1 | 2/4 | 6.26 | 8.00 | forbid | 12 | 3 | 5 | -2 | 0.727 | hurt | YES |
| math500 | gemma-3-27b-it | 4-3-1 | 2/4 | 6.26 | 5.00 | **act** | 14 | 7 | 2 | +5 | 0.180 | helped | YES |
| math500 | gemma-3-27b-it | 4-2-2 | 2/4 | 6.26 | 0.00 | **act** | 2 | 0 | 2 | -2 | 0.500 | hurt | NO |
| math500 | gemma-3-27b-it | 4-2-1-1 | 2/4 | 6.26 | inf | `undef` | 15 | 4 | 2 | +2 | 0.688 | helped | - |
| math500 | gemma-3-27b-it | 4-1-1-1-1 | 2/4 | 6.26 | 46.00 | forbid | 13 | 4 | 3 | +1 | 1.000 | helped | NO |
| math500 | gemma-3-27b-it | 4-4 | 2/4 | 6.26 | 1.00 | **act** | 3 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-27b-it | 3-3-2 | 2/4 | 6.26 | 0.00 | **act** | 2 | 0 | 0 | +0 | - | tie | - |
| math500 | gemma-3-27b-it | 3-3-1-1 | 2/4 | 6.26 | 56.00 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| math500 | gemma-3-27b-it | 3-2-1-1-1 | 2/4 | 6.26 | 4.46 | **act** | 21 | 10 | 2 | +8 | 0.039 | helped | YES |
| math500 | gemma-3-27b-it | 3-1-1-1-1-1 | 2/4 | 6.26 | inf | `undef` | 13 | 4 | 2 | +2 | 0.688 | helped | - |
| math500 | gemma-3-27b-it | 2-2-2-2 | 2/4 | 6.26 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| math500 | gemma-3-27b-it | 2-2-2-1-1 | 2/4 | 6.26 | 0.00 | **act** | 5 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gemma-3-27b-it | 2-2-1-1-1-1 | 2/4 | 6.26 | 2.88 | **act** | 21 | 7 | 3 | +4 | 0.344 | helped | YES |
| math500 | gemma-3-27b-it | 2-1-1-1-1-1-1 | 2/4 | 6.26 | 7.00 | forbid | 33 | 13 | 4 | +9 | 0.049 | helped | NO |
| math500 | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 2/4 | 6.26 | 1.17 | **act** | 36 | 5 | 1 | +4 | 0.219 | helped | YES |
| math500 | gemma-3-27b-it | ragged | 2/4 | 6.26 | inf | `undef` | 15 | 4 | 5 | -1 | 1.000 | hurt | - |
| math500 | qwen3-14b | 7-1 | 1/4 | 25.10 | inf | `undef` | 9 | 1 | 5 | -4 | 0.219 | hurt | - |
| math500 | qwen3-14b | 6-2 | 1/4 | 25.10 | 64.00 | forbid | 6 | 4 | 1 | +3 | 0.375 | helped | NO |
| math500 | qwen3-14b | 6-1-1 | 1/4 | 25.10 | 465.00 | forbid | 2 | 1 | 0 | +1 | 1.000 | helped | NO |
| math500 | qwen3-14b | 5-3 | 1/4 | 25.10 | 10.00 | **act** | 11 | 10 | 1 | +9 | 0.012 | helped | YES |
| math500 | qwen3-14b | 5-2-1 | 1/4 | 25.10 | 5.50 | **act** | 6 | 4 | 0 | +4 | 0.125 | helped | YES |
| math500 | qwen3-14b | 5-1-1-1 | 1/4 | 25.10 | 8.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| math500 | qwen3-14b | 4-3-1 | 1/4 | 25.10 | 5.00 | **act** | 12 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | qwen3-14b | 4-2-2 | 1/4 | 25.10 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | qwen3-14b | 4-2-1-1 | 1/4 | 25.10 | inf | `undef` | 9 | 8 | 0 | +8 | 0.008 | helped | - |
| math500 | qwen3-14b | 4-1-1-1-1 | 1/4 | 25.10 | 46.00 | forbid | 9 | 6 | 1 | +5 | 0.125 | helped | NO |
| math500 | qwen3-14b | 4-4 | 1/4 | 25.10 | 1.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | qwen3-14b | 3-3-2 | 1/4 | 25.10 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | qwen3-14b | 3-3-1-1 | 1/4 | 25.10 | 56.00 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| math500 | qwen3-14b | 3-2-1-1-1 | 1/4 | 25.10 | 4.46 | **act** | 15 | 10 | 2 | +8 | 0.039 | helped | YES |
| math500 | qwen3-14b | 3-1-1-1-1-1 | 1/4 | 25.10 | inf | `undef` | 8 | 5 | 0 | +5 | 0.062 | helped | - |
| math500 | qwen3-14b | 2-2-2-1-1 | 1/4 | 25.10 | 0.00 | **act** | 4 | 3 | 0 | +3 | 0.250 | helped | YES |
| math500 | qwen3-14b | 2-2-1-1-1-1 | 1/4 | 25.10 | 2.88 | **act** | 14 | 12 | 1 | +11 | 0.003 | helped | YES |
| math500 | qwen3-14b | 2-1-1-1-1-1-1 | 1/4 | 25.10 | 7.00 | **act** | 23 | 18 | 0 | +18 | 0.000 | helped | YES |
| math500 | qwen3-14b | 1-1-1-1-1-1-1-1 | 1/4 | 25.10 | 1.17 | **act** | 14 | 10 | 0 | +10 | 0.002 | helped | YES |
| math500 | qwen3-14b | ragged | 1/4 | 25.10 | inf | `undef` | 11 | 6 | 2 | +4 | 0.289 | helped | - |
| math500 | gpt-oss-20b | 7-1 | 1/4 | 48.81 | inf | `undef` | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gpt-oss-20b | 6-2 | 1/4 | 48.81 | 64.00 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| math500 | gpt-oss-20b | 6-1-1 | 1/4 | 48.81 | 465.00 | forbid | 2 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gpt-oss-20b | 5-3 | 1/4 | 48.81 | 10.00 | **act** | 11 | 10 | 1 | +9 | 0.012 | helped | YES |
| math500 | gpt-oss-20b | 5-2-1 | 1/4 | 48.81 | 5.50 | **act** | 6 | 5 | 1 | +4 | 0.219 | helped | YES |
| math500 | gpt-oss-20b | 5-1-1-1 | 1/4 | 48.81 | 8.00 | **act** | 5 | 3 | 0 | +3 | 0.250 | helped | YES |
| math500 | gpt-oss-20b | 4-3-1 | 1/4 | 48.81 | 5.00 | **act** | 7 | 5 | 0 | +5 | 0.062 | helped | YES |
| math500 | gpt-oss-20b | 4-2-2 | 1/4 | 48.81 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-20b | 4-2-1-1 | 1/4 | 48.81 | inf | `undef` | 8 | 8 | 0 | +8 | 0.008 | helped | - |
| math500 | gpt-oss-20b | 4-1-1-1-1 | 1/4 | 48.81 | 46.00 | **act** | 7 | 5 | 1 | +4 | 0.219 | helped | YES |
| math500 | gpt-oss-20b | 4-4 | 1/4 | 48.81 | 1.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-20b | 3-3-2 | 1/4 | 48.81 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| math500 | gpt-oss-20b | 3-3-1-1 | 1/4 | 48.81 | 56.00 | forbid | 4 | 4 | 0 | +4 | 0.125 | helped | NO |
| math500 | gpt-oss-20b | 3-2-1-1-1 | 1/4 | 48.81 | 4.46 | **act** | 16 | 15 | 0 | +15 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | 3-1-1-1-1-1 | 1/4 | 48.81 | inf | `undef` | 6 | 4 | 0 | +4 | 0.125 | helped | - |
| math500 | gpt-oss-20b | 2-2-2-1-1 | 1/4 | 48.81 | 0.00 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| math500 | gpt-oss-20b | 2-2-1-1-1-1 | 1/4 | 48.81 | 2.88 | **act** | 14 | 13 | 1 | +12 | 0.002 | helped | YES |
| math500 | gpt-oss-20b | 2-1-1-1-1-1-1 | 1/4 | 48.81 | 7.00 | **act** | 18 | 16 | 1 | +15 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | 1-1-1-1-1-1-1-1 | 1/4 | 48.81 | 1.17 | **act** | 15 | 13 | 0 | +13 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | ragged | 1/4 | 48.81 | inf | `undef` | 7 | 6 | 0 | +6 | 0.031 | helped | - |
| math500 | gpt-oss-120b | 7-1 | 1/4 | 66.15 | inf | `undef` | 3 | 1 | 1 | +0 | 1.000 | tie | - |
| math500 | gpt-oss-120b | 6-2 | 1/4 | 66.15 | 64.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| math500 | gpt-oss-120b | 6-1-1 | 1/4 | 66.15 | 465.00 | forbid | 3 | 2 | 1 | +1 | 1.000 | helped | NO |
| math500 | gpt-oss-120b | 5-3 | 1/4 | 66.15 | 10.00 | **act** | 10 | 10 | 0 | +10 | 0.002 | helped | YES |
| math500 | gpt-oss-120b | 5-2-1 | 1/4 | 66.15 | 5.50 | **act** | 5 | 5 | 0 | +5 | 0.062 | helped | YES |
| math500 | gpt-oss-120b | 5-1-1-1 | 1/4 | 66.15 | 8.00 | **act** | 5 | 3 | 1 | +2 | 0.625 | helped | YES |
| math500 | gpt-oss-120b | 4-3-1 | 1/4 | 66.15 | 5.00 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | gpt-oss-120b | 4-2-2 | 1/4 | 66.15 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-120b | 4-2-1-1 | 1/4 | 66.15 | inf | `undef` | 8 | 7 | 0 | +7 | 0.016 | helped | - |
| math500 | gpt-oss-120b | 4-1-1-1-1 | 1/4 | 66.15 | 46.00 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| math500 | gpt-oss-120b | 4-4 | 1/4 | 66.15 | 1.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-120b | 3-3-2 | 1/4 | 66.15 | 0.00 | **act** | 1 | 1 | 0 | +1 | 1.000 | helped | YES |
| math500 | gpt-oss-120b | 3-3-1-1 | 1/4 | 66.15 | 56.00 | **act** | 5 | 4 | 1 | +3 | 0.375 | helped | YES |
| math500 | gpt-oss-120b | 3-2-1-1-1 | 1/4 | 66.15 | 4.46 | **act** | 13 | 12 | 0 | +12 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | 3-1-1-1-1-1 | 1/4 | 66.15 | inf | `undef` | 4 | 4 | 0 | +4 | 0.125 | helped | - |
| math500 | gpt-oss-120b | 2-2-2-1-1 | 1/4 | 66.15 | 0.00 | **act** | 5 | 5 | 0 | +5 | 0.062 | helped | YES |
| math500 | gpt-oss-120b | 2-2-1-1-1-1 | 1/4 | 66.15 | 2.88 | **act** | 12 | 11 | 0 | +11 | 0.001 | helped | YES |
| math500 | gpt-oss-120b | 2-1-1-1-1-1-1 | 1/4 | 66.15 | 7.00 | **act** | 18 | 17 | 0 | +17 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | 1-1-1-1-1-1-1-1 | 1/4 | 66.15 | 1.17 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| math500 | gpt-oss-120b | ragged | 1/4 | 66.15 | inf | `undef` | 6 | 6 | 0 | +6 | 0.031 | helped | - |
| jeebench | llama-3.1-8b-instruct | 7-1 | 4/4 | 2.02 | 173.71 | forbid | 24 | 2 | 19 | -17 | 0.000 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 6-2 | 4/4 | 2.02 | 0.74 | **act** | 17 | 5 | 7 | -2 | 0.774 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 6-1-1 | 4/4 | 2.02 | 6.31 | forbid | 7 | 2 | 3 | -1 | 1.000 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-3 | 4/4 | 2.02 | 10.00 | forbid | 8 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-2-1 | 4/4 | 2.02 | 29.29 | forbid | 17 | 2 | 10 | -8 | 0.039 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-1-1-1 | 4/4 | 2.02 | 6.00 | forbid | 17 | 1 | 8 | -7 | 0.039 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-3-1 | 4/4 | 2.02 | 1.00 | **act** | 24 | 7 | 10 | -3 | 0.629 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 4-2-2 | 4/4 | 2.02 | 4.38 | forbid | 9 | 1 | 6 | -5 | 0.125 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-2-1-1 | 4/4 | 2.02 | 1.67 | **act** | 13 | 3 | 3 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | 4-1-1-1-1 | 4/4 | 2.02 | 6.82 | forbid | 10 | 0 | 5 | -5 | 0.062 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-4 | 4/4 | 2.02 | 0.06 | **act** | 5 | 3 | 1 | +2 | 0.625 | helped | YES |
| jeebench | llama-3.1-8b-instruct | 3-3-2 | 4/4 | 2.02 | 0.60 | **act** | 7 | 2 | 1 | +1 | 1.000 | helped | YES |
| jeebench | llama-3.1-8b-instruct | 3-3-1-1 | 4/4 | 2.02 | 16.00 | forbid | 6 | 1 | 4 | -3 | 0.375 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 3-2-2-1 | 4/4 | 2.02 | 5.71 | forbid | 22 | 3 | 5 | -2 | 0.727 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 3-2-1-1-1 | 4/4 | 2.02 | 1.00 | **act** | 27 | 2 | 6 | -4 | 0.289 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 4/4 | 2.02 | 9.12 | forbid | 20 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 2-2-2-2 | 4/4 | 2.02 | 0.00 | **act** | 1 | 0 | 0 | +0 | - | tie | - |
| jeebench | llama-3.1-8b-instruct | 2-2-2-1-1 | 4/4 | 2.02 | 2.17 | forbid | 5 | 0 | 0 | +0 | - | tie | - |
| jeebench | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 4/4 | 2.02 | 1.28 | **act** | 22 | 0 | 4 | -4 | 0.125 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 4/4 | 2.02 | 3.19 | forbid | 38 | 1 | 6 | -5 | 0.125 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 4/4 | 2.02 | 0.00 | **act** | 16 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | ragged | 4/4 | 2.02 | 2.01 | **act** | 74 | 13 | 16 | -3 | 0.711 | hurt | NO |
| jeebench | gemma-3-12b-it | 7-1 | 4/4 | 2.39 | 173.71 | forbid | 39 | 4 | 29 | -25 | 0.000 | hurt | YES |
| jeebench | gemma-3-12b-it | 6-2 | 4/4 | 2.39 | 0.74 | **act** | 19 | 5 | 10 | -5 | 0.302 | hurt | NO |
| jeebench | gemma-3-12b-it | 6-1-1 | 4/4 | 2.39 | 6.31 | forbid | 13 | 3 | 5 | -2 | 0.727 | hurt | YES |
| jeebench | gemma-3-12b-it | 5-3 | 4/4 | 2.39 | 10.00 | forbid | 6 | 0 | 3 | -3 | 0.250 | hurt | YES |
| jeebench | gemma-3-12b-it | 5-2-1 | 4/4 | 2.39 | 29.29 | forbid | 21 | 5 | 13 | -8 | 0.096 | hurt | YES |
| jeebench | gemma-3-12b-it | 5-1-1-1 | 4/4 | 2.39 | 6.00 | forbid | 10 | 0 | 5 | -5 | 0.062 | hurt | YES |
| jeebench | gemma-3-12b-it | 4-3-1 | 4/4 | 2.39 | 1.00 | **act** | 23 | 8 | 3 | +5 | 0.227 | helped | YES |
| jeebench | gemma-3-12b-it | 4-2-2 | 4/4 | 2.39 | 4.38 | forbid | 7 | 1 | 3 | -2 | 0.625 | hurt | YES |
| jeebench | gemma-3-12b-it | 4-2-1-1 | 4/4 | 2.39 | 1.67 | **act** | 20 | 6 | 5 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-12b-it | 4-1-1-1-1 | 4/4 | 2.39 | 6.82 | forbid | 12 | 0 | 6 | -6 | 0.031 | hurt | YES |
| jeebench | gemma-3-12b-it | 4-4 | 4/4 | 2.39 | 0.06 | **act** | 6 | 3 | 3 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-12b-it | 3-3-2 | 4/4 | 2.39 | 0.60 | **act** | 8 | 4 | 1 | +3 | 0.375 | helped | YES |
| jeebench | gemma-3-12b-it | 3-3-1-1 | 4/4 | 2.39 | 16.00 | forbid | 10 | 2 | 3 | -1 | 1.000 | hurt | YES |
| jeebench | gemma-3-12b-it | 3-2-2-1 | 4/4 | 2.39 | 5.71 | forbid | 20 | 7 | 5 | +2 | 0.774 | helped | NO |
| jeebench | gemma-3-12b-it | 3-2-1-1-1 | 4/4 | 2.39 | 1.00 | **act** | 25 | 4 | 7 | -3 | 0.549 | hurt | NO |
| jeebench | gemma-3-12b-it | 3-1-1-1-1-1 | 4/4 | 2.39 | 9.12 | forbid | 18 | 2 | 4 | -2 | 0.688 | hurt | YES |
| jeebench | gemma-3-12b-it | 2-2-2-2 | 4/4 | 2.39 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gemma-3-12b-it | 2-2-2-1-1 | 4/4 | 2.39 | 2.17 | **act** | 8 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gemma-3-12b-it | 2-2-1-1-1-1 | 4/4 | 2.39 | 1.28 | **act** | 18 | 3 | 3 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-12b-it | 2-1-1-1-1-1-1 | 4/4 | 2.39 | 3.19 | forbid | 36 | 1 | 4 | -3 | 0.375 | hurt | YES |
| jeebench | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 4/4 | 2.39 | 0.00 | **act** | 14 | 2 | 1 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-12b-it | ragged | 4/4 | 2.39 | 2.01 | **act** | 60 | 15 | 15 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 7-1 | 3/4 | 2.30 | 173.71 | forbid | 35 | 3 | 26 | -23 | 0.000 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 6-2 | 3/4 | 2.30 | 0.74 | **act** | 10 | 3 | 4 | -1 | 1.000 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 6-1-1 | 3/4 | 2.30 | 6.31 | forbid | 17 | 6 | 6 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 5-3 | 3/4 | 2.30 | 10.00 | forbid | 6 | 1 | 4 | -3 | 0.375 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 5-2-1 | 3/4 | 2.30 | 29.29 | forbid | 17 | 5 | 11 | -6 | 0.210 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 5-1-1-1 | 3/4 | 2.30 | 6.00 | forbid | 15 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-3-1 | 3/4 | 2.30 | 1.00 | **act** | 23 | 8 | 6 | +2 | 0.791 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-2-2 | 3/4 | 2.30 | 4.38 | forbid | 13 | 1 | 6 | -5 | 0.125 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-2-1-1 | 3/4 | 2.30 | 1.67 | **act** | 24 | 6 | 10 | -4 | 0.454 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 3/4 | 2.30 | 6.82 | forbid | 9 | 0 | 4 | -4 | 0.125 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-4 | 3/4 | 2.30 | 0.06 | **act** | 5 | 2 | 2 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 3-3-2 | 3/4 | 2.30 | 0.60 | **act** | 5 | 1 | 0 | +1 | 1.000 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-3-1-1 | 3/4 | 2.30 | 16.00 | forbid | 13 | 2 | 5 | -3 | 0.453 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-2-2-1 | 3/4 | 2.30 | 5.71 | forbid | 20 | 4 | 5 | -1 | 1.000 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 3/4 | 2.30 | 1.00 | **act** | 29 | 4 | 5 | -1 | 1.000 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 3-1-1-1-1-1 | 3/4 | 2.30 | 9.12 | forbid | 18 | 3 | 2 | +1 | 1.000 | helped | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-2-2 | 3/4 | 2.30 | 0.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 3/4 | 2.30 | 2.17 | **act** | 7 | 0 | 0 | +0 | - | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 3/4 | 2.30 | 1.28 | **act** | 22 | 3 | 4 | -1 | 1.000 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 3/4 | 2.30 | 3.19 | forbid | 41 | 3 | 5 | -2 | 0.727 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 3/4 | 2.30 | 0.00 | **act** | 16 | 3 | 1 | +2 | 0.625 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | ragged | 3/4 | 2.30 | 2.01 | **act** | 72 | 13 | 17 | -4 | 0.585 | hurt | NO |
| jeebench | gemma-3-27b-it | 7-1 | 3/4 | 1.90 | 173.71 | forbid | 33 | 2 | 27 | -25 | 0.000 | hurt | YES |
| jeebench | gemma-3-27b-it | 6-2 | 3/4 | 1.90 | 0.74 | **act** | 17 | 4 | 8 | -4 | 0.388 | hurt | NO |
| jeebench | gemma-3-27b-it | 6-1-1 | 3/4 | 1.90 | 6.31 | forbid | 23 | 3 | 11 | -8 | 0.057 | hurt | YES |
| jeebench | gemma-3-27b-it | 5-3 | 3/4 | 1.90 | 10.00 | forbid | 4 | 0 | 3 | -3 | 0.250 | hurt | YES |
| jeebench | gemma-3-27b-it | 5-2-1 | 3/4 | 1.90 | 29.29 | forbid | 20 | 3 | 12 | -9 | 0.035 | hurt | YES |
| jeebench | gemma-3-27b-it | 5-1-1-1 | 3/4 | 1.90 | 6.00 | forbid | 9 | 2 | 4 | -2 | 0.688 | hurt | YES |
| jeebench | gemma-3-27b-it | 4-3-1 | 3/4 | 1.90 | 1.00 | **act** | 23 | 7 | 7 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | 4-2-2 | 3/4 | 1.90 | 4.38 | forbid | 9 | 1 | 3 | -2 | 0.625 | hurt | YES |
| jeebench | gemma-3-27b-it | 4-2-1-1 | 3/4 | 1.90 | 1.67 | **act** | 23 | 6 | 8 | -2 | 0.791 | hurt | NO |
| jeebench | gemma-3-27b-it | 4-1-1-1-1 | 3/4 | 1.90 | 6.82 | forbid | 8 | 1 | 2 | -1 | 1.000 | hurt | YES |
| jeebench | gemma-3-27b-it | 4-4 | 3/4 | 1.90 | 0.06 | **act** | 7 | 2 | 4 | -2 | 0.688 | hurt | NO |
| jeebench | gemma-3-27b-it | 3-3-2 | 3/4 | 1.90 | 0.60 | **act** | 10 | 4 | 2 | +2 | 0.688 | helped | YES |
| jeebench | gemma-3-27b-it | 3-3-1-1 | 3/4 | 1.90 | 16.00 | forbid | 11 | 1 | 5 | -4 | 0.219 | hurt | YES |
| jeebench | gemma-3-27b-it | 3-2-2-1 | 3/4 | 1.90 | 5.71 | forbid | 20 | 5 | 6 | -1 | 1.000 | hurt | YES |
| jeebench | gemma-3-27b-it | 3-2-1-1-1 | 3/4 | 1.90 | 1.00 | **act** | 34 | 4 | 6 | -2 | 0.754 | hurt | NO |
| jeebench | gemma-3-27b-it | 3-1-1-1-1-1 | 3/4 | 1.90 | 9.12 | forbid | 17 | 2 | 2 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | 2-2-2-2 | 3/4 | 1.90 | 0.00 | **act** | 2 | 1 | 0 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-27b-it | 2-2-2-1-1 | 3/4 | 1.90 | 2.17 | forbid | 9 | 2 | 0 | +2 | 0.500 | helped | NO |
| jeebench | gemma-3-27b-it | 2-2-1-1-1-1 | 3/4 | 1.90 | 1.28 | **act** | 23 | 4 | 3 | +1 | 1.000 | helped | YES |
| jeebench | gemma-3-27b-it | 2-1-1-1-1-1-1 | 3/4 | 1.90 | 3.19 | forbid | 37 | 4 | 4 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 3/4 | 1.90 | 0.00 | **act** | 19 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | gemma-3-27b-it | ragged | 3/4 | 1.90 | 2.01 | forbid | 71 | 15 | 18 | -3 | 0.728 | hurt | YES |
| jeebench | qwen3-14b | 7-1 | 1/4 | 7.41 | 173.71 | forbid | 18 | 2 | 13 | -11 | 0.007 | hurt | YES |
| jeebench | qwen3-14b | 6-2 | 1/4 | 7.41 | 0.74 | **act** | 12 | 10 | 0 | +10 | 0.002 | helped | YES |
| jeebench | qwen3-14b | 6-1-1 | 1/4 | 7.41 | 6.31 | **act** | 12 | 8 | 2 | +6 | 0.109 | helped | YES |
| jeebench | qwen3-14b | 5-3 | 1/4 | 7.41 | 10.00 | forbid | 2 | 2 | 0 | +2 | 0.500 | helped | NO |
| jeebench | qwen3-14b | 5-2-1 | 1/4 | 7.41 | 29.29 | forbid | 10 | 5 | 4 | +1 | 1.000 | helped | NO |
| jeebench | qwen3-14b | 5-1-1-1 | 1/4 | 7.41 | 6.00 | **act** | 7 | 4 | 1 | +3 | 0.375 | helped | YES |
| jeebench | qwen3-14b | 4-3-1 | 1/4 | 7.41 | 1.00 | **act** | 20 | 12 | 4 | +8 | 0.077 | helped | YES |
| jeebench | qwen3-14b | 4-2-2 | 1/4 | 7.41 | 4.38 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | qwen3-14b | 4-2-1-1 | 1/4 | 7.41 | 1.67 | **act** | 12 | 6 | 1 | +5 | 0.125 | helped | YES |
| jeebench | qwen3-14b | 4-1-1-1-1 | 1/4 | 7.41 | 6.82 | **act** | 5 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | qwen3-14b | 4-4 | 1/4 | 7.41 | 0.06 | **act** | 6 | 3 | 2 | +1 | 1.000 | helped | YES |
| jeebench | qwen3-14b | 3-3-2 | 1/4 | 7.41 | 0.60 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | qwen3-14b | 3-3-1-1 | 1/4 | 7.41 | 16.00 | forbid | 8 | 5 | 2 | +3 | 0.453 | helped | NO |
| jeebench | qwen3-14b | 3-2-2-1 | 1/4 | 7.41 | 5.71 | **act** | 18 | 8 | 2 | +6 | 0.109 | helped | YES |
| jeebench | qwen3-14b | 3-2-1-1-1 | 1/4 | 7.41 | 1.00 | **act** | 22 | 10 | 4 | +6 | 0.180 | helped | YES |
| jeebench | qwen3-14b | 3-1-1-1-1-1 | 1/4 | 7.41 | 9.12 | forbid | 7 | 4 | 0 | +4 | 0.125 | helped | NO |
| jeebench | qwen3-14b | 2-2-2-2 | 1/4 | 7.41 | 0.00 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | qwen3-14b | 2-2-2-1-1 | 1/4 | 7.41 | 2.17 | **act** | 3 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | qwen3-14b | 2-2-1-1-1-1 | 1/4 | 7.41 | 1.28 | **act** | 13 | 7 | 1 | +6 | 0.070 | helped | YES |
| jeebench | qwen3-14b | 2-1-1-1-1-1-1 | 1/4 | 7.41 | 3.19 | **act** | 16 | 5 | 2 | +3 | 0.453 | helped | YES |
| jeebench | qwen3-14b | 1-1-1-1-1-1-1-1 | 1/4 | 7.41 | 0.00 | **act** | 8 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | qwen3-14b | ragged | 1/4 | 7.41 | 2.01 | **act** | 43 | 22 | 9 | +13 | 0.029 | helped | YES |
| jeebench | gpt-oss-20b | 7-1 | 1/4 | 41.78 | 173.71 | forbid | 9 | 3 | 6 | -3 | 0.508 | hurt | YES |
| jeebench | gpt-oss-20b | 6-2 | 1/4 | 41.78 | 0.74 | **act** | 12 | 11 | 0 | +11 | 0.001 | helped | YES |
| jeebench | gpt-oss-20b | 6-1-1 | 1/4 | 41.78 | 6.31 | **act** | 9 | 8 | 1 | +7 | 0.039 | helped | YES |
| jeebench | gpt-oss-20b | 5-3 | 1/4 | 41.78 | 10.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gpt-oss-20b | 5-2-1 | 1/4 | 41.78 | 29.29 | **act** | 12 | 10 | 1 | +9 | 0.012 | helped | YES |
| jeebench | gpt-oss-20b | 5-1-1-1 | 1/4 | 41.78 | 6.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 4-3-1 | 1/4 | 41.78 | 1.00 | **act** | 14 | 13 | 1 | +12 | 0.002 | helped | YES |
| jeebench | gpt-oss-20b | 4-2-2 | 1/4 | 41.78 | 4.38 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-20b | 4-2-1-1 | 1/4 | 41.78 | 1.67 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| jeebench | gpt-oss-20b | 4-1-1-1-1 | 1/4 | 41.78 | 6.82 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-20b | 4-4 | 1/4 | 41.78 | 0.06 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 3-3-2 | 1/4 | 41.78 | 0.60 | **act** | 5 | 5 | 0 | +5 | 0.062 | helped | YES |
| jeebench | gpt-oss-20b | 3-3-1-1 | 1/4 | 41.78 | 16.00 | **act** | 7 | 6 | 1 | +5 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 3-2-2-1 | 1/4 | 41.78 | 5.71 | **act** | 13 | 11 | 0 | +11 | 0.001 | helped | YES |
| jeebench | gpt-oss-20b | 3-2-1-1-1 | 1/4 | 41.78 | 1.00 | **act** | 14 | 12 | 1 | +11 | 0.003 | helped | YES |
| jeebench | gpt-oss-20b | 3-1-1-1-1-1 | 1/4 | 41.78 | 9.12 | **act** | 7 | 6 | 0 | +6 | 0.031 | helped | YES |
| jeebench | gpt-oss-20b | 2-2-2-2 | 1/4 | 41.78 | 0.00 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-20b | 2-2-2-1-1 | 1/4 | 41.78 | 2.17 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-20b | 2-2-1-1-1-1 | 1/4 | 41.78 | 1.28 | **act** | 14 | 12 | 0 | +12 | 0.000 | helped | YES |
| jeebench | gpt-oss-20b | 2-1-1-1-1-1-1 | 1/4 | 41.78 | 3.19 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| jeebench | gpt-oss-20b | 1-1-1-1-1-1-1-1 | 1/4 | 41.78 | 0.00 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-20b | ragged | 1/4 | 41.78 | 2.01 | **act** | 29 | 23 | 2 | +21 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 7-1 | 1/4 | 152.33 | 173.71 | forbid | 6 | 4 | 2 | +2 | 0.688 | helped | NO |
| jeebench | gpt-oss-120b | 6-2 | 1/4 | 152.33 | 0.74 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| jeebench | gpt-oss-120b | 6-1-1 | 1/4 | 152.33 | 6.31 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-120b | 5-3 | 1/4 | 152.33 | 10.00 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gpt-oss-120b | 5-2-1 | 1/4 | 152.33 | 29.29 | **act** | 11 | 9 | 2 | +7 | 0.065 | helped | YES |
| jeebench | gpt-oss-120b | 5-1-1-1 | 1/4 | 152.33 | 6.00 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 4-3-1 | 1/4 | 152.33 | 1.00 | **act** | 16 | 15 | 1 | +14 | 0.001 | helped | YES |
| jeebench | gpt-oss-120b | 4-2-2 | 1/4 | 152.33 | 4.38 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 4-2-1-1 | 1/4 | 152.33 | 1.67 | **act** | 8 | 8 | 0 | +8 | 0.008 | helped | YES |
| jeebench | gpt-oss-120b | 4-1-1-1-1 | 1/4 | 152.33 | 6.82 | **act** | 2 | 2 | 0 | +2 | 0.500 | helped | YES |
| jeebench | gpt-oss-120b | 4-4 | 1/4 | 152.33 | 0.06 | **act** | 4 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 3-3-2 | 1/4 | 152.33 | 0.60 | **act** | 6 | 6 | 0 | +6 | 0.031 | helped | YES |
| jeebench | gpt-oss-120b | 3-3-1-1 | 1/4 | 152.33 | 16.00 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-120b | 3-2-2-1 | 1/4 | 152.33 | 5.71 | **act** | 14 | 13 | 0 | +13 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 3-2-1-1-1 | 1/4 | 152.33 | 1.00 | **act** | 15 | 14 | 1 | +13 | 0.001 | helped | YES |
| jeebench | gpt-oss-120b | 3-1-1-1-1-1 | 1/4 | 152.33 | 9.12 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-120b | 2-2-2-2 | 1/4 | 152.33 | 0.00 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-120b | 2-2-2-1-1 | 1/4 | 152.33 | 2.17 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |
| jeebench | gpt-oss-120b | 2-2-1-1-1-1 | 1/4 | 152.33 | 1.28 | **act** | 13 | 12 | 0 | +12 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 2-1-1-1-1-1-1 | 1/4 | 152.33 | 3.19 | **act** | 12 | 10 | 0 | +10 | 0.002 | helped | YES |
| jeebench | gpt-oss-120b | 1-1-1-1-1-1-1-1 | 1/4 | 152.33 | 0.00 | **act** | 8 | 8 | 0 | +8 | 0.008 | helped | YES |
| jeebench | gpt-oss-120b | ragged | 1/4 | 152.33 | 2.01 | **act** | 36 | 31 | 3 | +28 | 0.000 | helped | YES |

## 4. Joint crosstab: scope against licence

Buckets by how many solvers are in scope and what Eq. (2) said, with what the overturns
then did. `undef` buckets are excluded.

| C1 in scope | C2 | buckets | helped | hurt | tie | total net |
|---|---|---|---|---|---|---|
| 4/4 | act | 52 | 20 | 19 | 13 | -16 |
| 4/4 | forbid | 52 | 8 | 41 | 3 | -216 |
| 3/4 | act | 46 | 20 | 15 | 11 | +16 |
| 3/4 | forbid | 45 | 11 | 28 | 6 | -102 |
| 2/4 | act | 31 | 22 | 2 | 7 | +43 |
| 2/4 | forbid | 16 | 9 | 5 | 2 | +13 |
| 1/4 | act | 99 | 98 | 0 | 1 | +671 |
| 1/4 | forbid | 15 | 12 | 2 | 1 | +16 |
| 0/4 | act | 9 | 8 | 1 | 0 | +13 |
| 0/4 | forbid | 4 | 2 | 0 | 2 | +3 |

## 5. The C1 detail behind `x/4`

`vote` = checker solves below maj@8 (the weak-checker rescue), `cross` = between maj@8
and pass@8, `out` = at or above pass@8.

| benchmark | checker | checker solves | gemma-3-4b-it (maj@8 / pass@8) | mistral-nemo (maj@8 / pass@8) | granite-4.2-8b (maj@8 / pass@8) | phi-4 (maj@8 / pass@8) | x/4 |
|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 74.0% | vote (90.4 / 96.2) | vote (88.1 / 95.7) | vote (94.9 / 97.0) | vote (95.5 / 98.0) | 4/4 |
| gsm8k | gemma-3-12b-it | 93.2% | cross (90.4 / 96.2) | cross (88.1 / 95.7) | vote (94.9 / 97.0) | vote (95.5 / 98.0) | 4/4 |
| gsm8k | mistral-small-3.2-24b-instruct | 94.4% | cross (90.4 / 96.2) | cross (88.1 / 95.7) | vote (94.9 / 97.0) | vote (95.5 / 98.0) | 4/4 |
| gsm8k | gemma-3-27b-it | 96.0% | cross (90.4 / 96.2) | out (88.1 / 95.7) | cross (94.9 / 97.0) | cross (95.5 / 98.0) | 3/4 |
| gsm8k | qwen3-14b | 96.7% | out (90.4 / 96.2) | out (88.1 / 95.7) | cross (94.9 / 97.0) | cross (95.5 / 98.0) | 2/4 |
| gsm8k | gpt-oss-20b | 96.7% | out (90.4 / 96.2) | out (88.1 / 95.7) | cross (94.9 / 97.0) | cross (95.5 / 98.0) | 2/4 |
| gsm8k | gpt-oss-120b | 98.0% | out (90.4 / 96.2) | out (88.1 / 95.7) | out (94.9 / 97.0) | out (95.5 / 98.0) | 0/4 |
| math500 | llama-3.1-8b-instruct | 38.1% | vote (69.5 / 83.0) | vote (50.2 / 69.3) | vote (98.8 / 99.0) | vote (86.5 / 91.8) | 4/4 |
| math500 | gemma-3-12b-it | 81.8% | cross (69.5 / 83.0) | out (50.2 / 69.3) | vote (98.8 / 99.0) | vote (86.5 / 91.8) | 3/4 |
| math500 | mistral-small-3.2-24b-instruct | 77.3% | cross (69.5 / 83.0) | out (50.2 / 69.3) | vote (98.8 / 99.0) | vote (86.5 / 91.8) | 3/4 |
| math500 | gemma-3-27b-it | 88.9% | out (69.5 / 83.0) | out (50.2 / 69.3) | vote (98.8 / 99.0) | cross (86.5 / 91.8) | 2/4 |
| math500 | qwen3-14b | 95.5% | out (69.5 / 83.0) | out (50.2 / 69.3) | vote (98.8 / 99.0) | out (86.5 / 91.8) | 1/4 |
| math500 | gpt-oss-20b | 95.3% | out (69.5 / 83.0) | out (50.2 / 69.3) | vote (98.8 / 99.0) | out (86.5 / 91.8) | 1/4 |
| math500 | gpt-oss-120b | 94.1% | out (69.5 / 83.0) | out (50.2 / 69.3) | vote (98.8 / 99.0) | out (86.5 / 91.8) | 1/4 |
| jeebench | llama-3.1-8b-instruct | 9.6% | vote (33.9 / 63.0) | vote (17.6 / 46.6) | vote (94.0 / 97.9) | vote (54.4 / 81.6) | 4/4 |
| jeebench | gemma-3-12b-it | 43.8% | cross (33.9 / 63.0) | cross (17.6 / 46.6) | vote (94.0 / 97.9) | vote (54.4 / 81.6) | 4/4 |
| jeebench | mistral-small-3.2-24b-instruct | 47.4% | cross (33.9 / 63.0) | out (17.6 / 46.6) | vote (94.0 / 97.9) | vote (54.4 / 81.6) | 3/4 |
| jeebench | gemma-3-27b-it | 59.8% | cross (33.9 / 63.0) | out (17.6 / 46.6) | vote (94.0 / 97.9) | cross (54.4 / 81.6) | 3/4 |
| jeebench | qwen3-14b | 87.3% | out (33.9 / 63.0) | out (17.6 / 46.6) | vote (94.0 / 97.9) | out (54.4 / 81.6) | 1/4 |
| jeebench | gpt-oss-20b | 94.8% | out (33.9 / 63.0) | out (17.6 / 46.6) | cross (94.0 / 97.9) | out (54.4 / 81.6) | 1/4 |
| jeebench | gpt-oss-120b | 89.1% | out (33.9 / 63.0) | out (17.6 / 46.6) | vote (94.0 / 97.9) | out (54.4 / 81.6) | 1/4 |
