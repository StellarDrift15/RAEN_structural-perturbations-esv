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

Sample budget k = 4.

## 1. How to read a row

- **C1 in scope `x/4`** -- how many of the 4 pool solvers (gemma-3-4b-it, mistral-nemo, granite-4.2-8b, phi-4) have `pass@4 > checker_alone` in this cell. `0/4` means even a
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

20 of 21 cells, 94 buckets. These are the only cells where verified selection can beat
asking the checker directly, so they carry the paper's positive claim.

| benchmark | checker | split | C1 in scope | L(dev) | bar(dev) | C2 licensed | test overturns | fixes | breaks | net | p | outcome | hit? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 3-1 | 4/4 | 1.21 | 99.00 | forbid | 26 | 2 | 23 | -21 | 0.000 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 2-1-1 | 4/4 | 1.21 | 5.18 | forbid | 23 | 5 | 12 | -7 | 0.143 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 2-2 | 4/4 | 1.21 | 0.16 | **act** | 5 | 3 | 2 | +1 | 1.000 | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 1-1-1-1 | 4/4 | 1.21 | 1.55 | forbid | 6 | 2 | 0 | +2 | 0.500 | helped | NO |
| gsm8k | gemma-3-12b-it | 3-1 | 3/4 | 3.79 | 99.00 | forbid | 14 | 4 | 8 | -4 | 0.388 | hurt | YES |
| gsm8k | gemma-3-12b-it | 2-1-1 | 3/4 | 3.79 | 5.18 | forbid | 17 | 11 | 2 | +9 | 0.022 | helped | NO |
| gsm8k | gemma-3-12b-it | 2-2 | 3/4 | 3.79 | 0.16 | **act** | 10 | 8 | 1 | +7 | 0.039 | helped | YES |
| gsm8k | gemma-3-12b-it | 1-1-1-1 | 3/4 | 3.79 | 1.55 | **act** | 13 | 7 | 2 | +5 | 0.180 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 3-1 | 2/4 | 5.30 | 99.00 | forbid | 9 | 2 | 7 | -5 | 0.180 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-1-1 | 2/4 | 5.30 | 5.18 | **act** | 19 | 10 | 7 | +3 | 0.629 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2 | 2/4 | 5.30 | 0.16 | **act** | 8 | 5 | 0 | +5 | 0.062 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 1-1-1-1 | 2/4 | 5.30 | 1.55 | **act** | 10 | 6 | 0 | +6 | 0.031 | helped | YES |
| gsm8k | gemma-3-27b-it | 3-1 | 2/4 | 6.18 | 99.00 | forbid | 10 | 2 | 5 | -3 | 0.453 | hurt | YES |
| gsm8k | gemma-3-27b-it | 2-1-1 | 2/4 | 6.18 | 5.18 | **act** | 13 | 11 | 1 | +10 | 0.006 | helped | YES |
| gsm8k | gemma-3-27b-it | 2-2 | 2/4 | 6.18 | 0.16 | **act** | 10 | 9 | 0 | +9 | 0.004 | helped | YES |
| gsm8k | gemma-3-27b-it | 1-1-1-1 | 2/4 | 6.18 | 1.55 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| gsm8k | qwen3-14b | 3-1 | 1/4 | 12.89 | 99.00 | forbid | 8 | 5 | 3 | +2 | 0.727 | helped | NO |
| gsm8k | qwen3-14b | 2-1-1 | 1/4 | 12.89 | 5.18 | **act** | 15 | 14 | 0 | +14 | 0.000 | helped | YES |
| gsm8k | qwen3-14b | 2-2 | 1/4 | 12.89 | 0.16 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| gsm8k | qwen3-14b | 1-1-1-1 | 1/4 | 12.89 | 1.55 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| gsm8k | gpt-oss-20b | 3-1 | 1/4 | 13.77 | 99.00 | forbid | 8 | 5 | 3 | +2 | 0.727 | helped | NO |
| gsm8k | gpt-oss-20b | 2-1-1 | 1/4 | 13.77 | 5.18 | **act** | 15 | 14 | 1 | +13 | 0.001 | helped | YES |
| gsm8k | gpt-oss-20b | 2-2 | 1/4 | 13.77 | 0.16 | **act** | 10 | 9 | 0 | +9 | 0.004 | helped | YES |
| gsm8k | gpt-oss-20b | 1-1-1-1 | 1/4 | 13.77 | 1.55 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| math500 | llama-3.1-8b-instruct | 3-1 | 4/4 | 1.96 | 65.00 | forbid | 24 | 2 | 15 | -13 | 0.002 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 2-1-1 | 4/4 | 1.96 | 2.22 | forbid | 63 | 8 | 21 | -13 | 0.024 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 2-2 | 4/4 | 1.96 | 0.50 | **act** | 11 | 0 | 4 | -4 | 0.125 | hurt | NO |
| math500 | llama-3.1-8b-instruct | 1-1-1-1 | 4/4 | 1.96 | 1.22 | **act** | 59 | 6 | 6 | +0 | 1.000 | tie | - |
| math500 | llama-3.1-8b-instruct | ragged | 4/4 | 1.96 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| math500 | gemma-3-12b-it | 3-1 | 2/4 | 5.22 | 65.00 | forbid | 14 | 6 | 5 | +1 | 1.000 | helped | NO |
| math500 | gemma-3-12b-it | 2-1-1 | 2/4 | 5.22 | 2.22 | **act** | 51 | 20 | 7 | +13 | 0.019 | helped | YES |
| math500 | gemma-3-12b-it | 2-2 | 2/4 | 5.22 | 0.50 | **act** | 14 | 8 | 2 | +6 | 0.109 | helped | YES |
| math500 | gemma-3-12b-it | 1-1-1-1 | 2/4 | 5.22 | 1.22 | **act** | 65 | 20 | 3 | +17 | 0.000 | helped | YES |
| math500 | gemma-3-12b-it | ragged | 2/4 | 5.22 | inf | `undef` | 4 | 3 | 0 | +3 | 0.250 | helped | - |
| math500 | mistral-small-3.2-24b-instruct | 3-1 | 2/4 | 3.41 | 65.00 | forbid | 21 | 6 | 9 | -3 | 0.607 | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-1-1 | 2/4 | 3.41 | 2.22 | **act** | 55 | 20 | 10 | +10 | 0.099 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-2 | 2/4 | 3.41 | 0.50 | **act** | 14 | 5 | 5 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 1-1-1-1 | 2/4 | 3.41 | 1.22 | **act** | 90 | 19 | 3 | +16 | 0.001 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | ragged | 2/4 | 3.41 | inf | `undef` | 3 | 2 | 0 | +2 | 0.500 | helped | - |
| math500 | gemma-3-27b-it | 3-1 | 2/4 | 5.71 | 65.00 | forbid | 13 | 6 | 3 | +3 | 0.508 | helped | NO |
| math500 | gemma-3-27b-it | 2-1-1 | 2/4 | 5.71 | 2.22 | **act** | 51 | 26 | 6 | +20 | 0.001 | helped | YES |
| math500 | gemma-3-27b-it | 2-2 | 2/4 | 5.71 | 0.50 | **act** | 12 | 6 | 3 | +3 | 0.508 | helped | YES |
| math500 | gemma-3-27b-it | 1-1-1-1 | 2/4 | 5.71 | 1.22 | **act** | 74 | 25 | 1 | +24 | 0.000 | helped | YES |
| math500 | gemma-3-27b-it | ragged | 2/4 | 5.71 | inf | `undef` | 3 | 2 | 0 | +2 | 0.500 | helped | - |
| math500 | qwen3-14b | 3-1 | 1/4 | 27.12 | 65.00 | forbid | 9 | 6 | 1 | +5 | 0.125 | helped | NO |
| math500 | qwen3-14b | 2-1-1 | 1/4 | 27.12 | 2.22 | **act** | 39 | 28 | 3 | +25 | 0.000 | helped | YES |
| math500 | qwen3-14b | 2-2 | 1/4 | 27.12 | 0.50 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | qwen3-14b | 1-1-1-1 | 1/4 | 27.12 | 1.22 | **act** | 38 | 30 | 0 | +30 | 0.000 | helped | YES |
| math500 | qwen3-14b | ragged | 1/4 | 27.12 | inf | `undef` | 3 | 3 | 0 | +3 | 0.250 | helped | - |
| math500 | gpt-oss-20b | 3-1 | 1/4 | 43.30 | 65.00 | forbid | 9 | 6 | 3 | +3 | 0.508 | helped | NO |
| math500 | gpt-oss-20b | 2-1-1 | 1/4 | 43.30 | 2.22 | **act** | 33 | 29 | 0 | +29 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | 2-2 | 1/4 | 43.30 | 0.50 | **act** | 10 | 7 | 1 | +6 | 0.070 | helped | YES |
| math500 | gpt-oss-20b | 1-1-1-1 | 1/4 | 43.30 | 1.22 | **act** | 41 | 34 | 0 | +34 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | ragged | 1/4 | 43.30 | inf | `undef` | 2 | 2 | 0 | +2 | 0.500 | helped | - |
| math500 | gpt-oss-120b | 3-1 | 1/4 | 50.51 | 65.00 | forbid | 7 | 6 | 1 | +5 | 0.125 | helped | NO |
| math500 | gpt-oss-120b | 2-1-1 | 1/4 | 50.51 | 2.22 | **act** | 34 | 29 | 0 | +29 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | 2-2 | 1/4 | 50.51 | 0.50 | **act** | 8 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | gpt-oss-120b | 1-1-1-1 | 1/4 | 50.51 | 1.22 | **act** | 35 | 32 | 0 | +32 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | ragged | 1/4 | 50.51 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| jeebench | llama-3.1-8b-instruct | 3-1 | 4/4 | 1.66 | 3.19 | forbid | 22 | 4 | 6 | -2 | 0.754 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 2-1-1 | 4/4 | 1.66 | 1.55 | **act** | 70 | 8 | 20 | -12 | 0.036 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 2-2 | 4/4 | 1.66 | 1.00 | **act** | 5 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | 1-1-1-1 | 4/4 | 1.66 | 1.55 | **act** | 31 | 2 | 2 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | ragged | 4/4 | 1.66 | 1.11 | **act** | 13 | 4 | 1 | +3 | 0.375 | helped | YES |
| jeebench | gemma-3-12b-it | 3-1 | 3/4 | 1.65 | 3.19 | forbid | 22 | 8 | 5 | +3 | 0.581 | helped | NO |
| jeebench | gemma-3-12b-it | 2-1-1 | 3/4 | 1.65 | 1.55 | **act** | 78 | 14 | 18 | -4 | 0.597 | hurt | NO |
| jeebench | gemma-3-12b-it | 2-2 | 3/4 | 1.65 | 1.00 | **act** | 11 | 5 | 0 | +5 | 0.062 | helped | YES |
| jeebench | gemma-3-12b-it | 1-1-1-1 | 3/4 | 1.65 | 1.55 | **act** | 52 | 7 | 3 | +4 | 0.344 | helped | YES |
| jeebench | gemma-3-12b-it | ragged | 3/4 | 1.65 | 1.11 | **act** | 22 | 4 | 4 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 3-1 | 3/4 | 1.79 | 3.19 | forbid | 25 | 5 | 8 | -3 | 0.581 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 2-1-1 | 3/4 | 1.79 | 1.55 | **act** | 81 | 16 | 22 | -6 | 0.418 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-2 | 3/4 | 1.79 | 1.00 | **act** | 15 | 6 | 5 | +1 | 1.000 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 1-1-1-1 | 3/4 | 1.79 | 1.55 | **act** | 70 | 9 | 4 | +5 | 0.267 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | ragged | 3/4 | 1.79 | 1.11 | **act** | 25 | 5 | 3 | +2 | 0.727 | helped | YES |
| jeebench | gemma-3-27b-it | 3-1 | 2/4 | 1.42 | 3.19 | forbid | 23 | 5 | 8 | -3 | 0.581 | hurt | YES |
| jeebench | gemma-3-27b-it | 2-1-1 | 2/4 | 1.42 | 1.55 | forbid | 78 | 12 | 19 | -7 | 0.281 | hurt | YES |
| jeebench | gemma-3-27b-it | 2-2 | 2/4 | 1.42 | 1.00 | **act** | 15 | 6 | 3 | +3 | 0.508 | helped | YES |
| jeebench | gemma-3-27b-it | 1-1-1-1 | 2/4 | 1.42 | 1.55 | forbid | 76 | 12 | 3 | +9 | 0.035 | helped | NO |
| jeebench | gemma-3-27b-it | ragged | 2/4 | 1.42 | 1.11 | **act** | 24 | 5 | 3 | +2 | 0.727 | helped | YES |
| jeebench | qwen3-14b | 3-1 | 1/4 | 7.19 | 3.19 | **act** | 15 | 9 | 2 | +7 | 0.065 | helped | YES |
| jeebench | qwen3-14b | 2-1-1 | 1/4 | 7.19 | 1.55 | **act** | 40 | 19 | 5 | +14 | 0.007 | helped | YES |
| jeebench | qwen3-14b | 2-2 | 1/4 | 7.19 | 1.00 | **act** | 16 | 13 | 1 | +12 | 0.002 | helped | YES |
| jeebench | qwen3-14b | 1-1-1-1 | 1/4 | 7.19 | 1.55 | **act** | 26 | 14 | 0 | +14 | 0.000 | helped | YES |
| jeebench | qwen3-14b | ragged | 1/4 | 7.19 | 1.11 | **act** | 10 | 5 | 2 | +3 | 0.453 | helped | YES |
| jeebench | gpt-oss-20b | 3-1 | 1/4 | 28.13 | 3.19 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-20b | 2-1-1 | 1/4 | 28.13 | 1.55 | **act** | 22 | 21 | 0 | +21 | 0.000 | helped | YES |
| jeebench | gpt-oss-20b | 2-2 | 1/4 | 28.13 | 1.00 | **act** | 13 | 11 | 0 | +11 | 0.001 | helped | YES |
| jeebench | gpt-oss-20b | 1-1-1-1 | 1/4 | 28.13 | 1.55 | **act** | 20 | 19 | 1 | +18 | 0.000 | helped | YES |
| jeebench | gpt-oss-20b | ragged | 1/4 | 28.13 | 1.11 | **act** | 5 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 3-1 | 1/4 | 144.45 | 3.19 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| jeebench | gpt-oss-120b | 2-1-1 | 1/4 | 144.45 | 1.55 | **act** | 20 | 20 | 0 | +20 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 2-2 | 1/4 | 144.45 | 1.00 | **act** | 11 | 10 | 0 | +10 | 0.002 | helped | YES |
| jeebench | gpt-oss-120b | 1-1-1-1 | 1/4 | 144.45 | 1.55 | **act** | 22 | 22 | 0 | +22 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | ragged | 1/4 | 144.45 | 1.11 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |

## 3. The full matrix, all cells

All 21 cells, 98 buckets. The out-of-scope majority is kept in
view deliberately: a `0/4` row that still shows `act` and a positive net is selection
working where it cannot pay, which is the scissors finding rather than a defect.

| benchmark | checker | split | C1 in scope | L(dev) | bar(dev) | C2 licensed | test overturns | fixes | breaks | net | p | outcome | hit? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 3-1 | 4/4 | 1.21 | 99.00 | forbid | 26 | 2 | 23 | -21 | 0.000 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 2-1-1 | 4/4 | 1.21 | 5.18 | forbid | 23 | 5 | 12 | -7 | 0.143 | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 2-2 | 4/4 | 1.21 | 0.16 | **act** | 5 | 3 | 2 | +1 | 1.000 | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 1-1-1-1 | 4/4 | 1.21 | 1.55 | forbid | 6 | 2 | 0 | +2 | 0.500 | helped | NO |
| gsm8k | gemma-3-12b-it | 3-1 | 3/4 | 3.79 | 99.00 | forbid | 14 | 4 | 8 | -4 | 0.388 | hurt | YES |
| gsm8k | gemma-3-12b-it | 2-1-1 | 3/4 | 3.79 | 5.18 | forbid | 17 | 11 | 2 | +9 | 0.022 | helped | NO |
| gsm8k | gemma-3-12b-it | 2-2 | 3/4 | 3.79 | 0.16 | **act** | 10 | 8 | 1 | +7 | 0.039 | helped | YES |
| gsm8k | gemma-3-12b-it | 1-1-1-1 | 3/4 | 3.79 | 1.55 | **act** | 13 | 7 | 2 | +5 | 0.180 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 3-1 | 2/4 | 5.30 | 99.00 | forbid | 9 | 2 | 7 | -5 | 0.180 | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-1-1 | 2/4 | 5.30 | 5.18 | **act** | 19 | 10 | 7 | +3 | 0.629 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2 | 2/4 | 5.30 | 0.16 | **act** | 8 | 5 | 0 | +5 | 0.062 | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 1-1-1-1 | 2/4 | 5.30 | 1.55 | **act** | 10 | 6 | 0 | +6 | 0.031 | helped | YES |
| gsm8k | gemma-3-27b-it | 3-1 | 2/4 | 6.18 | 99.00 | forbid | 10 | 2 | 5 | -3 | 0.453 | hurt | YES |
| gsm8k | gemma-3-27b-it | 2-1-1 | 2/4 | 6.18 | 5.18 | **act** | 13 | 11 | 1 | +10 | 0.006 | helped | YES |
| gsm8k | gemma-3-27b-it | 2-2 | 2/4 | 6.18 | 0.16 | **act** | 10 | 9 | 0 | +9 | 0.004 | helped | YES |
| gsm8k | gemma-3-27b-it | 1-1-1-1 | 2/4 | 6.18 | 1.55 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| gsm8k | qwen3-14b | 3-1 | 1/4 | 12.89 | 99.00 | forbid | 8 | 5 | 3 | +2 | 0.727 | helped | NO |
| gsm8k | qwen3-14b | 2-1-1 | 1/4 | 12.89 | 5.18 | **act** | 15 | 14 | 0 | +14 | 0.000 | helped | YES |
| gsm8k | qwen3-14b | 2-2 | 1/4 | 12.89 | 0.16 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| gsm8k | qwen3-14b | 1-1-1-1 | 1/4 | 12.89 | 1.55 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| gsm8k | gpt-oss-20b | 3-1 | 1/4 | 13.77 | 99.00 | forbid | 8 | 5 | 3 | +2 | 0.727 | helped | NO |
| gsm8k | gpt-oss-20b | 2-1-1 | 1/4 | 13.77 | 5.18 | **act** | 15 | 14 | 1 | +13 | 0.001 | helped | YES |
| gsm8k | gpt-oss-20b | 2-2 | 1/4 | 13.77 | 0.16 | **act** | 10 | 9 | 0 | +9 | 0.004 | helped | YES |
| gsm8k | gpt-oss-20b | 1-1-1-1 | 1/4 | 13.77 | 1.55 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| gsm8k | gpt-oss-120b | 3-1 | 0/4 | 21.91 | 99.00 | forbid | 8 | 6 | 2 | +4 | 0.289 | helped | NO |
| gsm8k | gpt-oss-120b | 2-1-1 | 0/4 | 21.91 | 5.18 | **act** | 14 | 14 | 0 | +14 | 0.000 | helped | YES |
| gsm8k | gpt-oss-120b | 2-2 | 0/4 | 21.91 | 0.16 | **act** | 11 | 9 | 1 | +8 | 0.021 | helped | YES |
| gsm8k | gpt-oss-120b | 1-1-1-1 | 0/4 | 21.91 | 1.55 | **act** | 10 | 9 | 0 | +9 | 0.004 | helped | YES |
| math500 | llama-3.1-8b-instruct | 3-1 | 4/4 | 1.96 | 65.00 | forbid | 24 | 2 | 15 | -13 | 0.002 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 2-1-1 | 4/4 | 1.96 | 2.22 | forbid | 63 | 8 | 21 | -13 | 0.024 | hurt | YES |
| math500 | llama-3.1-8b-instruct | 2-2 | 4/4 | 1.96 | 0.50 | **act** | 11 | 0 | 4 | -4 | 0.125 | hurt | NO |
| math500 | llama-3.1-8b-instruct | 1-1-1-1 | 4/4 | 1.96 | 1.22 | **act** | 59 | 6 | 6 | +0 | 1.000 | tie | - |
| math500 | llama-3.1-8b-instruct | ragged | 4/4 | 1.96 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| math500 | gemma-3-12b-it | 3-1 | 2/4 | 5.22 | 65.00 | forbid | 14 | 6 | 5 | +1 | 1.000 | helped | NO |
| math500 | gemma-3-12b-it | 2-1-1 | 2/4 | 5.22 | 2.22 | **act** | 51 | 20 | 7 | +13 | 0.019 | helped | YES |
| math500 | gemma-3-12b-it | 2-2 | 2/4 | 5.22 | 0.50 | **act** | 14 | 8 | 2 | +6 | 0.109 | helped | YES |
| math500 | gemma-3-12b-it | 1-1-1-1 | 2/4 | 5.22 | 1.22 | **act** | 65 | 20 | 3 | +17 | 0.000 | helped | YES |
| math500 | gemma-3-12b-it | ragged | 2/4 | 5.22 | inf | `undef` | 4 | 3 | 0 | +3 | 0.250 | helped | - |
| math500 | mistral-small-3.2-24b-instruct | 3-1 | 2/4 | 3.41 | 65.00 | forbid | 21 | 6 | 9 | -3 | 0.607 | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-1-1 | 2/4 | 3.41 | 2.22 | **act** | 55 | 20 | 10 | +10 | 0.099 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-2 | 2/4 | 3.41 | 0.50 | **act** | 14 | 5 | 5 | +0 | 1.000 | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 1-1-1-1 | 2/4 | 3.41 | 1.22 | **act** | 90 | 19 | 3 | +16 | 0.001 | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | ragged | 2/4 | 3.41 | inf | `undef` | 3 | 2 | 0 | +2 | 0.500 | helped | - |
| math500 | gemma-3-27b-it | 3-1 | 2/4 | 5.71 | 65.00 | forbid | 13 | 6 | 3 | +3 | 0.508 | helped | NO |
| math500 | gemma-3-27b-it | 2-1-1 | 2/4 | 5.71 | 2.22 | **act** | 51 | 26 | 6 | +20 | 0.001 | helped | YES |
| math500 | gemma-3-27b-it | 2-2 | 2/4 | 5.71 | 0.50 | **act** | 12 | 6 | 3 | +3 | 0.508 | helped | YES |
| math500 | gemma-3-27b-it | 1-1-1-1 | 2/4 | 5.71 | 1.22 | **act** | 74 | 25 | 1 | +24 | 0.000 | helped | YES |
| math500 | gemma-3-27b-it | ragged | 2/4 | 5.71 | inf | `undef` | 3 | 2 | 0 | +2 | 0.500 | helped | - |
| math500 | qwen3-14b | 3-1 | 1/4 | 27.12 | 65.00 | forbid | 9 | 6 | 1 | +5 | 0.125 | helped | NO |
| math500 | qwen3-14b | 2-1-1 | 1/4 | 27.12 | 2.22 | **act** | 39 | 28 | 3 | +25 | 0.000 | helped | YES |
| math500 | qwen3-14b | 2-2 | 1/4 | 27.12 | 0.50 | **act** | 9 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | qwen3-14b | 1-1-1-1 | 1/4 | 27.12 | 1.22 | **act** | 38 | 30 | 0 | +30 | 0.000 | helped | YES |
| math500 | qwen3-14b | ragged | 1/4 | 27.12 | inf | `undef` | 3 | 3 | 0 | +3 | 0.250 | helped | - |
| math500 | gpt-oss-20b | 3-1 | 1/4 | 43.30 | 65.00 | forbid | 9 | 6 | 3 | +3 | 0.508 | helped | NO |
| math500 | gpt-oss-20b | 2-1-1 | 1/4 | 43.30 | 2.22 | **act** | 33 | 29 | 0 | +29 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | 2-2 | 1/4 | 43.30 | 0.50 | **act** | 10 | 7 | 1 | +6 | 0.070 | helped | YES |
| math500 | gpt-oss-20b | 1-1-1-1 | 1/4 | 43.30 | 1.22 | **act** | 41 | 34 | 0 | +34 | 0.000 | helped | YES |
| math500 | gpt-oss-20b | ragged | 1/4 | 43.30 | inf | `undef` | 2 | 2 | 0 | +2 | 0.500 | helped | - |
| math500 | gpt-oss-120b | 3-1 | 1/4 | 50.51 | 65.00 | forbid | 7 | 6 | 1 | +5 | 0.125 | helped | NO |
| math500 | gpt-oss-120b | 2-1-1 | 1/4 | 50.51 | 2.22 | **act** | 34 | 29 | 0 | +29 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | 2-2 | 1/4 | 50.51 | 0.50 | **act** | 8 | 8 | 0 | +8 | 0.008 | helped | YES |
| math500 | gpt-oss-120b | 1-1-1-1 | 1/4 | 50.51 | 1.22 | **act** | 35 | 32 | 0 | +32 | 0.000 | helped | YES |
| math500 | gpt-oss-120b | ragged | 1/4 | 50.51 | inf | `undef` | 1 | 1 | 0 | +1 | 1.000 | helped | - |
| jeebench | llama-3.1-8b-instruct | 3-1 | 4/4 | 1.66 | 3.19 | forbid | 22 | 4 | 6 | -2 | 0.754 | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 2-1-1 | 4/4 | 1.66 | 1.55 | **act** | 70 | 8 | 20 | -12 | 0.036 | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 2-2 | 4/4 | 1.66 | 1.00 | **act** | 5 | 1 | 1 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | 1-1-1-1 | 4/4 | 1.66 | 1.55 | **act** | 31 | 2 | 2 | +0 | 1.000 | tie | - |
| jeebench | llama-3.1-8b-instruct | ragged | 4/4 | 1.66 | 1.11 | **act** | 13 | 4 | 1 | +3 | 0.375 | helped | YES |
| jeebench | gemma-3-12b-it | 3-1 | 3/4 | 1.65 | 3.19 | forbid | 22 | 8 | 5 | +3 | 0.581 | helped | NO |
| jeebench | gemma-3-12b-it | 2-1-1 | 3/4 | 1.65 | 1.55 | **act** | 78 | 14 | 18 | -4 | 0.597 | hurt | NO |
| jeebench | gemma-3-12b-it | 2-2 | 3/4 | 1.65 | 1.00 | **act** | 11 | 5 | 0 | +5 | 0.062 | helped | YES |
| jeebench | gemma-3-12b-it | 1-1-1-1 | 3/4 | 1.65 | 1.55 | **act** | 52 | 7 | 3 | +4 | 0.344 | helped | YES |
| jeebench | gemma-3-12b-it | ragged | 3/4 | 1.65 | 1.11 | **act** | 22 | 4 | 4 | +0 | 1.000 | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 3-1 | 3/4 | 1.79 | 3.19 | forbid | 25 | 5 | 8 | -3 | 0.581 | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 2-1-1 | 3/4 | 1.79 | 1.55 | **act** | 81 | 16 | 22 | -6 | 0.418 | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-2 | 3/4 | 1.79 | 1.00 | **act** | 15 | 6 | 5 | +1 | 1.000 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 1-1-1-1 | 3/4 | 1.79 | 1.55 | **act** | 70 | 9 | 4 | +5 | 0.267 | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | ragged | 3/4 | 1.79 | 1.11 | **act** | 25 | 5 | 3 | +2 | 0.727 | helped | YES |
| jeebench | gemma-3-27b-it | 3-1 | 2/4 | 1.42 | 3.19 | forbid | 23 | 5 | 8 | -3 | 0.581 | hurt | YES |
| jeebench | gemma-3-27b-it | 2-1-1 | 2/4 | 1.42 | 1.55 | forbid | 78 | 12 | 19 | -7 | 0.281 | hurt | YES |
| jeebench | gemma-3-27b-it | 2-2 | 2/4 | 1.42 | 1.00 | **act** | 15 | 6 | 3 | +3 | 0.508 | helped | YES |
| jeebench | gemma-3-27b-it | 1-1-1-1 | 2/4 | 1.42 | 1.55 | forbid | 76 | 12 | 3 | +9 | 0.035 | helped | NO |
| jeebench | gemma-3-27b-it | ragged | 2/4 | 1.42 | 1.11 | **act** | 24 | 5 | 3 | +2 | 0.727 | helped | YES |
| jeebench | qwen3-14b | 3-1 | 1/4 | 7.19 | 3.19 | **act** | 15 | 9 | 2 | +7 | 0.065 | helped | YES |
| jeebench | qwen3-14b | 2-1-1 | 1/4 | 7.19 | 1.55 | **act** | 40 | 19 | 5 | +14 | 0.007 | helped | YES |
| jeebench | qwen3-14b | 2-2 | 1/4 | 7.19 | 1.00 | **act** | 16 | 13 | 1 | +12 | 0.002 | helped | YES |
| jeebench | qwen3-14b | 1-1-1-1 | 1/4 | 7.19 | 1.55 | **act** | 26 | 14 | 0 | +14 | 0.000 | helped | YES |
| jeebench | qwen3-14b | ragged | 1/4 | 7.19 | 1.11 | **act** | 10 | 5 | 2 | +3 | 0.453 | helped | YES |
| jeebench | gpt-oss-20b | 3-1 | 1/4 | 28.13 | 3.19 | **act** | 7 | 7 | 0 | +7 | 0.016 | helped | YES |
| jeebench | gpt-oss-20b | 2-1-1 | 1/4 | 28.13 | 1.55 | **act** | 22 | 21 | 0 | +21 | 0.000 | helped | YES |
| jeebench | gpt-oss-20b | 2-2 | 1/4 | 28.13 | 1.00 | **act** | 13 | 11 | 0 | +11 | 0.001 | helped | YES |
| jeebench | gpt-oss-20b | 1-1-1-1 | 1/4 | 28.13 | 1.55 | **act** | 20 | 19 | 1 | +18 | 0.000 | helped | YES |
| jeebench | gpt-oss-20b | ragged | 1/4 | 28.13 | 1.11 | **act** | 5 | 4 | 0 | +4 | 0.125 | helped | YES |
| jeebench | gpt-oss-120b | 3-1 | 1/4 | 144.45 | 3.19 | **act** | 9 | 9 | 0 | +9 | 0.004 | helped | YES |
| jeebench | gpt-oss-120b | 2-1-1 | 1/4 | 144.45 | 1.55 | **act** | 20 | 20 | 0 | +20 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | 2-2 | 1/4 | 144.45 | 1.00 | **act** | 11 | 10 | 0 | +10 | 0.002 | helped | YES |
| jeebench | gpt-oss-120b | 1-1-1-1 | 1/4 | 144.45 | 1.55 | **act** | 22 | 22 | 0 | +22 | 0.000 | helped | YES |
| jeebench | gpt-oss-120b | ragged | 1/4 | 144.45 | 1.11 | **act** | 3 | 3 | 0 | +3 | 0.250 | helped | YES |

## 4. Joint crosstab: scope against licence

Buckets by how many solvers are in scope and what Eq. (2) said, with what the overturns
then did. `undef` buckets are excluded.

| C1 in scope | C2 | buckets | helped | hurt | tie | total net |
|---|---|---|---|---|---|---|
| 4/4 | act | 7 | 2 | 2 | 3 | -12 |
| 4/4 | forbid | 6 | 1 | 5 | 0 | -54 |
| 3/4 | act | 10 | 7 | 2 | 1 | +19 |
| 3/4 | forbid | 4 | 2 | 2 | 0 | +5 |
| 2/4 | act | 17 | 16 | 0 | 1 | +155 |
| 2/4 | forbid | 8 | 3 | 5 | 0 | -8 |
| 1/4 | act | 30 | 30 | 0 | 0 | +438 |
| 1/4 | forbid | 5 | 5 | 0 | 0 | +17 |
| 0/4 | act | 3 | 3 | 0 | 0 | +31 |
| 0/4 | forbid | 1 | 1 | 0 | 0 | +4 |

## 5. The C1 detail behind `x/4`

`vote` = checker solves below maj@4 (the weak-checker rescue), `cross` = between maj@4
and pass@4, `out` = at or above pass@4.

| benchmark | checker | checker solves | gemma-3-4b-it (maj@4 / pass@4) | mistral-nemo (maj@4 / pass@4) | granite-4.2-8b (maj@4 / pass@4) | phi-4 (maj@4 / pass@4) | x/4 |
|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 74.0% | vote (88.9 / 93.2) | vote (83.6 / 93.4) | vote (95.2 / 96.7) | vote (95.7 / 97.0) | 4/4 |
| gsm8k | gemma-3-12b-it | 93.2% | out (88.9 / 93.2) | cross (83.6 / 93.4) | vote (95.2 / 96.7) | vote (95.7 / 97.0) | 3/4 |
| gsm8k | mistral-small-3.2-24b-instruct | 94.4% | out (88.9 / 93.2) | out (83.6 / 93.4) | vote (95.2 / 96.7) | vote (95.7 / 97.0) | 2/4 |
| gsm8k | gemma-3-27b-it | 96.0% | out (88.9 / 93.2) | out (83.6 / 93.4) | cross (95.2 / 96.7) | cross (95.7 / 97.0) | 2/4 |
| gsm8k | qwen3-14b | 96.7% | out (88.9 / 93.2) | out (83.6 / 93.4) | out (95.2 / 96.7) | cross (95.7 / 97.0) | 1/4 |
| gsm8k | gpt-oss-20b | 96.7% | out (88.9 / 93.2) | out (83.6 / 93.4) | out (95.2 / 96.7) | cross (95.7 / 97.0) | 1/4 |
| gsm8k | gpt-oss-120b | 98.0% | out (88.9 / 93.2) | out (83.6 / 93.4) | out (95.2 / 96.7) | out (95.7 / 97.0) | 0/4 |
| math500 | llama-3.1-8b-instruct | 38.1% | vote (68.0 / 77.3) | vote (45.7 / 60.2) | vote (98.4 / 98.8) | vote (84.8 / 89.8) | 4/4 |
| math500 | gemma-3-12b-it | 81.8% | out (68.0 / 77.3) | out (45.7 / 60.2) | vote (98.4 / 98.8) | vote (84.8 / 89.8) | 2/4 |
| math500 | mistral-small-3.2-24b-instruct | 77.3% | out (68.0 / 77.3) | out (45.7 / 60.2) | vote (98.4 / 98.8) | vote (84.8 / 89.8) | 2/4 |
| math500 | gemma-3-27b-it | 88.9% | out (68.0 / 77.3) | out (45.7 / 60.2) | vote (98.4 / 98.8) | cross (84.8 / 89.8) | 2/4 |
| math500 | qwen3-14b | 95.5% | out (68.0 / 77.3) | out (45.7 / 60.2) | vote (98.4 / 98.8) | out (84.8 / 89.8) | 1/4 |
| math500 | gpt-oss-20b | 95.3% | out (68.0 / 77.3) | out (45.7 / 60.2) | vote (98.4 / 98.8) | out (84.8 / 89.8) | 1/4 |
| math500 | gpt-oss-120b | 94.1% | out (68.0 / 77.3) | out (45.7 / 60.2) | vote (98.4 / 98.8) | out (84.8 / 89.8) | 1/4 |
| jeebench | llama-3.1-8b-instruct | 9.6% | vote (31.6 / 50.5) | vote (16.3 / 33.2) | vote (92.5 / 96.6) | vote (53.1 / 72.8) | 4/4 |
| jeebench | gemma-3-12b-it | 43.8% | cross (31.6 / 50.5) | out (16.3 / 33.2) | vote (92.5 / 96.6) | vote (53.1 / 72.8) | 3/4 |
| jeebench | mistral-small-3.2-24b-instruct | 47.4% | cross (31.6 / 50.5) | out (16.3 / 33.2) | vote (92.5 / 96.6) | vote (53.1 / 72.8) | 3/4 |
| jeebench | gemma-3-27b-it | 59.8% | out (31.6 / 50.5) | out (16.3 / 33.2) | vote (92.5 / 96.6) | cross (53.1 / 72.8) | 2/4 |
| jeebench | qwen3-14b | 87.3% | out (31.6 / 50.5) | out (16.3 / 33.2) | vote (92.5 / 96.6) | out (53.1 / 72.8) | 1/4 |
| jeebench | gpt-oss-20b | 94.8% | out (31.6 / 50.5) | out (16.3 / 33.2) | cross (92.5 / 96.6) | out (53.1 / 72.8) | 1/4 |
| jeebench | gpt-oss-120b | 89.1% | out (31.6 / 50.5) | out (16.3 / 33.2) | vote (92.5 / 96.6) | out (53.1 / 72.8) | 1/4 |
