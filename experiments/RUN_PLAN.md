# ICML run plan — CVS / threshold law

Fixed design. Do not change mid-campaign; every cell must stay comparable.

- **Solver pool (fixed):** `google/gemma-3-4b-it`, `mistralai/mistral-nemo`
  CoT and DQA at k=4 already complete for both on all three benchmarks. **No generation needed.**
- **Candidate source:** CoT only (`run_esv3.py` reads `samples["cot"]`). DQA is a reference row.
- **Primary baseline:** CoT maj@4. **Secondary comparator:** checker-alone k=1. **Oracle:** pass@4.
- **Grid:** 8 checkers x 3 benchmarks = 24 cells.

## Two config landmines

1. **`--verifier-reasoning` defaults to `medium`**, which sends `reasoning={"effort":"medium"}`.
   `common.reasoning_setting` notes `default` is *required for non-reasoning models*.
   Pass `--verifier-reasoning default` for every checker except `openai/gpt-oss-*`.
2. **Checker-alone must use the same reasoning setting as that checker's verification run**,
   or the C1 comparison is between two different configurations.

## Context requirement

Measured ESV-stage prompts reach **23,958 tokens** (JEEBench / MATH-500).
Any checker needs >= 32k context. This is why `microsoft/phi-4` (16k) is excluded.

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
| 8 | `openai/gpt-oss-120b` **DONE** | 120B | 131k | 0.09 | 0.36 | `medium` | 26-333 |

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

## Gate-open counts for this pool (exact, from disk)

| benchmark | instances | gate-open | verification calls per checker |
|---|---|---|---|
| gsm8k | 792 | 238 (30.1%) | 476 |
| math500 | 976 | 601 (61.6%) | 1,202 |
| jeebench | 772 | 694 (89.9%) | 1,388 |
| **total** | 2,540 | 1,533 | **3,066** |

Plus 1,270 checker-alone calls (396 + 488 + 386).

---

# Phase A - cheap triage: checker-alone on JEEBench first

386 calls per checker. Run this BEFORE any verification. It places each checker on the
capability ladder for ~$0.10 and tells you immediately whether C1 can hold:
**C1 holds only if the checker's solve accuracy < the pool's JEEBench pass@4.**
Pool pass@4 on JEEBench: gemma-3-4b 50.5%, mistral-nemo 33.2%.

Smoke-test one checker first:

    python experiments/run_checker_alone.py --benchmark jeebench \
      --checker meta-llama/llama-3.1-8b-instruct --reasoning default --limit-pairs 2

Then the full 386 for each:

    python experiments/run_checker_alone.py --benchmark jeebench --checker meta-llama/llama-3.1-8b-instruct        --reasoning default
    python experiments/run_checker_alone.py --benchmark jeebench --checker google/gemma-3-12b-it                   --reasoning default
    python experiments/run_checker_alone.py --benchmark jeebench --checker qwen/qwen3-14b                          --reasoning default
    python experiments/run_checker_alone.py --benchmark jeebench --checker mistralai/mistral-small-3.2-24b-instruct --reasoning default
    python experiments/run_checker_alone.py --benchmark jeebench --checker google/gemma-3-27b-it                   --reasoning default
    python experiments/run_checker_alone.py --benchmark jeebench --checker openai/gpt-oss-20b                      --reasoning medium
    python experiments/run_checker_alone.py --benchmark jeebench --checker meta-llama/llama-3.3-70b-instruct       --reasoning default

**Stop and read the results before Phase B.**

---

# Phase B - verification on JEEBench (the decisive benchmark)

Highest gate rate (89.9%), largest weak-vote bucket (24-33%), lowest bars, and the only
benchmark where both conditions already hold. Most information per call.

Smoke-test one checker first:

    python experiments/run_esv3.py --benchmark jeebench --judge-select \
      --models google/gemma-3-4b-it mistralai/mistral-nemo \
      --verifier-model google/gemma-3-27b-it --verifier-reasoning default --limit-pairs 2

Then each checker (1,388 calls each). Run slots 3-6 FIRST - they are the crossover band:

    python experiments/run_esv3.py --benchmark jeebench --judge-select --models google/gemma-3-4b-it mistralai/mistral-nemo --verifier-model qwen/qwen3-14b                           --verifier-reasoning default
    python experiments/run_esv3.py --benchmark jeebench --judge-select --models google/gemma-3-4b-it mistralai/mistral-nemo --verifier-model mistralai/mistral-small-3.2-24b-instruct --verifier-reasoning default
    python experiments/run_esv3.py --benchmark jeebench --judge-select --models google/gemma-3-4b-it mistralai/mistral-nemo --verifier-model google/gemma-3-27b-it                    --verifier-reasoning default
    python experiments/run_esv3.py --benchmark jeebench --judge-select --models google/gemma-3-4b-it mistralai/mistral-nemo --verifier-model openai/gpt-oss-20b                        --verifier-reasoning medium
    python experiments/run_esv3.py --benchmark jeebench --judge-select --models google/gemma-3-4b-it mistralai/mistral-nemo --verifier-model google/gemma-3-12b-it                     --verifier-reasoning default
    python experiments/run_esv3.py --benchmark jeebench --judge-select --models google/gemma-3-4b-it mistralai/mistral-nemo --verifier-model meta-llama/llama-3.1-8b-instruct          --verifier-reasoning default
    python experiments/run_esv3.py --benchmark jeebench --judge-select --models google/gemma-3-4b-it mistralai/mistral-nemo --verifier-model meta-llama/llama-3.3-70b-instruct         --verifier-reasoning default

After each, check where it landed:

    python experiments/audit_eq2.py --benchmarks jeebench --checker <slug-tail>

**GO/NO-GO GATE:** if slots 3-6 do not produce Lambda values spread across roughly 3-20,
the monotonicity claim is dead and Phases C-E are not worth running. Stop and rethink.

---

# Phase C - extend to math500 and gsm8k

Only after Phase B shows a populated Lambda ladder. Same commands, swap `--benchmark`.
math500 = 1,202 calls per checker, gsm8k = 476.

Also the remaining checker-alone runs:

    python experiments/run_checker_alone.py --benchmark math500 --checker <slug> --reasoning <flag>
    python experiments/run_checker_alone.py --benchmark gsm8k   --checker <slug> --reasoning <flag>

---

# Phase D - contingency: checker-alone maj@4

Only for checkers whose k=1 accuracy lands within ~10 points of the pool's pass@4,
where C1 is marginal and the k=1 vs maj@4 choice decides whether the cell counts.

    python experiments/run_checker_alone.py --benchmark <b> --checker <slug> --samples 4 --reasoning <flag>

---

# Phase E - k=8 scaling study (JEEBench only, 2-3 checkers)

**Blocked:** `run_methods.py:145` iterates `range(NUM_SAMPLES)` while reused records keep
their 4-element lists from line 115, so raising `NUM_SAMPLES` to 8 throws `IndexError` on
every existing instance. Needs a one-line pad in the reuse branch that keeps seeds 0-3 and
draws only 4-7. Do not start this phase until that fix is in.

Purpose: at k=4 there are 5 vote-split patterns; at k=8 there are 22, so the bar becomes a
near-continuum and the threshold law becomes a curve with a measurable crossover.

Cost: 3,088 generation calls (4 extra CoT samples x 2 solvers x 386) + ~1,470 verification
calls per checker.

---

# Known risks

- `qwen/qwen3-14b` has 41k context against a 24k max prompt. Watch for truncation.
- Small checkers may not emit parseable verdicts. llama-3.2-3b truncated 8 of its first 51
  calls at the 8000-token cap. Check `answer_readable` and `evidence_config == "unreadable"`
  rates before trusting any small-checker cell.
- gpt-oss reasoning tokens inflate output cost several-fold over the nominal rate.
- `run_methods.py` and `run_esv3.py` write `"frozen_dataset": str(common.FROZEN_DATASET)`,
  an absolute filesystem path, into metadata. Fix before any run that writes new records.
