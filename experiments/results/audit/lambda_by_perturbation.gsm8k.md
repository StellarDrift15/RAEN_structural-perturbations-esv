# Lambda by perturbation stratum -- gsm8k (k = 4)

`Lambda` is the judge-select selection likelihood ratio, estimated within the stratum.
The two `bar(...)` columns are the prior odds ratios favouring the majority in the most
frequent strong-vote and moderate-vote splits, also estimated within the stratum. Eq. (2) acts only where Lambda exceeds the bar, so a
stratum where that comparison flips is a stratum the pooled estimate decides wrongly.

## checker: gemma-3-12b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 238 | 5.19 | 69.82 | 4.93 | no | YES |
| original | 98 | 4.37 | 33.00 | 5.93 | no | no |
| perturbed/preserving | 44 | 6.95 | inf | 3.00 | no | YES |
| perturbed/breaking | 96 | 5.53 | 86.33 | 5.46 | no | YES |

## checker: gemma-3-27b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 238 | 8.21 | 69.82 | 4.93 | no | YES |
| original | 98 | 7.99 | 33.00 | 5.93 | no | YES |
| perturbed/preserving | 44 | 8.64 | inf | 3.00 | no | YES |
| perturbed/breaking | 96 | 8.22 | 86.33 | 5.46 | no | YES |

## checker: gemma-3-4b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 238 | - | 70.94 | 6.28 | - | - |
| original | 99 | - | 38.50 | 6.34 | - | - |
| perturbed/preserving | 44 | - | 529.00 | 4.08 | - | - |
| perturbed/breaking | 95 | - | 94.71 | 7.35 | - | - |

## checker: gpt-oss-120b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 315 | 25.91 | 44.05 | 5.91 | no | YES |
| original | 129 | 12.30 | 26.65 | 4.78 | no | YES |
| perturbed/preserving | 52 | 24.82 | 351.00 | 2.33 | no | YES |
| perturbed/breaking | 134 | 233.63 | 47.13 | 9.43 | YES | YES |

## checker: gpt-oss-20b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 238 | 19.40 | 69.82 | 4.93 | no | YES |
| original | 98 | 10.45 | 33.00 | 5.93 | no | YES |
| perturbed/preserving | 44 | 12.42 | inf | 3.00 | no | YES |
| perturbed/breaking | 96 | 171.83 | 86.33 | 5.46 | YES | YES |

## checker: llama-3.1-8b-instruct

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 238 | 1.53 | 69.82 | 4.93 | no | no |
| original | 98 | 1.76 | 33.00 | 5.93 | no | no |
| perturbed/preserving | 44 | 1.56 | inf | 3.00 | no | no |
| perturbed/breaking | 96 | 1.27 | 86.33 | 5.46 | no | no |

## checker: mistral-nemo

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 147 | - | 13.80 | 12.27 | - | - |
| original | 59 | - | 11.82 | 2.67 | - | - |
| perturbed/preserving | 15 | - | 28.00 | 0.00 | - | - |
| perturbed/breaking | 73 | - | 13.92 | 96.00 | - | - |

## checker: mistral-small-3.2-24b-instruct

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 238 | 4.95 | 69.82 | 4.93 | no | YES |
| original | 98 | 3.30 | 33.00 | 5.93 | no | no |
| perturbed/preserving | 44 | 7.15 | inf | 3.00 | no | YES |
| perturbed/breaking | 96 | 6.62 | 86.33 | 5.46 | no | YES |

## checker: qwen3-14b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 238 | 16.28 | 69.82 | 4.93 | no | YES |
| original | 98 | 8.61 | 33.00 | 5.93 | no | YES |
| perturbed/preserving | 44 | 16.34 | inf | 3.00 | no | YES |
| perturbed/breaking | 96 | 57.28 | 86.33 | 5.46 | no | YES |
