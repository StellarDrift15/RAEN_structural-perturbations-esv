Does the threshold law PREDICT, or only describe?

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

**Sample budget k = 4. Bar estimator: `none`**  (the pre-registered primary fit)

## Per-bucket prediction (fit on dev pairs, scored on test pairs)

`L(dev)` is one Lambda per cell, fitted on dev pairs. `bar(dev)` is the split-conditioned
bar, also dev-fitted. The prediction is the sign of Eq. (2). The outcome is the net effect
of judge-select's actual overturns on TEST pairs in that bucket. `undef` marks a bucket whose
dev half held no correct challenger in that split, leaving the bar undefined: no prediction is
made and the bucket is excluded from every accuracy figure below.

| benchmark | checker | split | L(dev) | bar(dev) | PREDICTED | test overturns | fixes | breaks | net | outcome | hit? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 3-1 | 1.21 | 99.00 | forbid | 26 | 2 | 23 | -21 (p=0.000) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 2-1-1 | 1.21 | 5.18 | forbid | 23 | 5 | 12 | -7 (p=0.143) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 2-2 | 1.21 | 0.16 | **act** | 5 | 3 | 2 | +1 (p=1.000) | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 1-1-1-1 | 1.21 | 1.55 | forbid | 6 | 2 | 0 | +2 (p=0.500) | helped | NO |
| gsm8k | gemma-3-12b-it | 3-1 | 3.79 | 99.00 | forbid | 14 | 4 | 8 | -4 (p=0.388) | hurt | YES |
| gsm8k | gemma-3-12b-it | 2-1-1 | 3.79 | 5.18 | forbid | 17 | 11 | 2 | +9 (p=0.022) | helped | NO |
| gsm8k | gemma-3-12b-it | 2-2 | 3.79 | 0.16 | **act** | 10 | 8 | 1 | +7 (p=0.039) | helped | YES |
| gsm8k | gemma-3-12b-it | 1-1-1-1 | 3.79 | 1.55 | **act** | 13 | 7 | 2 | +5 (p=0.180) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 3-1 | 5.30 | 99.00 | forbid | 9 | 2 | 7 | -5 (p=0.180) | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-1-1 | 5.30 | 5.18 | **act** | 19 | 10 | 7 | +3 (p=0.629) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2 | 5.30 | 0.16 | **act** | 8 | 5 | 0 | +5 (p=0.062) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 1-1-1-1 | 5.30 | 1.55 | **act** | 10 | 6 | 0 | +6 (p=0.031) | helped | YES |
| gsm8k | gemma-3-27b-it | 3-1 | 6.18 | 99.00 | forbid | 10 | 2 | 5 | -3 (p=0.453) | hurt | YES |
| gsm8k | gemma-3-27b-it | 2-1-1 | 6.18 | 5.18 | **act** | 13 | 11 | 1 | +10 (p=0.006) | helped | YES |
| gsm8k | gemma-3-27b-it | 2-2 | 6.18 | 0.16 | **act** | 10 | 9 | 0 | +9 (p=0.004) | helped | YES |
| gsm8k | gemma-3-27b-it | 1-1-1-1 | 6.18 | 1.55 | **act** | 9 | 8 | 0 | +8 (p=0.008) | helped | YES |
| gsm8k | qwen3-14b | 3-1 | 12.89 | 99.00 | forbid | 8 | 5 | 3 | +2 (p=0.727) | helped | NO |
| gsm8k | qwen3-14b | 2-1-1 | 12.89 | 5.18 | **act** | 15 | 14 | 0 | +14 (p=0.000) | helped | YES |
| gsm8k | qwen3-14b | 2-2 | 12.89 | 0.16 | **act** | 9 | 8 | 0 | +8 (p=0.008) | helped | YES |
| gsm8k | qwen3-14b | 1-1-1-1 | 12.89 | 1.55 | **act** | 9 | 9 | 0 | +9 (p=0.004) | helped | YES |
| gsm8k | gpt-oss-20b | 3-1 | 13.77 | 99.00 | forbid | 8 | 5 | 3 | +2 (p=0.727) | helped | NO |
| gsm8k | gpt-oss-20b | 2-1-1 | 13.77 | 5.18 | **act** | 15 | 14 | 1 | +13 (p=0.001) | helped | YES |
| gsm8k | gpt-oss-20b | 2-2 | 13.77 | 0.16 | **act** | 10 | 9 | 0 | +9 (p=0.004) | helped | YES |
| gsm8k | gpt-oss-20b | 1-1-1-1 | 13.77 | 1.55 | **act** | 9 | 9 | 0 | +9 (p=0.004) | helped | YES |
| gsm8k | gpt-oss-120b | 3-1 | 23.92 | 59.50 | forbid | 14 | 10 | 4 | +6 (p=0.180) | helped | NO |
| gsm8k | gpt-oss-120b | 2-1-1 | 23.92 | 5.14 | **act** | 17 | 17 | 0 | +17 (p=0.000) | helped | YES |
| gsm8k | gpt-oss-120b | 2-2 | 23.92 | 0.08 | **act** | 15 | 13 | 1 | +12 (p=0.002) | helped | YES |
| gsm8k | gpt-oss-120b | 1-1-1-1 | 23.92 | 1.54 | **act** | 10 | 9 | 0 | +9 (p=0.004) | helped | YES |
| math500 | llama-3.1-8b-instruct | 3-1 | 1.96 | 65.00 | forbid | 24 | 2 | 15 | -13 (p=0.002) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 2-1-1 | 1.96 | 2.22 | forbid | 63 | 8 | 21 | -13 (p=0.024) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 2-2 | 1.96 | 0.50 | **act** | 11 | 0 | 4 | -4 (p=0.125) | hurt | NO |
| math500 | llama-3.1-8b-instruct | 1-1-1-1 | 1.96 | 1.22 | **act** | 59 | 6 | 6 | +0 (p=1.000) | tie | - |
| math500 | llama-3.1-8b-instruct | ragged | 1.96 | inf | `undef` | 1 | 1 | 0 | +1 (p=1.000) | helped | - |
| math500 | gemma-3-12b-it | 3-1 | 5.22 | 65.00 | forbid | 14 | 6 | 5 | +1 (p=1.000) | helped | NO |
| math500 | gemma-3-12b-it | 2-1-1 | 5.22 | 2.22 | **act** | 51 | 20 | 7 | +13 (p=0.019) | helped | YES |
| math500 | gemma-3-12b-it | 2-2 | 5.22 | 0.50 | **act** | 14 | 8 | 2 | +6 (p=0.109) | helped | YES |
| math500 | gemma-3-12b-it | 1-1-1-1 | 5.22 | 1.22 | **act** | 65 | 20 | 3 | +17 (p=0.000) | helped | YES |
| math500 | gemma-3-12b-it | ragged | 5.22 | inf | `undef` | 4 | 3 | 0 | +3 (p=0.250) | helped | - |
| math500 | mistral-small-3.2-24b-instruct | 3-1 | 3.41 | 65.00 | forbid | 21 | 6 | 9 | -3 (p=0.607) | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-1-1 | 3.41 | 2.22 | **act** | 55 | 20 | 10 | +10 (p=0.099) | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-2 | 3.41 | 0.50 | **act** | 14 | 5 | 5 | +0 (p=1.000) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 1-1-1-1 | 3.41 | 1.22 | **act** | 90 | 19 | 3 | +16 (p=0.001) | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | ragged | 3.41 | inf | `undef` | 3 | 2 | 0 | +2 (p=0.500) | helped | - |
| math500 | gemma-3-27b-it | 3-1 | 5.71 | 65.00 | forbid | 13 | 6 | 3 | +3 (p=0.508) | helped | NO |
| math500 | gemma-3-27b-it | 2-1-1 | 5.71 | 2.22 | **act** | 51 | 26 | 6 | +20 (p=0.001) | helped | YES |
| math500 | gemma-3-27b-it | 2-2 | 5.71 | 0.50 | **act** | 12 | 6 | 3 | +3 (p=0.508) | helped | YES |
| math500 | gemma-3-27b-it | 1-1-1-1 | 5.71 | 1.22 | **act** | 74 | 25 | 1 | +24 (p=0.000) | helped | YES |
| math500 | gemma-3-27b-it | ragged | 5.71 | inf | `undef` | 3 | 2 | 0 | +2 (p=0.500) | helped | - |
| math500 | qwen3-14b | 3-1 | 27.12 | 65.00 | forbid | 9 | 6 | 1 | +5 (p=0.125) | helped | NO |
| math500 | qwen3-14b | 2-1-1 | 27.12 | 2.22 | **act** | 39 | 28 | 3 | +25 (p=0.000) | helped | YES |
| math500 | qwen3-14b | 2-2 | 27.12 | 0.50 | **act** | 9 | 8 | 0 | +8 (p=0.008) | helped | YES |
| math500 | qwen3-14b | 1-1-1-1 | 27.12 | 1.22 | **act** | 38 | 30 | 0 | +30 (p=0.000) | helped | YES |
| math500 | qwen3-14b | ragged | 27.12 | inf | `undef` | 3 | 3 | 0 | +3 (p=0.250) | helped | - |
| math500 | gpt-oss-20b | 3-1 | 43.30 | 65.00 | forbid | 9 | 6 | 3 | +3 (p=0.508) | helped | NO |
| math500 | gpt-oss-20b | 2-1-1 | 43.30 | 2.22 | **act** | 33 | 29 | 0 | +29 (p=0.000) | helped | YES |
| math500 | gpt-oss-20b | 2-2 | 43.30 | 0.50 | **act** | 10 | 7 | 1 | +6 (p=0.070) | helped | YES |
| math500 | gpt-oss-20b | 1-1-1-1 | 43.30 | 1.22 | **act** | 41 | 34 | 0 | +34 (p=0.000) | helped | YES |
| math500 | gpt-oss-20b | ragged | 43.30 | inf | `undef` | 2 | 2 | 0 | +2 (p=0.500) | helped | - |
| math500 | gpt-oss-120b | 3-1 | 50.51 | 65.00 | forbid | 7 | 6 | 1 | +5 (p=0.125) | helped | NO |
| math500 | gpt-oss-120b | 2-1-1 | 50.51 | 2.22 | **act** | 34 | 29 | 0 | +29 (p=0.000) | helped | YES |
| math500 | gpt-oss-120b | 2-2 | 50.51 | 0.50 | **act** | 8 | 8 | 0 | +8 (p=0.008) | helped | YES |
| math500 | gpt-oss-120b | 1-1-1-1 | 50.51 | 1.22 | **act** | 35 | 32 | 0 | +32 (p=0.000) | helped | YES |
| math500 | gpt-oss-120b | ragged | 50.51 | inf | `undef` | 1 | 1 | 0 | +1 (p=1.000) | helped | - |
| jeebench | llama-3.1-8b-instruct | 3-1 | 1.66 | 3.19 | forbid | 22 | 4 | 6 | -2 (p=0.754) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 2-1-1 | 1.66 | 1.55 | **act** | 70 | 8 | 20 | -12 (p=0.036) | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 2-2 | 1.66 | 1.00 | **act** | 5 | 1 | 1 | +0 (p=1.000) | tie | - |
| jeebench | llama-3.1-8b-instruct | 1-1-1-1 | 1.66 | 1.55 | **act** | 31 | 2 | 2 | +0 (p=1.000) | tie | - |
| jeebench | llama-3.1-8b-instruct | ragged | 1.66 | 1.11 | **act** | 13 | 4 | 1 | +3 (p=0.375) | helped | YES |
| jeebench | gemma-3-12b-it | 3-1 | 1.65 | 3.19 | forbid | 22 | 8 | 5 | +3 (p=0.581) | helped | NO |
| jeebench | gemma-3-12b-it | 2-1-1 | 1.65 | 1.55 | **act** | 78 | 14 | 18 | -4 (p=0.597) | hurt | NO |
| jeebench | gemma-3-12b-it | 2-2 | 1.65 | 1.00 | **act** | 11 | 5 | 0 | +5 (p=0.062) | helped | YES |
| jeebench | gemma-3-12b-it | 1-1-1-1 | 1.65 | 1.55 | **act** | 52 | 7 | 3 | +4 (p=0.344) | helped | YES |
| jeebench | gemma-3-12b-it | ragged | 1.65 | 1.11 | **act** | 22 | 4 | 4 | +0 (p=1.000) | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 3-1 | 1.79 | 3.19 | forbid | 25 | 5 | 8 | -3 (p=0.581) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 2-1-1 | 1.79 | 1.55 | **act** | 81 | 16 | 22 | -6 (p=0.418) | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-2 | 1.79 | 1.00 | **act** | 15 | 6 | 5 | +1 (p=1.000) | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 1-1-1-1 | 1.79 | 1.55 | **act** | 70 | 9 | 4 | +5 (p=0.267) | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | ragged | 1.79 | 1.11 | **act** | 25 | 5 | 3 | +2 (p=0.727) | helped | YES |
| jeebench | gemma-3-27b-it | 3-1 | 1.42 | 3.19 | forbid | 23 | 5 | 8 | -3 (p=0.581) | hurt | YES |
| jeebench | gemma-3-27b-it | 2-1-1 | 1.42 | 1.55 | forbid | 78 | 12 | 19 | -7 (p=0.281) | hurt | YES |
| jeebench | gemma-3-27b-it | 2-2 | 1.42 | 1.00 | **act** | 15 | 6 | 3 | +3 (p=0.508) | helped | YES |
| jeebench | gemma-3-27b-it | 1-1-1-1 | 1.42 | 1.55 | forbid | 76 | 12 | 3 | +9 (p=0.035) | helped | NO |
| jeebench | gemma-3-27b-it | ragged | 1.42 | 1.11 | **act** | 24 | 5 | 3 | +2 (p=0.727) | helped | YES |
| jeebench | qwen3-14b | 3-1 | 7.19 | 3.19 | **act** | 15 | 9 | 2 | +7 (p=0.065) | helped | YES |
| jeebench | qwen3-14b | 2-1-1 | 7.19 | 1.55 | **act** | 40 | 19 | 5 | +14 (p=0.007) | helped | YES |
| jeebench | qwen3-14b | 2-2 | 7.19 | 1.00 | **act** | 16 | 13 | 1 | +12 (p=0.002) | helped | YES |
| jeebench | qwen3-14b | 1-1-1-1 | 7.19 | 1.55 | **act** | 26 | 14 | 0 | +14 (p=0.000) | helped | YES |
| jeebench | qwen3-14b | ragged | 7.19 | 1.11 | **act** | 10 | 5 | 2 | +3 (p=0.453) | helped | YES |
| jeebench | gpt-oss-20b | 3-1 | 28.13 | 3.19 | **act** | 7 | 7 | 0 | +7 (p=0.016) | helped | YES |
| jeebench | gpt-oss-20b | 2-1-1 | 28.13 | 1.55 | **act** | 22 | 21 | 0 | +21 (p=0.000) | helped | YES |
| jeebench | gpt-oss-20b | 2-2 | 28.13 | 1.00 | **act** | 13 | 11 | 0 | +11 (p=0.001) | helped | YES |
| jeebench | gpt-oss-20b | 1-1-1-1 | 28.13 | 1.55 | **act** | 20 | 19 | 1 | +18 (p=0.000) | helped | YES |
| jeebench | gpt-oss-20b | ragged | 28.13 | 1.11 | **act** | 5 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | gpt-oss-120b | 3-1 | 144.45 | 3.19 | **act** | 9 | 9 | 0 | +9 (p=0.004) | helped | YES |
| jeebench | gpt-oss-120b | 2-1-1 | 144.45 | 1.55 | **act** | 20 | 20 | 0 | +20 (p=0.000) | helped | YES |
| jeebench | gpt-oss-120b | 2-2 | 144.45 | 1.00 | **act** | 11 | 10 | 0 | +10 (p=0.002) | helped | YES |
| jeebench | gpt-oss-120b | 1-1-1-1 | 144.45 | 1.55 | **act** | 22 | 22 | 0 | +22 (p=0.000) | helped | YES |
| jeebench | gpt-oss-120b | ragged | 144.45 | 1.11 | **act** | 3 | 3 | 0 | +3 (p=0.250) | helped | YES |

**Per-bucket sign accuracy: 70/86 = 81%**

7 further buckets had an undefined bar and are excluded; 5 were exact ties.

| subset | all | predicted act | predicted forbid |
|---|---|---|---|
| every scored bucket | 70/86 = 81% | 58/62 = 94% | 12/24 = 50% |
| outcome significant (p<0.05) | 41/44 = 93% | 38/39 = 97% | 3/5 = 60% |
| outcome not significant | 29/42 = 69% | 20/23 = 87% | 9/19 = 47% |

The second row is the number a practitioner can act on: it drops every bucket whose own
outcome is indistinguishable from zero, so the rule is neither rewarded nor punished for
guessing the sign of noise.

### Is this better than guessing?

A one-sided binomial test against coin-flipping gives p = 1.60e-09, but it treats
buckets as independent, which they are not: buckets in one cell share a Lambda, and
buckets across cells share source problems. It is reported only because it is the number
a reader expects to see, and it is anti-conservative. The interval below is the one to
quote.

**Cluster bootstrap, 5,000 resamples of the 455 held-out source problems (gsm8k 138, jeebench 133, math500 184), seed 2026.**

| quantity | point | 95% interval | full range |
|---|---|---|---|
| sign accuracy, every scored bucket | 70/86 = 81% | [74%, 86%] | 69%-92% |
| precision when the rule licenses | 58/62 = 94% | [85%, 95%] | 81%-98% |
| precision when it licenses and the outcome is significant | 38/39 = 97% | [97%, 97%] | 95%-100% |

Where the 95% interval collapses onto a single value the statistic is simply coarse:
the licensed-and-significant buckets carry nets from +6 to +34, so resampling the pairs
underneath them almost never flips a sign, and the great majority of resamples return
the identical count. The full range shows that spread.

A bucket whose resampled net lands on zero is dropped from that resample, exactly
as a tie is dropped from the point estimate, so the denominator varies slightly
between resamples. Resampling is at the source problem, so both the P/P' pairing and
the sharing of pairs across checkers are carried into the interval.

### Safety margin: act only when L > m x bar

| m | licensed buckets | helped | hurt | precision |
|---|---|---|---|---|
| 1.00 | 62 | 58 | 4 | 93.5% |
| 1.10 | 58 | 56 | 2 | 96.6% |
| 1.25 | 55 | 54 | 1 | 98.2% |
| 1.50 | 52 | 51 | 1 | 98.1% |
| 2.00 | 48 | 47 | 1 | 97.9% |
| 3.00 | 41 | 40 | 1 | 97.6% |

The margin is reported as a sweep, not fitted. No value of m drives the harmful count to
zero, so the paper must not claim the rule never licenses a harmful overturn.

### Misses, by cause

| benchmark | checker | split | predicted | L/bar | net | p |
|---|---|---|---|---|---|---|
| gsm8k | gemma-3-12b-it | 2-1-1 | forbid | 0.73x | +9 | 0.022 |
| jeebench | gemma-3-27b-it | 1-1-1-1 | forbid | 0.92x | +9 | 0.035 |
| jeebench | llama-3.1-8b-instruct | 2-1-1 | act | 1.07x | -12 | 0.036 |
| math500 | llama-3.1-8b-instruct | 2-2 | act | 3.91x | -4 | 0.125 |
| math500 | qwen3-14b | 3-1 | forbid | 0.42x | +5 | 0.125 |
| math500 | gpt-oss-120b | 3-1 | forbid | 0.78x | +5 | 0.125 |
| gsm8k | gpt-oss-120b | 3-1 | forbid | 0.40x | +6 | 0.180 |
| jeebench | mistral-small-3.2-24b-instruct | 2-1-1 | act | 1.16x | -6 | 0.418 |
| gsm8k | llama-3.1-8b-instruct | 1-1-1-1 | forbid | 0.78x | +2 | 0.500 |
| math500 | gemma-3-27b-it | 3-1 | forbid | 0.09x | +3 | 0.508 |
| math500 | gpt-oss-20b | 3-1 | forbid | 0.67x | +3 | 0.508 |
| jeebench | gemma-3-12b-it | 3-1 | forbid | 0.52x | +3 | 0.581 |
| jeebench | gemma-3-12b-it | 2-1-1 | act | 1.07x | -4 | 0.597 |
| gsm8k | qwen3-14b | 3-1 | forbid | 0.13x | +2 | 0.727 |
| gsm8k | gpt-oss-20b | 3-1 | forbid | 0.14x | +2 | 0.727 |
| math500 | gemma-3-12b-it | 3-1 | forbid | 0.08x | +1 | 1.000 |

Within 2x of the threshold: 15/24 = 62%. Beyond it: 55/62 = 89%. The rule is reliable away from its own boundary and unreliable at it, which is what two noisily estimated quantities being compared should do.

## Per-cell prediction: will CVS beat majority voting on test pairs?

Predicted YES where the dev-fitted gate licenses at least one vote split that actually
occurs. Outcome is frozen-mode CVS vs CoT maj@4 on test pairs only.

| benchmark | checker | L(dev) | PREDICTED | CVS | maj@4 | delta | McNemar p | hit? |
|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 1.21 | **YES** | 87.1% | 87.0% | +0.2 | 1.000 | YES |
| gsm8k | gemma-3-12b-it | 3.79 | **YES** | 89.1% | 87.0% | +2.2 | 0.008 | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 5.30 | **YES** | 89.5% | 87.0% | +2.5 | 0.013 | YES |
| gsm8k | gemma-3-27b-it | 6.18 | **YES** | 91.8% | 87.0% | +4.9 | 0.000 | YES |
| gsm8k | qwen3-14b | 12.89 | **YES** | 92.6% | 87.0% | +5.6 | 0.000 | YES |
| gsm8k | gpt-oss-20b | 13.77 | **YES** | 92.6% | 87.0% | +5.6 | 0.000 | YES |
| gsm8k | gpt-oss-120b | 23.92 | **YES** | 92.4% | 87.8% | +4.6 | 0.000 | YES |
| math500 | llama-3.1-8b-instruct | 1.96 | **YES** | 55.2% | 55.7% | -0.5 | 0.454 | NO |
| math500 | gemma-3-12b-it | 5.22 | **YES** | 60.6% | 55.7% | +4.9 | 0.000 | YES |
| math500 | mistral-small-3.2-24b-instruct | 3.41 | **YES** | 59.2% | 55.7% | +3.5 | 0.001 | YES |
| math500 | gemma-3-27b-it | 5.71 | **YES** | 62.1% | 55.7% | +6.4 | 0.000 | YES |
| math500 | qwen3-14b | 27.12 | **YES** | 64.3% | 55.7% | +8.6 | 0.000 | YES |
| math500 | gpt-oss-20b | 43.30 | **YES** | 65.1% | 55.7% | +9.4 | 0.000 | YES |
| math500 | gpt-oss-120b | 50.51 | **YES** | 65.1% | 55.7% | +9.4 | 0.000 | YES |
| jeebench | llama-3.1-8b-instruct | 1.66 | **YES** | 23.7% | 25.4% | -1.7 | 0.200 | NO |
| jeebench | gemma-3-12b-it | 1.65 | **YES** | 26.3% | 25.4% | +0.9 | 0.590 | YES |
| jeebench | mistral-small-3.2-24b-instruct | 1.79 | **YES** | 25.8% | 25.4% | +0.4 | 0.905 | YES |
| jeebench | gemma-3-27b-it | 1.42 | **YES** | 26.3% | 25.4% | +0.9 | 0.332 | YES |
| jeebench | qwen3-14b | 7.19 | **YES** | 34.8% | 25.4% | +9.4 | 0.000 | YES |
| jeebench | gpt-oss-20b | 28.13 | **YES** | 36.8% | 25.4% | +11.5 | 0.000 | YES |
| jeebench | gpt-oss-120b | 144.45 | **YES** | 37.4% | 25.4% | +12.0 | 0.000 | YES |

**Per-cell sign accuracy: 19/21**

This table is degenerate by construction: the gate licenses at least one occurring split in
every cell, so it predicts YES everywhere and cannot discriminate. It is kept only to show
that, and the per-bucket table above is the real test.
