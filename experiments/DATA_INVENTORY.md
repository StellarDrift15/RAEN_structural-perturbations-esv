# Data inventory — end-to-end completeness audit

Audited 2026-12-16 against everything in `experiments/results/`. All counts read from disk.

## Verdict

The 42-cell primary grid (3 benchmarks x 7 checkers x 2 solvers) is **complete**. Every baseline arm,
the checker-alone arm, and the cost inputs
are present for all three benchmarks. No large re-runs are needed.

## The primary grid

Solver pool (fixed): `google/gemma-3-4b-it`, `mistralai/mistral-nemo`.
Checker ladder (7): llama-3.1-8b, gemma-3-12b, mistral-small-3.2-24b, gemma-3-27b,
qwen3-14b, gpt-oss-20b, gpt-oss-120b.

| benchmark | instances/solver | pairs | gate-open (4b / nemo) | cells | status |
|---|---|---|---|---|---|
| jeebench | 386 | 193 | 324 / 370 | 14/14 | complete |
| gsm8k    | 396 | 198 |  70 / 168 | 14/14 | complete (top-up applied) |
| math500  | 488 | 244 | 210 / 391 | 14/14 | complete (top-up applied) |

Every in-grid cell carries `esv3`, `judge_select` and `usc`. Gate-open instances all have a
stored verifier call, so CVS is derivable offline for all 42 cells.

## Arms present

| arm | coverage | source |
|---|---|---|
| direct (DQA), k=4 | 2 solvers x 3 benchmarks | `records.json` |
| CoT, k=4 (-> maj@4, pass@4) | 2 solvers x 3 benchmarks | `records.json` |
| USC | all 42 cells | `esv3_records.*.json` |
| ESV v3 (strict SOUND) | all 42 cells | `esv3_records.*.json` |
| judge-select | all 42 cells | `esv3_records.*.json` |
| CVS | derived offline, all 42 cells | `audit_eq2.py` |
| checker-alone k=1 | 7 checkers x 3 benchmarks (21/21) | `checker_alone.json` |
| self-check (verifier = solver) | 2 solvers x 3 benchmarks | `esv3_records.json` |

Perturbation strata are balanced on all three benchmarks (original/perturbed x
preserving/breaking, ~equal quarters), so the per-stratum analysis has full coverage.

## Call and token budget already spent (in-grid only)

| stage | calls | total tokens |
|---|---|---|
| solver generation (4 CoT + 4 DQA) | 20,320 | 16.6M |
| ESV v3 verification | 10,731 | 64.6M |
| judge-select | 10,731 | 40.5M |
| checker-alone | 8,890 | 21.7M |
| **total** | **50,672** | **143.4M** |

`usage` is populated on every stored call, so the per-instance cost table is derivable
from disk with no new runs.

## Open items

1. ~~MATH-500 `mistral-nemo` x `gemma-3-12b-it`, 2 instances~~ **CLOSED 2026-12-16**: `30_perturbed` and `55_perturbed` topped up (4 calls). All 42 cells now at full n; 10,731 ESV + 10,731 judge-select calls, matching 1,533 gate-open x 7 checkers exactly.

2. **`meta-llama/llama-3.3-70b-instruct` (ladder slot 7) was never run.** The ladder has 7
   rungs spanning Lambda 1.5 to 333 and is monotone without it. Optional.
3. **Self-check has no `judge_select` arm**, so there is no Lambda(judge selection) and no CVS
   for the self-check condition. Low priority: the workshop paper already published the
   Lambda-approximately-1 rung for the ESV verdict (1.6 on GSM8K, 1.3 on MATH-500, both below
   every bar), so filling this adds one appendix row rather than a new finding. ~1,533 calls.
   Note that the self-check files are the sole source of the USC baseline (`usc.call` is
   populated only where `verifier_model` is null; every cross-check file marks USC `skipped`),
   so they already matter to the grid even without judge-select.
4. **`verifier_reasoning` is not recorded in `esv3_records` metadata.** Checker-alone does
   record it and is correct throughout (`default` for non-reasoning checkers, `medium` for
   gpt-oss). Stored `usage` has no reasoning-token field, so the verification runs' setting
   cannot be confirmed from disk. Provenance gap only; fix by recording the flag going forward.
5. **127 of 26,880 verifier calls (0.47%) are truncated/partial**, concentrated on
   llama-3.1-8b (34 on one JEEBench cell). Handled conservatively by the decision rule.
   Report as a limitation rather than re-run.
6. Three GSM8K and several other cells recorded `provider_sort: price` instead of
   `throughput`. Affects wall-clock only, not results.

## Parse-status note on solver samples

`records.json` sample statuses include `partial` / `missing_fields` / `truncated`. These are
parser outcomes on stored responses, not API failures, and they are part of the data:
gemma-3-4b on MATH-500 has 132/1,952 partial DQA samples and 130/1,952 partial CoT samples.
mistral-nemo is essentially clean (1 partial across all three benchmarks).
