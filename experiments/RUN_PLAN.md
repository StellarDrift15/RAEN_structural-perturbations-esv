# ICML run plan — CVS / threshold law

Fixed design. Do not change mid-campaign; every cell must stay comparable.

- **Solver pool (fixed, revised 2026-12-21):** `google/gemma-3-4b-it`, `mistralai/mistral-nemo`,
  `ibm-granite/granite-4.2-8b`, `microsoft/phi-4` (`common.SOLVER_MODELS`, the default for every runner).
- **Sample budget: k = 8** (`common.NUM_SAMPLES`; `--k` / `ESV_K` on every runner and report). Seeds 0-3 of
  every existing record are reused unchanged and only seeds 4-7 are drawn, so maj@4 / pass@4 remain
  computable from the same records and are reported as a reference row.
- **Candidate source:** CoT only (`run_esv3.py` reads the first k of `samples["cot"]`). DQA is a reference row.
- **Primary baseline:** CoT maj@8. **Secondary comparator:** checker-alone k=1. **Oracle:** pass@8.
- **Grid:** 8 checkers x 3 benchmarks = 24 cells.
- **k = 4 results are kept, never overwritten.** Verification files at k=4 keep their names
  (`verification/<solver>/<checker>.json`); k=8 writes `<checker>.k8.json` beside them. Every analysis
  script reads k=8 by default and the old records with `--k 4`.
- **Vote buckets at k=8** (`common.vote_bucket`, by the majority's share of the votes; k=4 reproduces
  3-1 / 2-1-1 / 2-2+1-1-1-1): strong = top >= 6/8; moderate = top 4-5/8 with a unique top; weak = top <= 3/8
  or a tied top (4-4). The bar stays conditioned on the exact split (21 gate-open patterns at k=8) unless
  `--bar-mode votes`; thin splits will leave more bars undefined than at k=4.

## Status (2026-12-22): every phase run at k = 8

| phase | result |
|---|---|
| 0 generation | Done. 4 solvers x 8 DQA + 8 CoT samples on all 3 benchmarks. Seeds 0-3 of gemma / nemo unchanged. |
| A checker-alone k = 1 | Done. llama-3.3-70b added; the other 7 checkers were already run (they do not depend on the pool). |
| B / C verification | Done. ESV v3 + judge-select for all 8 checkers, plus self-verification (ESV + USC), 3 benchmarks. |
| Solver cross-checks | Done. Each pool solver checks the other three (ESV + judge-select), 3 benchmarks. |
| D checker-alone maj@8 | Done for all 8 checkers x 3 benchmarks (`checker_alone.s8.json`). |
| E reports | Done at k = 8 (`*.k8.md`); k = 4 reports regenerated from the unchanged k = 4 records. |

Known gaps (structural, not retryable): phi-4's 16,383-token input limit. Self-verification on jeebench is
378/386; phi-4 checking gemma is 383/386 (jeebench) and 486/488 (math500).

**Go/no-go outcome (Phase B):** Lambda is not monotone in size. It tracks reasoning: every non-reasoning
checker sits at Lambda(SOUND) 1.5-2.0 on jeebench (llama-3.3-70b 2.0 vs llama-3.1-8b 1.5), while the reasoning
checkers climb (qwen3-14b 5.6, gpt-oss-20b 16.7, gpt-oss-120b 37.8). The "expected L" column below was a prior
guess; the measured values are in `results/audit/all3.<checker>.k8.md`. CVS >= CoT maj@8 in all 24
checker x benchmark cells, with the gain growing in Lambda (up to +16.5 points: gpt-oss-120b on jeebench).

**Fixes made during the campaign:**
- Checker-alone resume discarded every instance holding a sample retried at 2x the token cap (call_stage's
  truncation retry), re-buying all k samples on each resume. Samples at up to 2x now count as the same config.
- `--samples k` writes `checker_alone.s<k>.json`, so maj@8 can never overwrite the k = 1 baseline.
- k = 8 reports: undefined McNemar p (only wrong -> wrong overturns) and zero bars on thin splits.
- Slow reasoning-style models need more workers, not a different provider: qwen3-14b ran at 32 workers and
  granite-4.2-8b as a checker at 64, with no 429s (both are latency-bound: ~60-70 s per call).

**Cost:** about $157 billed at OpenRouter for this campaign, of which the solver cross-checks were ~$10.4
(provider sort `throughput` bills ~1.5x the list prices in `cost_table.py`).

**Solver cross-checks:** granite-4.2-8b is a strong checker even with reasoning off (Lambda(judge) 44 / 100 / 17
on jeebench / math500 / gsm8k; CVS +14.7 / +9.1 / +1.6 over the other three solvers' maj@8). gemma, nemo and
phi-4 sit at Lambda 1.5-6.7 with gains of -0.1 to +1.7; mistral-nemo on jeebench is the one cell where CVS
trails maj@8 (-0.1).

## Two config landmines

1. **`--verifier-reasoning` defaults to `medium`**, which sends `reasoning={"effort":"medium"}`.
   `common.reasoning_setting` notes `default` is *required for non-reasoning models*.
   Pass `--verifier-reasoning default` for every checker except `openai/gpt-oss-*`.
2. **Checker-alone must use the same reasoning setting as that checker's verification run**,
   or the C1 comparison is between two different configurations.

## Context requirement

Measured ESV-stage prompts reach **23,958 tokens** (JEEBench / MATH-500).
Any checker needs >= 32k context. This is why `microsoft/phi-4` (16k) is excluded *as a checker*; as a solver
its prompt is a single problem, so 16k is enough.

Note (2026-12-21): `usage.prompt_tokens` is summed over retry attempts, so 23,958 is an upper bound, not one
prompt. Each candidate's reasoning is clipped to 6,000 chars (`method_prompts.CONTEXT_CHAR_LIMIT`), so even
8 distinct candidates at k=8 is ~48k chars (~12-16k tokens) plus the problem: still inside 32k.

## The checker ladder

| # | slug | size | ctx | $/M in | $/M out | reasoning flag | expected L |
|---|---|---|---|---|---|---|---|
| 1 | `meta-llama/llama-3.1-8b-instruct` | 8B | 131k | 0.05 | 0.08 | `default` | ~1.5 |
| 2 | `google/gemma-3-12b-it` | 12B | 131k | 0.05 | 0.15 | `default` | ~2 |
| 3 | `qwen/qwen3-14b` | 14B | 41k | 0.12 | 0.24 | `default` | ~3 |
| 4 | `mistralai/mistral-small-3.2-24b-instruct` | 24B | 131k | 0.075 | 0.20 | `default` | ~6 |
| 5 | `google/gemma-3-27b-it` | 27B | 131k | 0.08 | 0.16 | `default` | ~8 |
| 6 | `openai/gpt-oss-20b` | 20B | 131k | 0.03 | 0.13 | `medium` | ~15 |
| 7 | `meta-llama/llama-3.3-70b-instruct` | 70B | 131k | 0.59 | 0.79 | `default` | ~25 |
| 8 | `openai/gpt-oss-120b` | 120B | 131k | 0.09 | 0.36 | `medium` | 26-333 |

Slots 3-6 are the paper.

**Dropped models and why:**
- `qwen/qwen-2.5-7b-instruct` - delisted from OpenRouter.
- `microsoft/phi-4` - 16k context against a measured 24k max prompt.
- `meta-llama/llama-3.2-3b-instruct` - **one endpoint only** (Parasail), permanently
  429-ing from its shared pool. Provider routing cannot help a single-provider model.
  Replaced by `llama-3.1-8b-instruct`, which has 4 independent providers and is cheaper.

**Provider redundancy (checked, non-4bit endpoints):** llama-3.1-8b 4, gemma-3-12b 3,
qwen3-14b 3, mistral-small-3.2-24b 4, gemma-3-27b 5, gpt-oss-20b 11, llama-3.3-70b 7,
gpt-oss-120b 20. Re-check before adding any model: most small models on OpenRouter now
have zero or one endpoint.

## Provider routing

`common.provider_prefs` defaults to `{"sort": "price"}` and the cheapest pools 429 heavily
(a 3B checker spent 73% of calls in backoff). Export `JEE_PROVIDER_SORT=throughput` for the
whole campaign. The 4-bit quantization guard still applies, so output quality is unaffected.
Each record file now stores `provider_sort` in its metadata.

## Gate-open counts (k=4, two-solver pool; SUPERSEDED - recompute after Phase 0)

At k=8 the gate opens more often (8 samples agree less often than 4) and the pool has four solvers, so
every count below grows. Recompute from the k=8 records before budgeting Phase B.

| benchmark | instances | gate-open | verification calls per checker |
|---|---|---|---|
| gsm8k | 792 | 238 (30.1%) | 476 |
| math500 | 976 | 601 (61.6%) | 1,202 |
| jeebench | 772 | 694 (89.9%) | 1,388 |
| **total** | 2,540 | 1,533 | **3,066** |

Plus 1,270 checker-alone calls (396 + 488 + 386).

---

# Phase 0 - generation: k=8 for the whole pool

~61k calls, about $4 at list prices (from stored token usage): the two new solvers draw 8 DQA + 8 CoT
samples per instance, the two existing ones draw only seeds 4-7. Granite runs with reasoning off
(`common.SOLVER_REASONING`). Both new solvers are single-provider on OpenRouter (Granite: CoreWeave,
Phi-4: DeepInfra), so a 429 cannot be routed around: use few workers.

Smoke-test first, then each benchmark (resumes / tops up automatically):

    python experiments/run/run_methods.py --benchmark jeebench --limit-pairs 2
    python experiments/run/run_methods.py --benchmark jeebench
    python experiments/run/run_methods.py --benchmark math500
    python experiments/run/run_methods.py --benchmark gsm8k

Check Granite and Phi-4 reply readability (`answer_readable`) on the smoke test before the full run.

---

# Phase A - cheap triage: checker-alone on JEEBench first

386 calls per checker. Run this BEFORE any verification. It places each checker on the
capability ladder for ~$0.10 and tells you immediately whether C1 can hold:
**C1 holds only if the checker's solve accuracy < the pool's JEEBench pass@8.**
Pool pass@4 on JEEBench (k=4 reference): gemma-3-4b 50.5%, mistral-nemo 33.2%. pass@8 will be higher;
read it from `python experiments/analysis/c1_map.py` after Phase 0.

Smoke-test one checker first:

    python experiments/run/run_checker_alone.py --benchmark jeebench \
      --checker meta-llama/llama-3.1-8b-instruct --reasoning default --limit-pairs 2

Then the full 386 for each:

    python experiments/run/run_checker_alone.py --benchmark jeebench --checker meta-llama/llama-3.1-8b-instruct        --reasoning default
    python experiments/run/run_checker_alone.py --benchmark jeebench --checker google/gemma-3-12b-it                   --reasoning default
    python experiments/run/run_checker_alone.py --benchmark jeebench --checker qwen/qwen3-14b                          --reasoning default
    python experiments/run/run_checker_alone.py --benchmark jeebench --checker mistralai/mistral-small-3.2-24b-instruct --reasoning default
    python experiments/run/run_checker_alone.py --benchmark jeebench --checker google/gemma-3-27b-it                   --reasoning default
    python experiments/run/run_checker_alone.py --benchmark jeebench --checker openai/gpt-oss-20b                      --reasoning medium
    python experiments/run/run_checker_alone.py --benchmark jeebench --checker meta-llama/llama-3.3-70b-instruct       --reasoning default

**Stop and read the results before Phase B.**

---

# Phase B - verification on JEEBench (the decisive benchmark)

Highest gate rate (89.9%), largest weak-vote bucket (24-33%), lowest bars, and the only
benchmark where both conditions already hold. Most information per call.

Smoke-test one checker first:

    python experiments/run/run_esv3.py --benchmark jeebench --judge-select \
      \
      --verifier-model google/gemma-3-27b-it --verifier-reasoning default --limit-pairs 2

Then each checker (call count: recompute after Phase 0). `--models` defaults to the four-solver pool.
Run slots 3-6 FIRST - they are the crossover band:

    python experiments/run/run_esv3.py --benchmark jeebench --judge-select --verifier-model qwen/qwen3-14b                           --verifier-reasoning default
    python experiments/run/run_esv3.py --benchmark jeebench --judge-select --verifier-model mistralai/mistral-small-3.2-24b-instruct --verifier-reasoning default
    python experiments/run/run_esv3.py --benchmark jeebench --judge-select --verifier-model google/gemma-3-27b-it                    --verifier-reasoning default
    python experiments/run/run_esv3.py --benchmark jeebench --judge-select --verifier-model openai/gpt-oss-20b                        --verifier-reasoning medium
    python experiments/run/run_esv3.py --benchmark jeebench --judge-select --verifier-model google/gemma-3-12b-it                     --verifier-reasoning default
    python experiments/run/run_esv3.py --benchmark jeebench --judge-select --verifier-model meta-llama/llama-3.1-8b-instruct          --verifier-reasoning default
    python experiments/run/run_esv3.py --benchmark jeebench --judge-select --verifier-model meta-llama/llama-3.3-70b-instruct         --verifier-reasoning default

After each, check where it landed:

    python experiments/analysis/audit_eq2.py --benchmarks jeebench --checker <slug-tail>

**GO/NO-GO GATE:** if slots 3-6 do not produce Lambda values spread across roughly 3-20,
the monotonicity claim is dead and Phases C-E are not worth running. Stop and rethink.

---

# Phase C - extend to math500 and gsm8k

Only after Phase B shows a populated Lambda ladder. Same commands, swap `--benchmark`.
math500 = 1,202 calls per checker, gsm8k = 476.

Also the remaining checker-alone runs:

    python experiments/run/run_checker_alone.py --benchmark math500 --checker <slug> --reasoning <flag>
    python experiments/run/run_checker_alone.py --benchmark gsm8k   --checker <slug> --reasoning <flag>

---

# Phase D - contingency: checker-alone maj@8

Only for checkers whose k=1 accuracy lands within ~10 points of the pool's pass@8,
where C1 is marginal and the k=1 vs maj@8 choice decides whether the cell counts.

    python experiments/run/run_checker_alone.py --benchmark <b> --checker <slug> --samples 8 --reasoning <flag>

---

# Phase E - k=4 vs k=8 comparison (no new calls)

k=8 is now the main design, so the old Phase E is folded into Phase 0. The k=4 verification records
are kept, so every report can be run at both budgets (`--k 4` / `--k 8`). At k=4 there are 4 gate-open
vote splits; at k=8 there are 21, so the bar becomes a near-continuum and the threshold law a curve.

---

# Known risks

- `qwen/qwen3-14b` has 41k context against a 24k max prompt. Watch for truncation.
- Small checkers may not emit parseable verdicts. llama-3.2-3b truncated 8 of its first 51
  calls at the 8000-token cap. Check `answer_readable` and `evidence_config == "unreadable"`
  rates before trusting any small-checker cell.
- gpt-oss reasoning tokens inflate output cost several-fold over the nominal rate.
- ~~Absolute `frozen_dataset` path in metadata~~ - fixed: runners write `common.dataset_ref()`.
- Granite 4.2 8B and Phi-4 are single-provider. Phi-4's endpoint caps completions at 14,745 tokens
  (16k context); MATH-500's doubled retry cap (12,000) plus the prompt still fits.
