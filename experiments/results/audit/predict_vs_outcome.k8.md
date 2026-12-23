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

**Sample budget k = 8. Bar estimator: `none`**  (the pre-registered primary fit)

## Per-bucket prediction (fit on dev pairs, scored on test pairs)

`L(dev)` is one Lambda per cell, fitted on dev pairs. `bar(dev)` is the split-conditioned
bar, also dev-fitted. The prediction is the sign of Eq. (2). The outcome is the net effect
of judge-select's actual overturns on TEST pairs in that bucket. `undef` marks a bucket whose
dev half held no correct challenger in that split, leaving the bar undefined: no prediction is
made and the bucket is excluded from every accuracy figure below.

| benchmark | checker | split | L(dev) | bar(dev) | PREDICTED | test overturns | fixes | breaks | net | outcome | hit? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 7-1 | 2.48 | 92.00 | forbid | 22 | 3 | 19 | -16 (p=0.001) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 6-2 | 2.48 | 81.00 | forbid | 8 | 2 | 6 | -4 (p=0.289) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 6-1-1 | 2.48 | 69.00 | forbid | 15 | 1 | 14 | -13 (p=0.001) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 5-3 | 2.48 | 1.88 | **act** | 9 | 2 | 7 | -5 (p=0.180) | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 5-1-1-1 | 2.48 | 33.00 | forbid | 3 | 0 | 2 | -2 (p=0.500) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 4-3-1 | 2.48 | 1.56 | **act** | 7 | 1 | 5 | -4 (p=0.219) | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 4-2-1-1 | 2.48 | 9.75 | forbid | 3 | 2 | 1 | +1 (p=1.000) | helped | NO |
| gsm8k | llama-3.1-8b-instruct | 4-1-1-1-1 | 2.48 | 0.00 | **act** | 4 | 2 | 1 | +1 (p=1.000) | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 4-4 | 2.48 | 0.17 | **act** | 4 | 1 | 2 | -1 (p=1.000) | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 3-3-1-1 | 2.48 | 0.00 | **act** | 2 | 0 | 1 | -1 (p=1.000) | hurt | NO |
| gsm8k | llama-3.1-8b-instruct | 3-2-2-1 | 2.48 | inf | `undef` | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | llama-3.1-8b-instruct | 3-2-1-1-1 | 2.48 | 5.50 | forbid | 7 | 1 | 5 | -4 (p=0.219) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 2.48 | 45.33 | forbid | 1 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | llama-3.1-8b-instruct | 2-2-2-1-1 | 2.48 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 2.48 | 0.00 | **act** | 3 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 2.48 | 3.40 | forbid | 4 | 0 | 1 | -1 (p=1.000) | hurt | YES |
| gsm8k | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 2.48 | 0.00 | **act** | 1 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | gemma-3-12b-it | 7-1 | 5.86 | 92.00 | forbid | 17 | 4 | 13 | -9 (p=0.049) | hurt | YES |
| gsm8k | gemma-3-12b-it | 6-2 | 5.86 | 81.00 | forbid | 12 | 3 | 8 | -5 (p=0.227) | hurt | YES |
| gsm8k | gemma-3-12b-it | 6-1-1 | 5.86 | 69.00 | forbid | 6 | 0 | 4 | -4 (p=0.125) | hurt | YES |
| gsm8k | gemma-3-12b-it | 5-3 | 5.86 | 1.88 | **act** | 6 | 3 | 3 | +0 (p=1.000) | tie | - |
| gsm8k | gemma-3-12b-it | 5-1-1-1 | 5.86 | 33.00 | forbid | 1 | 1 | 0 | +1 (p=1.000) | helped | NO |
| gsm8k | gemma-3-12b-it | 4-3-1 | 5.86 | 1.56 | **act** | 5 | 2 | 3 | -1 (p=1.000) | hurt | NO |
| gsm8k | gemma-3-12b-it | 4-2-1-1 | 5.86 | 9.75 | forbid | 3 | 2 | 1 | +1 (p=1.000) | helped | NO |
| gsm8k | gemma-3-12b-it | 4-1-1-1-1 | 5.86 | 0.00 | **act** | 2 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gemma-3-12b-it | 4-4 | 5.86 | 0.17 | **act** | 5 | 1 | 3 | -2 (p=0.625) | hurt | NO |
| gsm8k | gemma-3-12b-it | 3-2-2-1 | 5.86 | inf | `undef` | 3 | 1 | 2 | -1 (p=1.000) | hurt | - |
| gsm8k | gemma-3-12b-it | 3-2-1-1-1 | 5.86 | 5.50 | **act** | 4 | 0 | 3 | -3 (p=0.250) | hurt | NO |
| gsm8k | gemma-3-12b-it | 2-2-2-1-1 | 5.86 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gemma-3-12b-it | 2-2-1-1-1-1 | 5.86 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gemma-3-12b-it | 2-1-1-1-1-1-1 | 5.86 | 3.40 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 5.86 | 0.00 | **act** | 2 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 7-1 | 6.13 | 92.00 | forbid | 11 | 4 | 7 | -3 (p=0.549) | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 6-2 | 6.13 | 81.00 | forbid | 9 | 2 | 6 | -4 (p=0.289) | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 6-1-1 | 6.13 | 69.00 | forbid | 6 | 1 | 4 | -3 (p=0.375) | hurt | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 5-3 | 6.13 | 1.88 | **act** | 8 | 2 | 6 | -4 (p=0.289) | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 5-1-1-1 | 6.13 | 33.00 | forbid | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 4-3-1 | 6.13 | 1.56 | **act** | 3 | 2 | 1 | +1 (p=1.000) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 4-2-1-1 | 6.13 | 9.75 | forbid | 2 | 2 | 0 | +2 (p=0.500) | helped | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 6.13 | 0.00 | **act** | 3 | 2 | 1 | +1 (p=1.000) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 4-4 | 6.13 | 0.17 | **act** | 3 | 0 | 2 | -2 (p=0.500) | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 3-2-2-1 | 6.13 | inf | `undef` | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 6.13 | 5.50 | **act** | 4 | 1 | 2 | -1 (p=1.000) | hurt | NO |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 6.13 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 6.13 | 0.00 | **act** | 2 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 6.13 | 3.40 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 6.13 | 0.00 | **act** | 2 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | gemma-3-27b-it | 7-1 | 5.55 | 92.00 | forbid | 5 | 3 | 2 | +1 (p=1.000) | helped | NO |
| gsm8k | gemma-3-27b-it | 6-2 | 5.55 | 81.00 | forbid | 8 | 2 | 5 | -3 (p=0.453) | hurt | YES |
| gsm8k | gemma-3-27b-it | 6-1-1 | 5.55 | 69.00 | forbid | 3 | 0 | 2 | -2 (p=0.500) | hurt | YES |
| gsm8k | gemma-3-27b-it | 5-3 | 5.55 | 1.88 | **act** | 5 | 2 | 3 | -1 (p=1.000) | hurt | NO |
| gsm8k | gemma-3-27b-it | 5-1-1-1 | 5.55 | 33.00 | forbid | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | gemma-3-27b-it | 4-3-1 | 5.55 | 1.56 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gemma-3-27b-it | 4-2-1-1 | 5.55 | 9.75 | forbid | 2 | 2 | 0 | +2 (p=0.500) | helped | NO |
| gsm8k | gemma-3-27b-it | 4-1-1-1-1 | 5.55 | 0.00 | **act** | 3 | 2 | 1 | +1 (p=1.000) | helped | YES |
| gsm8k | gemma-3-27b-it | 4-4 | 5.55 | 0.17 | **act** | 3 | 1 | 2 | -1 (p=1.000) | hurt | NO |
| gsm8k | gemma-3-27b-it | 3-2-2-1 | 5.55 | inf | `undef` | 1 | 1 | 0 | +1 (p=1.000) | helped | - |
| gsm8k | gemma-3-27b-it | 3-2-1-1-1 | 5.55 | 5.50 | **act** | 4 | 0 | 3 | -3 (p=0.250) | hurt | NO |
| gsm8k | gemma-3-27b-it | 2-2-2-1-1 | 5.55 | 0.00 | **act** | 1 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | gemma-3-27b-it | 2-2-1-1-1-1 | 5.55 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gemma-3-27b-it | 2-1-1-1-1-1-1 | 5.55 | 3.40 | **act** | 2 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 5.55 | 0.00 | **act** | 2 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | qwen3-14b | 7-1 | 12.57 | 92.00 | forbid | 6 | 4 | 2 | +2 (p=0.688) | helped | NO |
| gsm8k | qwen3-14b | 6-2 | 12.57 | 81.00 | forbid | 6 | 4 | 2 | +2 (p=0.688) | helped | NO |
| gsm8k | qwen3-14b | 6-1-1 | 12.57 | 69.00 | forbid | 1 | 0 | 1 | -1 (p=1.000) | hurt | YES |
| gsm8k | qwen3-14b | 5-3 | 12.57 | 1.88 | **act** | 6 | 3 | 3 | +0 (p=1.000) | tie | - |
| gsm8k | qwen3-14b | 5-1-1-1 | 12.57 | 33.00 | forbid | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | qwen3-14b | 4-3-1 | 12.57 | 1.56 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | qwen3-14b | 4-2-1-1 | 12.57 | 9.75 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | qwen3-14b | 4-1-1-1-1 | 12.57 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | qwen3-14b | 4-4 | 12.57 | 0.17 | **act** | 4 | 1 | 3 | -2 (p=0.625) | hurt | NO |
| gsm8k | qwen3-14b | 3-3-1-1 | 12.57 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | qwen3-14b | 3-2-2-1 | 12.57 | inf | `undef` | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | qwen3-14b | 3-2-1-1-1 | 12.57 | 5.50 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | qwen3-14b | 2-2-2-1-1 | 12.57 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | qwen3-14b | 2-2-1-1-1-1 | 12.57 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | qwen3-14b | 2-1-1-1-1-1-1 | 12.57 | 3.40 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | qwen3-14b | 1-1-1-1-1-1-1-1 | 12.57 | 0.00 | **act** | 1 | 0 | 0 | +0 (p=-) | tie | - |
| gsm8k | gpt-oss-20b | 7-1 | 15.30 | 92.00 | forbid | 6 | 3 | 3 | +0 (p=1.000) | tie | - |
| gsm8k | gpt-oss-20b | 6-2 | 15.30 | 81.00 | forbid | 9 | 4 | 5 | -1 (p=1.000) | hurt | YES |
| gsm8k | gpt-oss-20b | 6-1-1 | 15.30 | 69.00 | forbid | 1 | 0 | 1 | -1 (p=1.000) | hurt | YES |
| gsm8k | gpt-oss-20b | 5-3 | 15.30 | 1.88 | **act** | 5 | 3 | 2 | +1 (p=1.000) | helped | YES |
| gsm8k | gpt-oss-20b | 5-1-1-1 | 15.30 | 33.00 | forbid | 2 | 1 | 0 | +1 (p=1.000) | helped | NO |
| gsm8k | gpt-oss-20b | 4-3-1 | 15.30 | 1.56 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-20b | 4-2-1-1 | 15.30 | 9.75 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gpt-oss-20b | 4-1-1-1-1 | 15.30 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-20b | 4-4 | 15.30 | 0.17 | **act** | 4 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | gpt-oss-20b | 3-3-1-1 | 15.30 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gpt-oss-20b | 3-2-2-1 | 15.30 | inf | `undef` | 1 | 1 | 0 | +1 (p=1.000) | helped | - |
| gsm8k | gpt-oss-20b | 3-2-1-1-1 | 15.30 | 5.50 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-20b | 3-1-1-1-1-1 | 15.30 | 45.33 | forbid | 1 | 1 | 0 | +1 (p=1.000) | helped | NO |
| gsm8k | gpt-oss-20b | 2-2-2-1-1 | 15.30 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gpt-oss-20b | 2-2-1-1-1-1 | 15.30 | 0.00 | **act** | 2 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gpt-oss-20b | 2-1-1-1-1-1-1 | 15.30 | 3.40 | **act** | 3 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-120b | 7-1 | 20.45 | 92.00 | forbid | 8 | 5 | 3 | +2 (p=0.727) | helped | NO |
| gsm8k | gpt-oss-120b | 6-2 | 20.45 | 81.00 | forbid | 8 | 4 | 4 | +0 (p=1.000) | tie | - |
| gsm8k | gpt-oss-120b | 5-3 | 20.45 | 1.88 | **act** | 5 | 3 | 2 | +1 (p=1.000) | helped | YES |
| gsm8k | gpt-oss-120b | 5-1-1-1 | 20.45 | 33.00 | forbid | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| gsm8k | gpt-oss-120b | 4-3-1 | 20.45 | 1.56 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-120b | 4-2-1-1 | 20.45 | 9.75 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-120b | 4-1-1-1-1 | 20.45 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-120b | 4-4 | 20.45 | 0.17 | **act** | 4 | 1 | 2 | -1 (p=1.000) | hurt | NO |
| gsm8k | gpt-oss-120b | 3-2-2-1 | 20.45 | inf | `undef` | 1 | 1 | 0 | +1 (p=1.000) | helped | - |
| gsm8k | gpt-oss-120b | 3-2-1-1-1 | 20.45 | 5.50 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-120b | 3-1-1-1-1-1 | 20.45 | 45.33 | forbid | 1 | 1 | 0 | +1 (p=1.000) | helped | NO |
| gsm8k | gpt-oss-120b | 2-2-2-1-1 | 20.45 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| gsm8k | gpt-oss-120b | 2-2-1-1-1-1 | 20.45 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| gsm8k | gpt-oss-120b | 2-1-1-1-1-1-1 | 20.45 | 3.40 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| math500 | llama-3.1-8b-instruct | 7-1 | 2.48 | inf | `undef` | 35 | 0 | 30 | -30 (p=0.000) | hurt | - |
| math500 | llama-3.1-8b-instruct | 6-2 | 2.48 | 64.00 | forbid | 13 | 3 | 7 | -4 (p=0.344) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 6-1-1 | 2.48 | 465.00 | forbid | 19 | 1 | 14 | -13 (p=0.001) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 5-3 | 2.48 | 10.00 | forbid | 8 | 5 | 1 | +4 (p=0.219) | helped | NO |
| math500 | llama-3.1-8b-instruct | 5-2-1 | 2.48 | 5.50 | forbid | 11 | 3 | 6 | -3 (p=0.508) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 5-1-1-1 | 2.48 | 8.00 | forbid | 11 | 1 | 5 | -4 (p=0.219) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 4-3-1 | 2.48 | 5.00 | forbid | 16 | 6 | 5 | +1 (p=1.000) | helped | NO |
| math500 | llama-3.1-8b-instruct | 4-2-2 | 2.48 | 0.00 | **act** | 3 | 1 | 2 | -1 (p=1.000) | hurt | NO |
| math500 | llama-3.1-8b-instruct | 4-2-1-1 | 2.48 | inf | `undef` | 15 | 0 | 7 | -7 (p=0.016) | hurt | - |
| math500 | llama-3.1-8b-instruct | 4-1-1-1-1 | 2.48 | 46.00 | forbid | 21 | 3 | 11 | -8 (p=0.057) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 4-4 | 2.48 | 1.00 | **act** | 3 | 1 | 2 | -1 (p=1.000) | hurt | NO |
| math500 | llama-3.1-8b-instruct | 3-3-2 | 2.48 | 0.00 | **act** | 3 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | llama-3.1-8b-instruct | 3-3-1-1 | 2.48 | 56.00 | forbid | 5 | 0 | 1 | -1 (p=1.000) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 3-2-1-1-1 | 2.48 | 4.46 | forbid | 27 | 4 | 9 | -5 (p=0.267) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 2.48 | inf | `undef` | 26 | 2 | 6 | -4 (p=0.289) | hurt | - |
| math500 | llama-3.1-8b-instruct | 2-2-2-1-1 | 2.48 | 0.00 | **act** | 4 | 0 | 0 | +0 (p=-) | tie | - |
| math500 | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 2.48 | 2.88 | forbid | 28 | 4 | 3 | +1 (p=1.000) | helped | NO |
| math500 | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 2.48 | 7.00 | forbid | 43 | 3 | 8 | -5 (p=0.227) | hurt | YES |
| math500 | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 2.48 | 1.17 | **act** | 40 | 4 | 1 | +3 (p=0.375) | helped | YES |
| math500 | llama-3.1-8b-instruct | ragged | 2.48 | inf | `undef` | 19 | 4 | 6 | -2 (p=0.754) | hurt | - |
| math500 | gemma-3-12b-it | 7-1 | 6.99 | inf | `undef` | 19 | 0 | 17 | -17 (p=0.000) | hurt | - |
| math500 | gemma-3-12b-it | 6-2 | 6.99 | 64.00 | forbid | 8 | 3 | 4 | -1 (p=1.000) | hurt | YES |
| math500 | gemma-3-12b-it | 6-1-1 | 6.99 | 465.00 | forbid | 6 | 0 | 4 | -4 (p=0.125) | hurt | YES |
| math500 | gemma-3-12b-it | 5-3 | 6.99 | 10.00 | forbid | 8 | 7 | 1 | +6 (p=0.070) | helped | NO |
| math500 | gemma-3-12b-it | 5-2-1 | 6.99 | 5.50 | **act** | 5 | 1 | 3 | -2 (p=0.625) | hurt | NO |
| math500 | gemma-3-12b-it | 5-1-1-1 | 6.99 | 8.00 | forbid | 10 | 3 | 5 | -2 (p=0.727) | hurt | YES |
| math500 | gemma-3-12b-it | 4-3-1 | 6.99 | 5.00 | **act** | 13 | 5 | 2 | +3 (p=0.453) | helped | YES |
| math500 | gemma-3-12b-it | 4-2-2 | 6.99 | 0.00 | **act** | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | gemma-3-12b-it | 4-2-1-1 | 6.99 | inf | `undef` | 14 | 6 | 1 | +5 (p=0.125) | helped | - |
| math500 | gemma-3-12b-it | 4-1-1-1-1 | 6.99 | 46.00 | forbid | 13 | 3 | 4 | -1 (p=1.000) | hurt | YES |
| math500 | gemma-3-12b-it | 4-4 | 6.99 | 1.00 | **act** | 2 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | gemma-3-12b-it | 3-3-2 | 6.99 | 0.00 | **act** | 2 | 0 | 0 | +0 (p=-) | tie | - |
| math500 | gemma-3-12b-it | 3-3-1-1 | 6.99 | 56.00 | forbid | 2 | 0 | 2 | -2 (p=0.500) | hurt | YES |
| math500 | gemma-3-12b-it | 3-2-1-1-1 | 6.99 | 4.46 | **act** | 23 | 10 | 4 | +6 (p=0.180) | helped | YES |
| math500 | gemma-3-12b-it | 3-1-1-1-1-1 | 6.99 | inf | `undef` | 13 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | gemma-3-12b-it | 2-2-2-1-1 | 6.99 | 0.00 | **act** | 6 | 2 | 1 | +1 (p=1.000) | helped | YES |
| math500 | gemma-3-12b-it | 2-2-1-1-1-1 | 6.99 | 2.88 | **act** | 18 | 7 | 2 | +5 (p=0.180) | helped | YES |
| math500 | gemma-3-12b-it | 2-1-1-1-1-1-1 | 6.99 | 7.00 | forbid | 26 | 10 | 3 | +7 (p=0.092) | helped | NO |
| math500 | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 6.99 | 1.17 | **act** | 28 | 7 | 0 | +7 (p=0.016) | helped | YES |
| math500 | gemma-3-12b-it | ragged | 6.99 | inf | `undef` | 16 | 6 | 4 | +2 (p=0.754) | helped | - |
| math500 | mistral-small-3.2-24b-instruct | 7-1 | 4.68 | inf | `undef` | 18 | 0 | 14 | -14 (p=0.000) | hurt | - |
| math500 | mistral-small-3.2-24b-instruct | 6-2 | 4.68 | 64.00 | forbid | 16 | 4 | 9 | -5 (p=0.267) | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 6-1-1 | 4.68 | 465.00 | forbid | 14 | 2 | 9 | -7 (p=0.065) | hurt | YES |
| math500 | mistral-small-3.2-24b-instruct | 5-3 | 4.68 | 10.00 | forbid | 10 | 8 | 2 | +6 (p=0.109) | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 5-2-1 | 4.68 | 5.50 | forbid | 8 | 4 | 3 | +1 (p=1.000) | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 5-1-1-1 | 4.68 | 8.00 | forbid | 7 | 2 | 2 | +0 (p=1.000) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-3-1 | 4.68 | 5.00 | forbid | 9 | 5 | 2 | +3 (p=0.453) | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 4-2-2 | 4.68 | 0.00 | **act** | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-2-1-1 | 4.68 | inf | `undef` | 17 | 5 | 5 | +0 (p=1.000) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 4.68 | 46.00 | forbid | 12 | 3 | 1 | +2 (p=0.625) | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 4-4 | 4.68 | 1.00 | **act** | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 3-3-2 | 4.68 | 0.00 | **act** | 2 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 3-3-1-1 | 4.68 | 56.00 | forbid | 4 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 4.68 | 4.46 | **act** | 26 | 7 | 9 | -2 (p=0.804) | hurt | NO |
| math500 | mistral-small-3.2-24b-instruct | 3-1-1-1-1-1 | 4.68 | inf | `undef` | 14 | 3 | 3 | +0 (p=1.000) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 2-2-2-2 | 4.68 | 0.00 | **act** | 1 | 0 | 0 | +0 (p=-) | tie | - |
| math500 | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 4.68 | 0.00 | **act** | 6 | 1 | 2 | -1 (p=1.000) | hurt | NO |
| math500 | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 4.68 | 2.88 | **act** | 23 | 7 | 3 | +4 (p=0.344) | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 4.68 | 7.00 | forbid | 41 | 10 | 7 | +3 (p=0.629) | helped | NO |
| math500 | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 4.68 | 1.17 | **act** | 35 | 4 | 1 | +3 (p=0.375) | helped | YES |
| math500 | mistral-small-3.2-24b-instruct | ragged | 4.68 | inf | `undef` | 15 | 6 | 4 | +2 (p=0.754) | helped | - |
| math500 | gemma-3-27b-it | 7-1 | 6.26 | inf | `undef` | 20 | 0 | 17 | -17 (p=0.000) | hurt | - |
| math500 | gemma-3-27b-it | 6-2 | 6.26 | 64.00 | forbid | 8 | 4 | 2 | +2 (p=0.688) | helped | NO |
| math500 | gemma-3-27b-it | 6-1-1 | 6.26 | 465.00 | forbid | 10 | 1 | 7 | -6 (p=0.070) | hurt | YES |
| math500 | gemma-3-27b-it | 5-3 | 6.26 | 10.00 | forbid | 10 | 7 | 2 | +5 (p=0.180) | helped | NO |
| math500 | gemma-3-27b-it | 5-2-1 | 6.26 | 5.50 | **act** | 7 | 3 | 2 | +1 (p=1.000) | helped | YES |
| math500 | gemma-3-27b-it | 5-1-1-1 | 6.26 | 8.00 | forbid | 12 | 3 | 5 | -2 (p=0.727) | hurt | YES |
| math500 | gemma-3-27b-it | 4-3-1 | 6.26 | 5.00 | **act** | 14 | 7 | 2 | +5 (p=0.180) | helped | YES |
| math500 | gemma-3-27b-it | 4-2-2 | 6.26 | 0.00 | **act** | 2 | 0 | 2 | -2 (p=0.500) | hurt | NO |
| math500 | gemma-3-27b-it | 4-2-1-1 | 6.26 | inf | `undef` | 15 | 4 | 2 | +2 (p=0.688) | helped | - |
| math500 | gemma-3-27b-it | 4-1-1-1-1 | 6.26 | 46.00 | forbid | 13 | 4 | 3 | +1 (p=1.000) | helped | NO |
| math500 | gemma-3-27b-it | 4-4 | 6.26 | 1.00 | **act** | 3 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | gemma-3-27b-it | 3-3-2 | 6.26 | 0.00 | **act** | 2 | 0 | 0 | +0 (p=-) | tie | - |
| math500 | gemma-3-27b-it | 3-3-1-1 | 6.26 | 56.00 | forbid | 3 | 2 | 1 | +1 (p=1.000) | helped | NO |
| math500 | gemma-3-27b-it | 3-2-1-1-1 | 6.26 | 4.46 | **act** | 21 | 10 | 2 | +8 (p=0.039) | helped | YES |
| math500 | gemma-3-27b-it | 3-1-1-1-1-1 | 6.26 | inf | `undef` | 13 | 4 | 2 | +2 (p=0.688) | helped | - |
| math500 | gemma-3-27b-it | 2-2-2-2 | 6.26 | 0.00 | **act** | 1 | 0 | 0 | +0 (p=-) | tie | - |
| math500 | gemma-3-27b-it | 2-2-2-1-1 | 6.26 | 0.00 | **act** | 5 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | gemma-3-27b-it | 2-2-1-1-1-1 | 6.26 | 2.88 | **act** | 21 | 7 | 3 | +4 (p=0.344) | helped | YES |
| math500 | gemma-3-27b-it | 2-1-1-1-1-1-1 | 6.26 | 7.00 | forbid | 33 | 13 | 4 | +9 (p=0.049) | helped | NO |
| math500 | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 6.26 | 1.17 | **act** | 36 | 5 | 1 | +4 (p=0.219) | helped | YES |
| math500 | gemma-3-27b-it | ragged | 6.26 | inf | `undef` | 15 | 4 | 5 | -1 (p=1.000) | hurt | - |
| math500 | qwen3-14b | 7-1 | 25.10 | inf | `undef` | 9 | 1 | 5 | -4 (p=0.219) | hurt | - |
| math500 | qwen3-14b | 6-2 | 25.10 | 64.00 | forbid | 6 | 4 | 1 | +3 (p=0.375) | helped | NO |
| math500 | qwen3-14b | 6-1-1 | 25.10 | 465.00 | forbid | 2 | 1 | 0 | +1 (p=1.000) | helped | NO |
| math500 | qwen3-14b | 5-3 | 25.10 | 10.00 | **act** | 11 | 10 | 1 | +9 (p=0.012) | helped | YES |
| math500 | qwen3-14b | 5-2-1 | 25.10 | 5.50 | **act** | 6 | 4 | 0 | +4 (p=0.125) | helped | YES |
| math500 | qwen3-14b | 5-1-1-1 | 25.10 | 8.00 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| math500 | qwen3-14b | 4-3-1 | 25.10 | 5.00 | **act** | 12 | 8 | 0 | +8 (p=0.008) | helped | YES |
| math500 | qwen3-14b | 4-2-2 | 25.10 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | qwen3-14b | 4-2-1-1 | 25.10 | inf | `undef` | 9 | 8 | 0 | +8 (p=0.008) | helped | - |
| math500 | qwen3-14b | 4-1-1-1-1 | 25.10 | 46.00 | forbid | 9 | 6 | 1 | +5 (p=0.125) | helped | NO |
| math500 | qwen3-14b | 4-4 | 25.10 | 1.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | qwen3-14b | 3-3-2 | 25.10 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | qwen3-14b | 3-3-1-1 | 25.10 | 56.00 | forbid | 2 | 2 | 0 | +2 (p=0.500) | helped | NO |
| math500 | qwen3-14b | 3-2-1-1-1 | 25.10 | 4.46 | **act** | 15 | 10 | 2 | +8 (p=0.039) | helped | YES |
| math500 | qwen3-14b | 3-1-1-1-1-1 | 25.10 | inf | `undef` | 8 | 5 | 0 | +5 (p=0.062) | helped | - |
| math500 | qwen3-14b | 2-2-2-1-1 | 25.10 | 0.00 | **act** | 4 | 3 | 0 | +3 (p=0.250) | helped | YES |
| math500 | qwen3-14b | 2-2-1-1-1-1 | 25.10 | 2.88 | **act** | 14 | 12 | 1 | +11 (p=0.003) | helped | YES |
| math500 | qwen3-14b | 2-1-1-1-1-1-1 | 25.10 | 7.00 | **act** | 23 | 18 | 0 | +18 (p=0.000) | helped | YES |
| math500 | qwen3-14b | 1-1-1-1-1-1-1-1 | 25.10 | 1.17 | **act** | 14 | 10 | 0 | +10 (p=0.002) | helped | YES |
| math500 | qwen3-14b | ragged | 25.10 | inf | `undef` | 11 | 6 | 2 | +4 (p=0.289) | helped | - |
| math500 | gpt-oss-20b | 7-1 | 48.81 | inf | `undef` | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | gpt-oss-20b | 6-2 | 48.81 | 64.00 | forbid | 6 | 4 | 2 | +2 (p=0.688) | helped | NO |
| math500 | gpt-oss-20b | 6-1-1 | 48.81 | 465.00 | forbid | 2 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | gpt-oss-20b | 5-3 | 48.81 | 10.00 | **act** | 11 | 10 | 1 | +9 (p=0.012) | helped | YES |
| math500 | gpt-oss-20b | 5-2-1 | 48.81 | 5.50 | **act** | 6 | 5 | 1 | +4 (p=0.219) | helped | YES |
| math500 | gpt-oss-20b | 5-1-1-1 | 48.81 | 8.00 | **act** | 5 | 3 | 0 | +3 (p=0.250) | helped | YES |
| math500 | gpt-oss-20b | 4-3-1 | 48.81 | 5.00 | **act** | 7 | 5 | 0 | +5 (p=0.062) | helped | YES |
| math500 | gpt-oss-20b | 4-2-2 | 48.81 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | gpt-oss-20b | 4-2-1-1 | 48.81 | inf | `undef` | 8 | 8 | 0 | +8 (p=0.008) | helped | - |
| math500 | gpt-oss-20b | 4-1-1-1-1 | 48.81 | 46.00 | **act** | 7 | 5 | 1 | +4 (p=0.219) | helped | YES |
| math500 | gpt-oss-20b | 4-4 | 48.81 | 1.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | gpt-oss-20b | 3-3-2 | 48.81 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| math500 | gpt-oss-20b | 3-3-1-1 | 48.81 | 56.00 | forbid | 4 | 4 | 0 | +4 (p=0.125) | helped | NO |
| math500 | gpt-oss-20b | 3-2-1-1-1 | 48.81 | 4.46 | **act** | 16 | 15 | 0 | +15 (p=0.000) | helped | YES |
| math500 | gpt-oss-20b | 3-1-1-1-1-1 | 48.81 | inf | `undef` | 6 | 4 | 0 | +4 (p=0.125) | helped | - |
| math500 | gpt-oss-20b | 2-2-2-1-1 | 48.81 | 0.00 | **act** | 7 | 6 | 0 | +6 (p=0.031) | helped | YES |
| math500 | gpt-oss-20b | 2-2-1-1-1-1 | 48.81 | 2.88 | **act** | 14 | 13 | 1 | +12 (p=0.002) | helped | YES |
| math500 | gpt-oss-20b | 2-1-1-1-1-1-1 | 48.81 | 7.00 | **act** | 18 | 16 | 1 | +15 (p=0.000) | helped | YES |
| math500 | gpt-oss-20b | 1-1-1-1-1-1-1-1 | 48.81 | 1.17 | **act** | 15 | 13 | 0 | +13 (p=0.000) | helped | YES |
| math500 | gpt-oss-20b | ragged | 48.81 | inf | `undef` | 7 | 6 | 0 | +6 (p=0.031) | helped | - |
| math500 | gpt-oss-120b | 7-1 | 66.15 | inf | `undef` | 3 | 1 | 1 | +0 (p=1.000) | tie | - |
| math500 | gpt-oss-120b | 6-2 | 66.15 | 64.00 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| math500 | gpt-oss-120b | 6-1-1 | 66.15 | 465.00 | forbid | 3 | 2 | 1 | +1 (p=1.000) | helped | NO |
| math500 | gpt-oss-120b | 5-3 | 66.15 | 10.00 | **act** | 10 | 10 | 0 | +10 (p=0.002) | helped | YES |
| math500 | gpt-oss-120b | 5-2-1 | 66.15 | 5.50 | **act** | 5 | 5 | 0 | +5 (p=0.062) | helped | YES |
| math500 | gpt-oss-120b | 5-1-1-1 | 66.15 | 8.00 | **act** | 5 | 3 | 1 | +2 (p=0.625) | helped | YES |
| math500 | gpt-oss-120b | 4-3-1 | 66.15 | 5.00 | **act** | 9 | 8 | 0 | +8 (p=0.008) | helped | YES |
| math500 | gpt-oss-120b | 4-2-2 | 66.15 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | gpt-oss-120b | 4-2-1-1 | 66.15 | inf | `undef` | 8 | 7 | 0 | +7 (p=0.016) | helped | - |
| math500 | gpt-oss-120b | 4-1-1-1-1 | 66.15 | 46.00 | **act** | 7 | 6 | 0 | +6 (p=0.031) | helped | YES |
| math500 | gpt-oss-120b | 4-4 | 66.15 | 1.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | gpt-oss-120b | 3-3-2 | 66.15 | 0.00 | **act** | 1 | 1 | 0 | +1 (p=1.000) | helped | YES |
| math500 | gpt-oss-120b | 3-3-1-1 | 66.15 | 56.00 | **act** | 5 | 4 | 1 | +3 (p=0.375) | helped | YES |
| math500 | gpt-oss-120b | 3-2-1-1-1 | 66.15 | 4.46 | **act** | 13 | 12 | 0 | +12 (p=0.000) | helped | YES |
| math500 | gpt-oss-120b | 3-1-1-1-1-1 | 66.15 | inf | `undef` | 4 | 4 | 0 | +4 (p=0.125) | helped | - |
| math500 | gpt-oss-120b | 2-2-2-1-1 | 66.15 | 0.00 | **act** | 5 | 5 | 0 | +5 (p=0.062) | helped | YES |
| math500 | gpt-oss-120b | 2-2-1-1-1-1 | 66.15 | 2.88 | **act** | 12 | 11 | 0 | +11 (p=0.001) | helped | YES |
| math500 | gpt-oss-120b | 2-1-1-1-1-1-1 | 66.15 | 7.00 | **act** | 18 | 17 | 0 | +17 (p=0.000) | helped | YES |
| math500 | gpt-oss-120b | 1-1-1-1-1-1-1-1 | 66.15 | 1.17 | **act** | 9 | 9 | 0 | +9 (p=0.004) | helped | YES |
| math500 | gpt-oss-120b | ragged | 66.15 | inf | `undef` | 6 | 6 | 0 | +6 (p=0.031) | helped | - |
| jeebench | llama-3.1-8b-instruct | 7-1 | 2.02 | 173.71 | forbid | 24 | 2 | 19 | -17 (p=0.000) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 6-2 | 2.02 | 0.74 | **act** | 17 | 5 | 7 | -2 (p=0.774) | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 6-1-1 | 2.02 | 6.31 | forbid | 7 | 2 | 3 | -1 (p=1.000) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-3 | 2.02 | 10.00 | forbid | 8 | 1 | 5 | -4 (p=0.219) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-2-1 | 2.02 | 29.29 | forbid | 17 | 2 | 10 | -8 (p=0.039) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 5-1-1-1 | 2.02 | 6.00 | forbid | 17 | 1 | 8 | -7 (p=0.039) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-3-1 | 2.02 | 1.00 | **act** | 24 | 7 | 10 | -3 (p=0.629) | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 4-2-2 | 2.02 | 4.38 | forbid | 9 | 1 | 6 | -5 (p=0.125) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-2-1-1 | 2.02 | 1.67 | **act** | 13 | 3 | 3 | +0 (p=1.000) | tie | - |
| jeebench | llama-3.1-8b-instruct | 4-1-1-1-1 | 2.02 | 6.82 | forbid | 10 | 0 | 5 | -5 (p=0.062) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 4-4 | 2.02 | 0.06 | **act** | 5 | 3 | 1 | +2 (p=0.625) | helped | YES |
| jeebench | llama-3.1-8b-instruct | 3-3-2 | 2.02 | 0.60 | **act** | 7 | 2 | 1 | +1 (p=1.000) | helped | YES |
| jeebench | llama-3.1-8b-instruct | 3-3-1-1 | 2.02 | 16.00 | forbid | 6 | 1 | 4 | -3 (p=0.375) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 3-2-2-1 | 2.02 | 5.71 | forbid | 22 | 3 | 5 | -2 (p=0.727) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 3-2-1-1-1 | 2.02 | 1.00 | **act** | 27 | 2 | 6 | -4 (p=0.289) | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 3-1-1-1-1-1 | 2.02 | 9.12 | forbid | 20 | 1 | 5 | -4 (p=0.219) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 2-2-2-2 | 2.02 | 0.00 | **act** | 1 | 0 | 0 | +0 (p=-) | tie | - |
| jeebench | llama-3.1-8b-instruct | 2-2-2-1-1 | 2.02 | 2.17 | forbid | 5 | 0 | 0 | +0 (p=-) | tie | - |
| jeebench | llama-3.1-8b-instruct | 2-2-1-1-1-1 | 2.02 | 1.28 | **act** | 22 | 0 | 4 | -4 (p=0.125) | hurt | NO |
| jeebench | llama-3.1-8b-instruct | 2-1-1-1-1-1-1 | 2.02 | 3.19 | forbid | 38 | 1 | 6 | -5 (p=0.125) | hurt | YES |
| jeebench | llama-3.1-8b-instruct | 1-1-1-1-1-1-1-1 | 2.02 | 0.00 | **act** | 16 | 1 | 1 | +0 (p=1.000) | tie | - |
| jeebench | llama-3.1-8b-instruct | ragged | 2.02 | 2.01 | **act** | 74 | 13 | 16 | -3 (p=0.711) | hurt | NO |
| jeebench | gemma-3-12b-it | 7-1 | 2.39 | 173.71 | forbid | 39 | 4 | 29 | -25 (p=0.000) | hurt | YES |
| jeebench | gemma-3-12b-it | 6-2 | 2.39 | 0.74 | **act** | 19 | 5 | 10 | -5 (p=0.302) | hurt | NO |
| jeebench | gemma-3-12b-it | 6-1-1 | 2.39 | 6.31 | forbid | 13 | 3 | 5 | -2 (p=0.727) | hurt | YES |
| jeebench | gemma-3-12b-it | 5-3 | 2.39 | 10.00 | forbid | 6 | 0 | 3 | -3 (p=0.250) | hurt | YES |
| jeebench | gemma-3-12b-it | 5-2-1 | 2.39 | 29.29 | forbid | 21 | 5 | 13 | -8 (p=0.096) | hurt | YES |
| jeebench | gemma-3-12b-it | 5-1-1-1 | 2.39 | 6.00 | forbid | 10 | 0 | 5 | -5 (p=0.062) | hurt | YES |
| jeebench | gemma-3-12b-it | 4-3-1 | 2.39 | 1.00 | **act** | 23 | 8 | 3 | +5 (p=0.227) | helped | YES |
| jeebench | gemma-3-12b-it | 4-2-2 | 2.39 | 4.38 | forbid | 7 | 1 | 3 | -2 (p=0.625) | hurt | YES |
| jeebench | gemma-3-12b-it | 4-2-1-1 | 2.39 | 1.67 | **act** | 20 | 6 | 5 | +1 (p=1.000) | helped | YES |
| jeebench | gemma-3-12b-it | 4-1-1-1-1 | 2.39 | 6.82 | forbid | 12 | 0 | 6 | -6 (p=0.031) | hurt | YES |
| jeebench | gemma-3-12b-it | 4-4 | 2.39 | 0.06 | **act** | 6 | 3 | 3 | +0 (p=1.000) | tie | - |
| jeebench | gemma-3-12b-it | 3-3-2 | 2.39 | 0.60 | **act** | 8 | 4 | 1 | +3 (p=0.375) | helped | YES |
| jeebench | gemma-3-12b-it | 3-3-1-1 | 2.39 | 16.00 | forbid | 10 | 2 | 3 | -1 (p=1.000) | hurt | YES |
| jeebench | gemma-3-12b-it | 3-2-2-1 | 2.39 | 5.71 | forbid | 20 | 7 | 5 | +2 (p=0.774) | helped | NO |
| jeebench | gemma-3-12b-it | 3-2-1-1-1 | 2.39 | 1.00 | **act** | 25 | 4 | 7 | -3 (p=0.549) | hurt | NO |
| jeebench | gemma-3-12b-it | 3-1-1-1-1-1 | 2.39 | 9.12 | forbid | 18 | 2 | 4 | -2 (p=0.688) | hurt | YES |
| jeebench | gemma-3-12b-it | 2-2-2-2 | 2.39 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| jeebench | gemma-3-12b-it | 2-2-2-1-1 | 2.39 | 2.17 | **act** | 8 | 3 | 0 | +3 (p=0.250) | helped | YES |
| jeebench | gemma-3-12b-it | 2-2-1-1-1-1 | 2.39 | 1.28 | **act** | 18 | 3 | 3 | +0 (p=1.000) | tie | - |
| jeebench | gemma-3-12b-it | 2-1-1-1-1-1-1 | 2.39 | 3.19 | forbid | 36 | 1 | 4 | -3 (p=0.375) | hurt | YES |
| jeebench | gemma-3-12b-it | 1-1-1-1-1-1-1-1 | 2.39 | 0.00 | **act** | 14 | 2 | 1 | +1 (p=1.000) | helped | YES |
| jeebench | gemma-3-12b-it | ragged | 2.39 | 2.01 | **act** | 60 | 15 | 15 | +0 (p=1.000) | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 7-1 | 2.30 | 173.71 | forbid | 35 | 3 | 26 | -23 (p=0.000) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 6-2 | 2.30 | 0.74 | **act** | 10 | 3 | 4 | -1 (p=1.000) | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 6-1-1 | 2.30 | 6.31 | forbid | 17 | 6 | 6 | +0 (p=1.000) | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 5-3 | 2.30 | 10.00 | forbid | 6 | 1 | 4 | -3 (p=0.375) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 5-2-1 | 2.30 | 29.29 | forbid | 17 | 5 | 11 | -6 (p=0.210) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 5-1-1-1 | 2.30 | 6.00 | forbid | 15 | 1 | 5 | -4 (p=0.219) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-3-1 | 2.30 | 1.00 | **act** | 23 | 8 | 6 | +2 (p=0.791) | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-2-2 | 2.30 | 4.38 | forbid | 13 | 1 | 6 | -5 (p=0.125) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-2-1-1 | 2.30 | 1.67 | **act** | 24 | 6 | 10 | -4 (p=0.454) | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | 2.30 | 6.82 | forbid | 9 | 0 | 4 | -4 (p=0.125) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 4-4 | 2.30 | 0.06 | **act** | 5 | 2 | 2 | +0 (p=1.000) | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 3-3-2 | 2.30 | 0.60 | **act** | 5 | 1 | 0 | +1 (p=1.000) | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-3-1-1 | 2.30 | 16.00 | forbid | 13 | 2 | 5 | -3 (p=0.453) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-2-2-1 | 2.30 | 5.71 | forbid | 20 | 4 | 5 | -1 (p=1.000) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | 2.30 | 1.00 | **act** | 29 | 4 | 5 | -1 (p=1.000) | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 3-1-1-1-1-1 | 2.30 | 9.12 | forbid | 18 | 3 | 2 | +1 (p=1.000) | helped | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-2-2 | 2.30 | 0.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | 2.30 | 2.17 | **act** | 7 | 0 | 0 | +0 (p=-) | tie | - |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | 2.30 | 1.28 | **act** | 22 | 3 | 4 | -1 (p=1.000) | hurt | NO |
| jeebench | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | 2.30 | 3.19 | forbid | 41 | 3 | 5 | -2 (p=0.727) | hurt | YES |
| jeebench | mistral-small-3.2-24b-instruct | 1-1-1-1-1-1-1-1 | 2.30 | 0.00 | **act** | 16 | 3 | 1 | +2 (p=0.625) | helped | YES |
| jeebench | mistral-small-3.2-24b-instruct | ragged | 2.30 | 2.01 | **act** | 72 | 13 | 17 | -4 (p=0.585) | hurt | NO |
| jeebench | gemma-3-27b-it | 7-1 | 1.90 | 173.71 | forbid | 33 | 2 | 27 | -25 (p=0.000) | hurt | YES |
| jeebench | gemma-3-27b-it | 6-2 | 1.90 | 0.74 | **act** | 17 | 4 | 8 | -4 (p=0.388) | hurt | NO |
| jeebench | gemma-3-27b-it | 6-1-1 | 1.90 | 6.31 | forbid | 23 | 3 | 11 | -8 (p=0.057) | hurt | YES |
| jeebench | gemma-3-27b-it | 5-3 | 1.90 | 10.00 | forbid | 4 | 0 | 3 | -3 (p=0.250) | hurt | YES |
| jeebench | gemma-3-27b-it | 5-2-1 | 1.90 | 29.29 | forbid | 20 | 3 | 12 | -9 (p=0.035) | hurt | YES |
| jeebench | gemma-3-27b-it | 5-1-1-1 | 1.90 | 6.00 | forbid | 9 | 2 | 4 | -2 (p=0.688) | hurt | YES |
| jeebench | gemma-3-27b-it | 4-3-1 | 1.90 | 1.00 | **act** | 23 | 7 | 7 | +0 (p=1.000) | tie | - |
| jeebench | gemma-3-27b-it | 4-2-2 | 1.90 | 4.38 | forbid | 9 | 1 | 3 | -2 (p=0.625) | hurt | YES |
| jeebench | gemma-3-27b-it | 4-2-1-1 | 1.90 | 1.67 | **act** | 23 | 6 | 8 | -2 (p=0.791) | hurt | NO |
| jeebench | gemma-3-27b-it | 4-1-1-1-1 | 1.90 | 6.82 | forbid | 8 | 1 | 2 | -1 (p=1.000) | hurt | YES |
| jeebench | gemma-3-27b-it | 4-4 | 1.90 | 0.06 | **act** | 7 | 2 | 4 | -2 (p=0.688) | hurt | NO |
| jeebench | gemma-3-27b-it | 3-3-2 | 1.90 | 0.60 | **act** | 10 | 4 | 2 | +2 (p=0.688) | helped | YES |
| jeebench | gemma-3-27b-it | 3-3-1-1 | 1.90 | 16.00 | forbid | 11 | 1 | 5 | -4 (p=0.219) | hurt | YES |
| jeebench | gemma-3-27b-it | 3-2-2-1 | 1.90 | 5.71 | forbid | 20 | 5 | 6 | -1 (p=1.000) | hurt | YES |
| jeebench | gemma-3-27b-it | 3-2-1-1-1 | 1.90 | 1.00 | **act** | 34 | 4 | 6 | -2 (p=0.754) | hurt | NO |
| jeebench | gemma-3-27b-it | 3-1-1-1-1-1 | 1.90 | 9.12 | forbid | 17 | 2 | 2 | +0 (p=1.000) | tie | - |
| jeebench | gemma-3-27b-it | 2-2-2-2 | 1.90 | 0.00 | **act** | 2 | 1 | 0 | +1 (p=1.000) | helped | YES |
| jeebench | gemma-3-27b-it | 2-2-2-1-1 | 1.90 | 2.17 | forbid | 9 | 2 | 0 | +2 (p=0.500) | helped | NO |
| jeebench | gemma-3-27b-it | 2-2-1-1-1-1 | 1.90 | 1.28 | **act** | 23 | 4 | 3 | +1 (p=1.000) | helped | YES |
| jeebench | gemma-3-27b-it | 2-1-1-1-1-1-1 | 1.90 | 3.19 | forbid | 37 | 4 | 4 | +0 (p=1.000) | tie | - |
| jeebench | gemma-3-27b-it | 1-1-1-1-1-1-1-1 | 1.90 | 0.00 | **act** | 19 | 1 | 1 | +0 (p=1.000) | tie | - |
| jeebench | gemma-3-27b-it | ragged | 1.90 | 2.01 | forbid | 71 | 15 | 18 | -3 (p=0.728) | hurt | YES |
| jeebench | qwen3-14b | 7-1 | 7.41 | 173.71 | forbid | 18 | 2 | 13 | -11 (p=0.007) | hurt | YES |
| jeebench | qwen3-14b | 6-2 | 7.41 | 0.74 | **act** | 12 | 10 | 0 | +10 (p=0.002) | helped | YES |
| jeebench | qwen3-14b | 6-1-1 | 7.41 | 6.31 | **act** | 12 | 8 | 2 | +6 (p=0.109) | helped | YES |
| jeebench | qwen3-14b | 5-3 | 7.41 | 10.00 | forbid | 2 | 2 | 0 | +2 (p=0.500) | helped | NO |
| jeebench | qwen3-14b | 5-2-1 | 7.41 | 29.29 | forbid | 10 | 5 | 4 | +1 (p=1.000) | helped | NO |
| jeebench | qwen3-14b | 5-1-1-1 | 7.41 | 6.00 | **act** | 7 | 4 | 1 | +3 (p=0.375) | helped | YES |
| jeebench | qwen3-14b | 4-3-1 | 7.41 | 1.00 | **act** | 20 | 12 | 4 | +8 (p=0.077) | helped | YES |
| jeebench | qwen3-14b | 4-2-2 | 7.41 | 4.38 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| jeebench | qwen3-14b | 4-2-1-1 | 7.41 | 1.67 | **act** | 12 | 6 | 1 | +5 (p=0.125) | helped | YES |
| jeebench | qwen3-14b | 4-1-1-1-1 | 7.41 | 6.82 | **act** | 5 | 1 | 1 | +0 (p=1.000) | tie | - |
| jeebench | qwen3-14b | 4-4 | 7.41 | 0.06 | **act** | 6 | 3 | 2 | +1 (p=1.000) | helped | YES |
| jeebench | qwen3-14b | 3-3-2 | 7.41 | 0.60 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | qwen3-14b | 3-3-1-1 | 7.41 | 16.00 | forbid | 8 | 5 | 2 | +3 (p=0.453) | helped | NO |
| jeebench | qwen3-14b | 3-2-2-1 | 7.41 | 5.71 | **act** | 18 | 8 | 2 | +6 (p=0.109) | helped | YES |
| jeebench | qwen3-14b | 3-2-1-1-1 | 7.41 | 1.00 | **act** | 22 | 10 | 4 | +6 (p=0.180) | helped | YES |
| jeebench | qwen3-14b | 3-1-1-1-1-1 | 7.41 | 9.12 | forbid | 7 | 4 | 0 | +4 (p=0.125) | helped | NO |
| jeebench | qwen3-14b | 2-2-2-2 | 7.41 | 0.00 | **act** | 3 | 3 | 0 | +3 (p=0.250) | helped | YES |
| jeebench | qwen3-14b | 2-2-2-1-1 | 7.41 | 2.17 | **act** | 3 | 2 | 0 | +2 (p=0.500) | helped | YES |
| jeebench | qwen3-14b | 2-2-1-1-1-1 | 7.41 | 1.28 | **act** | 13 | 7 | 1 | +6 (p=0.070) | helped | YES |
| jeebench | qwen3-14b | 2-1-1-1-1-1-1 | 7.41 | 3.19 | **act** | 16 | 5 | 2 | +3 (p=0.453) | helped | YES |
| jeebench | qwen3-14b | 1-1-1-1-1-1-1-1 | 7.41 | 0.00 | **act** | 8 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | qwen3-14b | ragged | 7.41 | 2.01 | **act** | 43 | 22 | 9 | +13 (p=0.029) | helped | YES |
| jeebench | gpt-oss-20b | 7-1 | 41.78 | 173.71 | forbid | 9 | 3 | 6 | -3 (p=0.508) | hurt | YES |
| jeebench | gpt-oss-20b | 6-2 | 41.78 | 0.74 | **act** | 12 | 11 | 0 | +11 (p=0.001) | helped | YES |
| jeebench | gpt-oss-20b | 6-1-1 | 41.78 | 6.31 | **act** | 9 | 8 | 1 | +7 (p=0.039) | helped | YES |
| jeebench | gpt-oss-20b | 5-3 | 41.78 | 10.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| jeebench | gpt-oss-20b | 5-2-1 | 41.78 | 29.29 | **act** | 12 | 10 | 1 | +9 (p=0.012) | helped | YES |
| jeebench | gpt-oss-20b | 5-1-1-1 | 41.78 | 6.00 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | gpt-oss-20b | 4-3-1 | 41.78 | 1.00 | **act** | 14 | 13 | 1 | +12 (p=0.002) | helped | YES |
| jeebench | gpt-oss-20b | 4-2-2 | 41.78 | 4.38 | **act** | 3 | 3 | 0 | +3 (p=0.250) | helped | YES |
| jeebench | gpt-oss-20b | 4-2-1-1 | 41.78 | 1.67 | **act** | 7 | 6 | 0 | +6 (p=0.031) | helped | YES |
| jeebench | gpt-oss-20b | 4-1-1-1-1 | 41.78 | 6.82 | **act** | 3 | 3 | 0 | +3 (p=0.250) | helped | YES |
| jeebench | gpt-oss-20b | 4-4 | 41.78 | 0.06 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | gpt-oss-20b | 3-3-2 | 41.78 | 0.60 | **act** | 5 | 5 | 0 | +5 (p=0.062) | helped | YES |
| jeebench | gpt-oss-20b | 3-3-1-1 | 41.78 | 16.00 | **act** | 7 | 6 | 1 | +5 (p=0.125) | helped | YES |
| jeebench | gpt-oss-20b | 3-2-2-1 | 41.78 | 5.71 | **act** | 13 | 11 | 0 | +11 (p=0.001) | helped | YES |
| jeebench | gpt-oss-20b | 3-2-1-1-1 | 41.78 | 1.00 | **act** | 14 | 12 | 1 | +11 (p=0.003) | helped | YES |
| jeebench | gpt-oss-20b | 3-1-1-1-1-1 | 41.78 | 9.12 | **act** | 7 | 6 | 0 | +6 (p=0.031) | helped | YES |
| jeebench | gpt-oss-20b | 2-2-2-2 | 41.78 | 0.00 | **act** | 3 | 3 | 0 | +3 (p=0.250) | helped | YES |
| jeebench | gpt-oss-20b | 2-2-2-1-1 | 41.78 | 2.17 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | gpt-oss-20b | 2-2-1-1-1-1 | 41.78 | 1.28 | **act** | 14 | 12 | 0 | +12 (p=0.000) | helped | YES |
| jeebench | gpt-oss-20b | 2-1-1-1-1-1-1 | 41.78 | 3.19 | **act** | 9 | 9 | 0 | +9 (p=0.004) | helped | YES |
| jeebench | gpt-oss-20b | 1-1-1-1-1-1-1-1 | 41.78 | 0.00 | **act** | 7 | 7 | 0 | +7 (p=0.016) | helped | YES |
| jeebench | gpt-oss-20b | ragged | 41.78 | 2.01 | **act** | 29 | 23 | 2 | +21 (p=0.000) | helped | YES |
| jeebench | gpt-oss-120b | 7-1 | 152.33 | 173.71 | forbid | 6 | 4 | 2 | +2 (p=0.688) | helped | NO |
| jeebench | gpt-oss-120b | 6-2 | 152.33 | 0.74 | **act** | 9 | 9 | 0 | +9 (p=0.004) | helped | YES |
| jeebench | gpt-oss-120b | 6-1-1 | 152.33 | 6.31 | **act** | 7 | 7 | 0 | +7 (p=0.016) | helped | YES |
| jeebench | gpt-oss-120b | 5-3 | 152.33 | 10.00 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| jeebench | gpt-oss-120b | 5-2-1 | 152.33 | 29.29 | **act** | 11 | 9 | 2 | +7 (p=0.065) | helped | YES |
| jeebench | gpt-oss-120b | 5-1-1-1 | 152.33 | 6.00 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | gpt-oss-120b | 4-3-1 | 152.33 | 1.00 | **act** | 16 | 15 | 1 | +14 (p=0.001) | helped | YES |
| jeebench | gpt-oss-120b | 4-2-2 | 152.33 | 4.38 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | gpt-oss-120b | 4-2-1-1 | 152.33 | 1.67 | **act** | 8 | 8 | 0 | +8 (p=0.008) | helped | YES |
| jeebench | gpt-oss-120b | 4-1-1-1-1 | 152.33 | 6.82 | **act** | 2 | 2 | 0 | +2 (p=0.500) | helped | YES |
| jeebench | gpt-oss-120b | 4-4 | 152.33 | 0.06 | **act** | 4 | 4 | 0 | +4 (p=0.125) | helped | YES |
| jeebench | gpt-oss-120b | 3-3-2 | 152.33 | 0.60 | **act** | 6 | 6 | 0 | +6 (p=0.031) | helped | YES |
| jeebench | gpt-oss-120b | 3-3-1-1 | 152.33 | 16.00 | **act** | 7 | 7 | 0 | +7 (p=0.016) | helped | YES |
| jeebench | gpt-oss-120b | 3-2-2-1 | 152.33 | 5.71 | **act** | 14 | 13 | 0 | +13 (p=0.000) | helped | YES |
| jeebench | gpt-oss-120b | 3-2-1-1-1 | 152.33 | 1.00 | **act** | 15 | 14 | 1 | +13 (p=0.001) | helped | YES |
| jeebench | gpt-oss-120b | 3-1-1-1-1-1 | 152.33 | 9.12 | **act** | 7 | 7 | 0 | +7 (p=0.016) | helped | YES |
| jeebench | gpt-oss-120b | 2-2-2-2 | 152.33 | 0.00 | **act** | 3 | 3 | 0 | +3 (p=0.250) | helped | YES |
| jeebench | gpt-oss-120b | 2-2-2-1-1 | 152.33 | 2.17 | **act** | 3 | 3 | 0 | +3 (p=0.250) | helped | YES |
| jeebench | gpt-oss-120b | 2-2-1-1-1-1 | 152.33 | 1.28 | **act** | 13 | 12 | 0 | +12 (p=0.000) | helped | YES |
| jeebench | gpt-oss-120b | 2-1-1-1-1-1-1 | 152.33 | 3.19 | **act** | 12 | 10 | 0 | +10 (p=0.002) | helped | YES |
| jeebench | gpt-oss-120b | 1-1-1-1-1-1-1-1 | 152.33 | 0.00 | **act** | 8 | 8 | 0 | +8 (p=0.008) | helped | YES |
| jeebench | gpt-oss-120b | ragged | 152.33 | 2.01 | **act** | 36 | 31 | 3 | +28 (p=0.000) | helped | YES |

**Per-bucket sign accuracy: 244/323 = 76%**

35 further buckets had an undefined bar and are excluded; 46 were exact ties.

| subset | all | predicted act | predicted forbid |
|---|---|---|---|
| every scored bucket | 244/323 = 76% | 168/205 = 82% | 76/118 = 64% |
| outcome significant (p<0.05) | 61/62 = 98% | 48/48 = 100% | 13/14 = 93% |
| outcome not significant | 183/261 = 70% | 120/157 = 76% | 63/104 = 61% |

The second row is the number a practitioner can act on: it drops every bucket whose own
outcome is indistinguishable from zero, so the rule is neither rewarded nor punished for
guessing the sign of noise.

### Is this better than guessing?

A one-sided binomial test against coin-flipping gives p = 4.83e-21, but it treats
buckets as independent, which they are not: buckets in one cell share a Lambda, and
buckets across cells share source problems. It is reported only because it is the number
a reader expects to see, and it is anti-conservative. The interval below is the one to
quote.

**Cluster bootstrap, 5,000 resamples of the 455 held-out source problems (gsm8k 138, jeebench 133, math500 184), seed 2026.**

| quantity | point | 95% interval | full range |
|---|---|---|---|
| sign accuracy, every scored bucket | 244/323 = 76% | [72%, 80%] | 70%-84% |
| precision when the rule licenses | 168/205 = 82% | [78%, 87%] | 74%-90% |
| precision when it licenses and the outcome is significant | 48/48 = 100% | [98%, 100%] | 96%-100% |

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
| 1.00 | 205 | 168 | 37 | 82.0% |
| 1.10 | 199 | 166 | 33 | 83.4% |
| 1.25 | 191 | 161 | 30 | 84.3% |
| 1.50 | 179 | 152 | 27 | 84.9% |
| 2.00 | 168 | 145 | 23 | 86.3% |
| 3.00 | 149 | 134 | 15 | 89.9% |

The margin is reported as a sweep, not fitted. No value of m drives the harmful count to
zero, so the paper must not claim the rule never licenses a harmful overturn.

### Misses, by cause

| benchmark | checker | split | predicted | L/bar | net | p |
|---|---|---|---|---|---|---|
| math500 | gemma-3-27b-it | 2-1-1-1-1-1-1 | forbid | 0.89x | +9 | 0.049 |
| math500 | gemma-3-12b-it | 5-3 | forbid | 0.70x | +6 | 0.070 |
| math500 | gemma-3-12b-it | 2-1-1-1-1-1-1 | forbid | 1.00x | +7 | 0.092 |
| math500 | mistral-small-3.2-24b-instruct | 5-3 | forbid | 0.47x | +6 | 0.109 |
| math500 | qwen3-14b | 4-1-1-1-1 | forbid | 0.55x | +5 | 0.125 |
| math500 | gpt-oss-20b | 3-3-1-1 | forbid | 0.87x | +4 | 0.125 |
| jeebench | llama-3.1-8b-instruct | 2-2-1-1-1-1 | act | 1.59x | -4 | 0.125 |
| jeebench | qwen3-14b | 3-1-1-1-1-1 | forbid | 0.81x | +4 | 0.125 |
| gsm8k | llama-3.1-8b-instruct | 5-3 | act | 1.33x | -5 | 0.180 |
| math500 | gemma-3-27b-it | 5-3 | forbid | 0.63x | +5 | 0.180 |
| gsm8k | llama-3.1-8b-instruct | 4-3-1 | act | 1.60x | -4 | 0.219 |
| math500 | llama-3.1-8b-instruct | 5-3 | forbid | 0.25x | +4 | 0.219 |
| gsm8k | gemma-3-12b-it | 3-2-1-1-1 | act | 1.07x | -3 | 0.250 |
| gsm8k | gemma-3-27b-it | 3-2-1-1-1 | act | 1.01x | -3 | 0.250 |
| gsm8k | mistral-small-3.2-24b-instruct | 5-3 | act | 3.27x | -4 | 0.289 |
| jeebench | llama-3.1-8b-instruct | 3-2-1-1-1 | act | 2.02x | -4 | 0.289 |
| jeebench | gemma-3-12b-it | 6-2 | act | 3.22x | -5 | 0.302 |
| math500 | qwen3-14b | 6-2 | forbid | 0.39x | +3 | 0.375 |
| jeebench | gemma-3-27b-it | 6-2 | act | 2.56x | -4 | 0.388 |
| math500 | mistral-small-3.2-24b-instruct | 4-3-1 | forbid | 0.94x | +3 | 0.453 |
| jeebench | qwen3-14b | 3-3-1-1 | forbid | 0.46x | +3 | 0.453 |
| jeebench | mistral-small-3.2-24b-instruct | 4-2-1-1 | act | 1.38x | -4 | 0.454 |
| gsm8k | mistral-small-3.2-24b-instruct | 4-2-1-1 | forbid | 0.63x | +2 | 0.500 |
| gsm8k | mistral-small-3.2-24b-instruct | 4-4 | act | 36.78x | -2 | 0.500 |
| gsm8k | gemma-3-27b-it | 4-2-1-1 | forbid | 0.57x | +2 | 0.500 |
| math500 | gemma-3-27b-it | 4-2-2 | act | infx | -2 | 0.500 |
| math500 | qwen3-14b | 3-3-1-1 | forbid | 0.45x | +2 | 0.500 |
| jeebench | gemma-3-27b-it | 2-2-2-1-1 | forbid | 0.87x | +2 | 0.500 |
| jeebench | qwen3-14b | 5-3 | forbid | 0.74x | +2 | 0.500 |
| jeebench | gemma-3-12b-it | 3-2-1-1-1 | act | 2.39x | -3 | 0.549 |
| jeebench | mistral-small-3.2-24b-instruct | ragged | act | 1.14x | -4 | 0.585 |
| gsm8k | gemma-3-12b-it | 4-4 | act | 35.19x | -2 | 0.625 |
| gsm8k | qwen3-14b | 4-4 | act | 75.43x | -2 | 0.625 |
| math500 | gemma-3-12b-it | 5-2-1 | act | 1.27x | -2 | 0.625 |
| math500 | mistral-small-3.2-24b-instruct | 4-1-1-1-1 | forbid | 0.10x | +2 | 0.625 |
| math500 | mistral-small-3.2-24b-instruct | 2-1-1-1-1-1-1 | forbid | 0.67x | +3 | 0.629 |
| jeebench | llama-3.1-8b-instruct | 4-3-1 | act | 2.02x | -3 | 0.629 |
| gsm8k | qwen3-14b | 7-1 | forbid | 0.14x | +2 | 0.688 |
| gsm8k | qwen3-14b | 6-2 | forbid | 0.16x | +2 | 0.688 |
| math500 | gemma-3-27b-it | 6-2 | forbid | 0.10x | +2 | 0.688 |
| math500 | gpt-oss-20b | 6-2 | forbid | 0.76x | +2 | 0.688 |
| jeebench | gemma-3-27b-it | 4-4 | act | 30.33x | -2 | 0.688 |
| jeebench | gpt-oss-120b | 7-1 | forbid | 0.88x | +2 | 0.688 |
| jeebench | llama-3.1-8b-instruct | ragged | act | 1.00x | -3 | 0.711 |
| gsm8k | gpt-oss-120b | 7-1 | forbid | 0.22x | +2 | 0.727 |
| jeebench | gemma-3-27b-it | 3-2-1-1-1 | act | 1.90x | -2 | 0.754 |
| jeebench | llama-3.1-8b-instruct | 6-2 | act | 2.73x | -2 | 0.774 |
| jeebench | gemma-3-12b-it | 3-2-2-1 | forbid | 0.42x | +2 | 0.774 |
| jeebench | gemma-3-27b-it | 4-2-1-1 | act | 1.14x | -2 | 0.791 |
| math500 | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | act | 1.05x | -2 | 0.804 |
| gsm8k | llama-3.1-8b-instruct | 4-2-1-1 | forbid | 0.25x | +1 | 1.000 |
| gsm8k | llama-3.1-8b-instruct | 4-4 | act | 14.91x | -1 | 1.000 |
| gsm8k | llama-3.1-8b-instruct | 3-3-1-1 | act | infx | -1 | 1.000 |
| gsm8k | gemma-3-12b-it | 5-1-1-1 | forbid | 0.18x | +1 | 1.000 |
| gsm8k | gemma-3-12b-it | 4-3-1 | act | 3.77x | -1 | 1.000 |
| gsm8k | gemma-3-12b-it | 4-2-1-1 | forbid | 0.60x | +1 | 1.000 |
| gsm8k | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | act | 1.11x | -1 | 1.000 |
| gsm8k | gemma-3-27b-it | 7-1 | forbid | 0.06x | +1 | 1.000 |
| gsm8k | gemma-3-27b-it | 5-3 | act | 2.96x | -1 | 1.000 |
| gsm8k | gemma-3-27b-it | 4-4 | act | 33.27x | -1 | 1.000 |
| gsm8k | gpt-oss-20b | 5-1-1-1 | forbid | 0.46x | +1 | 1.000 |
| gsm8k | gpt-oss-20b | 3-1-1-1-1-1 | forbid | 0.34x | +1 | 1.000 |
| gsm8k | gpt-oss-120b | 4-4 | act | 122.71x | -1 | 1.000 |
| gsm8k | gpt-oss-120b | 3-1-1-1-1-1 | forbid | 0.45x | +1 | 1.000 |
| math500 | llama-3.1-8b-instruct | 4-3-1 | forbid | 0.50x | +1 | 1.000 |
| math500 | llama-3.1-8b-instruct | 4-2-2 | act | infx | -1 | 1.000 |
| math500 | llama-3.1-8b-instruct | 4-4 | act | 2.48x | -1 | 1.000 |
| math500 | llama-3.1-8b-instruct | 2-2-1-1-1-1 | forbid | 0.86x | +1 | 1.000 |
| math500 | mistral-small-3.2-24b-instruct | 5-2-1 | forbid | 0.85x | +1 | 1.000 |
| math500 | mistral-small-3.2-24b-instruct | 2-2-2-1-1 | act | infx | -1 | 1.000 |
| math500 | gemma-3-27b-it | 4-1-1-1-1 | forbid | 0.14x | +1 | 1.000 |
| math500 | gemma-3-27b-it | 3-3-1-1 | forbid | 0.11x | +1 | 1.000 |
| math500 | qwen3-14b | 6-1-1 | forbid | 0.05x | +1 | 1.000 |
| math500 | gpt-oss-120b | 6-1-1 | forbid | 0.14x | +1 | 1.000 |
| jeebench | mistral-small-3.2-24b-instruct | 6-2 | act | 3.11x | -1 | 1.000 |
| jeebench | mistral-small-3.2-24b-instruct | 3-2-1-1-1 | act | 2.30x | -1 | 1.000 |
| jeebench | mistral-small-3.2-24b-instruct | 3-1-1-1-1-1 | forbid | 0.25x | +1 | 1.000 |
| jeebench | mistral-small-3.2-24b-instruct | 2-2-1-1-1-1 | act | 1.81x | -1 | 1.000 |
| jeebench | qwen3-14b | 5-2-1 | forbid | 0.25x | +1 | 1.000 |

Within 2x of the threshold: 33/65 = 51%. Beyond it: 211/258 = 82%. The rule is reliable away from its own boundary and unreliable at it, which is what two noisily estimated quantities being compared should do.

## Per-cell prediction: will CVS beat majority voting on test pairs?

Predicted YES where the dev-fitted gate licenses at least one vote split that actually
occurs. Outcome is frozen-mode CVS vs CoT maj@8 on test pairs only.

| benchmark | checker | L(dev) | PREDICTED | CVS | maj@8 | delta | McNemar p | hit? |
|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 2.48 | **YES** | 92.1% | 92.9% | -0.8 | 0.093 | NO |
| gsm8k | gemma-3-12b-it | 5.86 | **YES** | 92.9% | 92.9% | +0.0 | 1.000 | - |
| gsm8k | mistral-small-3.2-24b-instruct | 6.13 | **YES** | 92.8% | 92.9% | -0.2 | 0.832 | NO |
| gsm8k | gemma-3-27b-it | 5.55 | **YES** | 92.9% | 92.9% | +0.0 | 1.000 | - |
| gsm8k | qwen3-14b | 12.57 | **YES** | 93.8% | 92.9% | +0.9 | 0.052 | YES |
| gsm8k | gpt-oss-20b | 15.30 | **YES** | 94.1% | 92.9% | +1.2 | 0.004 | YES |
| gsm8k | gpt-oss-120b | 20.45 | **YES** | 94.1% | 92.9% | +1.2 | 0.007 | YES |
| math500 | llama-3.1-8b-instruct | 2.48 | **YES** | 75.0% | 74.9% | +0.1 | 1.000 | YES |
| math500 | gemma-3-12b-it | 6.99 | **YES** | 76.4% | 74.9% | +1.4 | 0.003 | YES |
| math500 | mistral-small-3.2-24b-instruct | 4.68 | **YES** | 75.3% | 74.9% | +0.3 | 0.522 | YES |
| math500 | gemma-3-27b-it | 6.26 | **YES** | 76.3% | 74.9% | +1.4 | 0.006 | YES |
| math500 | qwen3-14b | 25.10 | **YES** | 80.2% | 74.9% | +5.3 | 0.000 | YES |
| math500 | gpt-oss-20b | 48.81 | **YES** | 81.0% | 74.9% | +6.1 | 0.000 | YES |
| math500 | gpt-oss-120b | 66.15 | **YES** | 81.4% | 74.9% | +6.5 | 0.000 | YES |
| jeebench | llama-3.1-8b-instruct | 2.02 | **YES** | 50.9% | 52.2% | -1.2 | 0.193 | NO |
| jeebench | gemma-3-12b-it | 2.39 | **YES** | 52.8% | 52.2% | +0.7 | 0.555 | YES |
| jeebench | mistral-small-3.2-24b-instruct | 2.30 | **YES** | 51.8% | 52.2% | -0.4 | 0.757 | NO |
| jeebench | gemma-3-27b-it | 1.90 | **YES** | 51.6% | 52.2% | -0.6 | 0.556 | NO |
| jeebench | qwen3-14b | 7.41 | **YES** | 59.9% | 52.2% | +7.7 | 0.000 | YES |
| jeebench | gpt-oss-20b | 41.78 | **YES** | 66.7% | 52.2% | +14.6 | 0.000 | YES |
| jeebench | gpt-oss-120b | 152.33 | **YES** | 68.2% | 52.2% | +16.1 | 0.000 | YES |

**Per-cell sign accuracy: 14/19**

This table is degenerate by construction: the gate licenses at least one occurring split in
every cell, so it predicts YES everywhere and cannot discriminate. It is kept only to show
that, and the per-bucket table above is the real test.
