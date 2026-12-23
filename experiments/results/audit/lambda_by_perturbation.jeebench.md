# Lambda by perturbation stratum -- jeebench (k = 4)

`Lambda` is the judge-select selection likelihood ratio, estimated within the stratum.
The two `bar(...)` columns are the prior odds ratios favouring the majority in the most
frequent strong-vote and moderate-vote splits, also estimated within the stratum. Eq. (2) acts only where Lambda exceeds the bar, so a
stratum where that comparison flips is a stratum the pooled estimate decides wrongly.

## checker: gemma-3-12b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 694 | 2.04 | 3.63 | 2.51 | no | no |
| original | 352 | 1.95 | 4.05 | 2.66 | no | no |
| perturbed/preserving | 170 | 2.07 | 2.98 | 3.47 | no | no |
| perturbed/breaking | 172 | 2.21 | 3.47 | 1.58 | no | YES |

## checker: gemma-3-27b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 694 | 1.80 | 3.63 | 2.51 | no | no |
| original | 352 | 1.96 | 4.05 | 2.66 | no | no |
| perturbed/preserving | 170 | 2.09 | 2.98 | 3.47 | no | no |
| perturbed/breaking | 172 | 1.23 | 3.47 | 1.58 | no | no |

## checker: gemma-3-4b-it

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 691 | 1.47 | 2.82 | 3.38 | no | no |
| original | 344 | 1.33 | 3.31 | 2.96 | no | no |
| perturbed/preserving | 171 | 1.69 | 2.51 | 4.95 | no | no |
| perturbed/breaking | 176 | 1.56 | 2.56 | 2.97 | no | no |

## checker: gpt-oss-120b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 694 | 333.14 | 3.63 | 2.51 | YES | YES |
| original | 352 | 332.39 | 4.05 | 2.66 | YES | YES |
| perturbed/preserving | 170 | inf | 2.98 | 3.47 | YES | YES |
| perturbed/breaking | 172 | 165.75 | 3.47 | 1.58 | YES | YES |

## checker: gpt-oss-20b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 694 | 62.23 | 3.63 | 2.51 | YES | YES |
| original | 352 | 50.69 | 4.05 | 2.66 | YES | YES |
| perturbed/preserving | 170 | 151.73 | 2.98 | 3.47 | YES | YES |
| perturbed/breaking | 172 | 55.25 | 3.47 | 1.58 | YES | YES |

## checker: llama-3.1-8b-instruct

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 694 | 1.48 | 3.63 | 2.51 | no | no |
| original | 352 | 1.65 | 4.05 | 2.66 | no | no |
| perturbed/preserving | 170 | 1.47 | 2.98 | 3.47 | no | no |
| perturbed/breaking | 172 | 1.20 | 3.47 | 1.58 | no | no |

## checker: mistral-nemo

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 645 | 1.56 | 3.31 | 3.67 | no | no |
| original | 324 | 1.61 | 3.40 | 3.70 | no | no |
| perturbed/preserving | 157 | 1.35 | 3.30 | 7.31 | no | no |
| perturbed/breaking | 164 | 1.70 | 3.31 | 1.86 | no | no |

## checker: mistral-small-3.2-24b-instruct

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 694 | 1.91 | 3.63 | 2.51 | no | no |
| original | 352 | 2.03 | 4.05 | 2.66 | no | no |
| perturbed/preserving | 170 | 2.05 | 2.98 | 3.47 | no | no |
| perturbed/breaking | 172 | 1.58 | 3.47 | 1.58 | no | YES |

## checker: qwen3-14b

| stratum | gate-open n | Lambda(judge) | bar(3-1) | bar(2-1-1) | acts on 3-1? | acts on 2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 694 | 8.82 | 3.63 | 2.51 | YES | YES |
| original | 352 | 7.89 | 4.05 | 2.66 | YES | YES |
| perturbed/preserving | 170 | 12.69 | 2.98 | 3.47 | YES | YES |
| perturbed/breaking | 172 | 7.72 | 3.47 | 1.58 | YES | YES |
