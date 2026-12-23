# Lambda by perturbation stratum -- math500 (k = 4)

`Lambda` is the judge-select selection likelihood ratio, estimated within the stratum.
The two `bar(...)` columns are the prior odds ratios favouring the majority in the most
frequent strong-vote and moderate-vote splits, also estimated within the stratum. Eq. (2) acts only where Lambda exceeds the bar, so a
stratum where that comparison flips is a stratum the pooled estimate decides wrongly.

## checker: gemma-3-12b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 593 | 5.33 | 29.99 | 3.22 | no | YES |
| original | 287 | 4.92 | 25.80 | 2.68 | no | YES |
| perturbed/preserving | 128 | 5.61 | 40.00 | 5.54 | no | YES |
| perturbed/breaking | 178 | 5.91 | 33.45 | 3.06 | no | YES |

## checker: gemma-3-27b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 593 | 6.03 | 29.99 | 3.22 | no | YES |
| original | 287 | 6.07 | 25.80 | 2.68 | no | YES |
| perturbed/preserving | 128 | 6.65 | 40.00 | 5.54 | no | YES |
| perturbed/breaking | 178 | 5.55 | 33.45 | 3.06 | no | YES |

## checker: gemma-3-4b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 385 | - | 33.25 | 5.29 | - | - |
| original | 186 | - | 24.37 | 3.85 | - | - |
| perturbed/preserving | 86 | - | 74.67 | 6.50 | - | - |
| perturbed/breaking | 113 | - | 39.00 | 9.53 | - | - |

## checker: gpt-oss-120b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 593 | 62.05 | 29.99 | 3.22 | YES | YES |
| original | 287 | 54.38 | 25.80 | 2.68 | YES | YES |
| perturbed/preserving | 128 | 94.79 | 40.00 | 5.54 | YES | YES |
| perturbed/breaking | 178 | 61.00 | 33.45 | 3.06 | YES | YES |

## checker: gpt-oss-20b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 593 | 39.71 | 29.99 | 3.22 | YES | YES |
| original | 287 | 43.18 | 25.80 | 2.68 | YES | YES |
| perturbed/preserving | 128 | 72.14 | 40.00 | 5.54 | YES | YES |
| perturbed/breaking | 178 | 27.25 | 33.45 | 3.06 | no | YES |

## checker: llama-3.1-8b-instruct

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 593 | 1.66 | 29.99 | 3.22 | no | no |
| original | 287 | 1.50 | 25.80 | 2.68 | no | no |
| perturbed/preserving | 128 | 2.04 | 40.00 | 5.54 | no | no |
| perturbed/breaking | 178 | 1.64 | 33.45 | 3.06 | no | no |

## checker: mistral-nemo

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 208 | - | 28.37 | 1.53 | - | - |
| original | 101 | - | 41.73 | 1.43 | - | - |
| perturbed/preserving | 42 | - | 16.00 | 4.39 | - | - |
| perturbed/breaking | 65 | - | 28.00 | 0.87 | - | - |

## checker: mistral-small-3.2-24b-instruct

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 593 | 3.67 | 29.99 | 3.22 | no | YES |
| original | 287 | 3.92 | 25.80 | 2.68 | no | YES |
| perturbed/preserving | 128 | 3.52 | 40.00 | 5.54 | no | no |
| perturbed/breaking | 178 | 3.41 | 33.45 | 3.06 | no | YES |

## checker: qwen3-14b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 593 | 24.81 | 29.99 | 3.22 | no | YES |
| original | 287 | 20.42 | 25.80 | 2.68 | no | YES |
| perturbed/preserving | 128 | 38.83 | 40.00 | 5.54 | no | YES |
| perturbed/breaking | 178 | 27.25 | 33.45 | 3.06 | no | YES |
