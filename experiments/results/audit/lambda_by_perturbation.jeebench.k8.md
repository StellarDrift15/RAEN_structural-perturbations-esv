# Lambda by perturbation stratum -- jeebench (k = 8)

`Lambda` is the judge-select selection likelihood ratio, estimated within the stratum.
The two `bar(...)` columns are the prior odds ratios favouring the majority in the most
frequent strong-vote and moderate-vote splits, also estimated within the stratum. Eq. (2) acts only where Lambda exceeds the bar, so a
stratum where that comparison flips is a stratum the pooled estimate decides wrongly.

## checker: gemma-3-12b-it

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 2.66 | 94.78 | 3.52 | no | no |
| original | 608 | 2.88 | 82.67 | 4.17 | no | no |
| perturbed/preserving | 282 | 2.37 | 225.00 | 3.89 | no | no |
| perturbed/breaking | 308 | 2.54 | 79.20 | 2.07 | no | YES |

## checker: gemma-3-27b-it

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 2.26 | 94.78 | 3.52 | no | no |
| original | 608 | 2.32 | 82.67 | 4.17 | no | no |
| perturbed/preserving | 282 | 2.05 | 225.00 | 3.89 | no | no |
| perturbed/breaking | 308 | 2.37 | 79.20 | 2.07 | no | YES |

## checker: gpt-oss-120b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 114.24 | 94.78 | 3.52 | YES | YES |
| original | 608 | 127.31 | 82.67 | 4.17 | YES | YES |
| perturbed/preserving | 282 | 406.50 | 225.00 | 3.89 | YES | YES |
| perturbed/breaking | 308 | 60.33 | 79.20 | 2.07 | no | YES |

## checker: gpt-oss-20b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 46.47 | 94.78 | 3.52 | no | YES |
| original | 608 | 51.45 | 82.67 | 4.17 | no | YES |
| perturbed/preserving | 282 | 80.26 | 225.00 | 3.89 | no | YES |
| perturbed/breaking | 308 | 28.88 | 79.20 | 2.07 | no | YES |

## checker: llama-3.1-8b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 2.05 | 94.78 | 3.52 | no | no |
| original | 608 | 1.94 | 82.67 | 4.17 | no | no |
| perturbed/preserving | 282 | 2.32 | 225.00 | 3.89 | no | no |
| perturbed/breaking | 308 | 2.03 | 79.20 | 2.07 | no | no |

## checker: llama-3.3-70b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 2.49 | 94.78 | 3.52 | no | no |
| original | 608 | 2.49 | 82.67 | 4.17 | no | no |
| perturbed/preserving | 282 | 2.49 | 225.00 | 3.89 | no | no |
| perturbed/breaking | 308 | 2.47 | 79.20 | 2.07 | no | YES |

## checker: mistral-small-3.2-24b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 2.46 | 94.78 | 3.52 | no | no |
| original | 608 | 2.54 | 82.67 | 4.17 | no | no |
| perturbed/preserving | 282 | 2.51 | 225.00 | 3.89 | no | no |
| perturbed/breaking | 308 | 2.25 | 79.20 | 2.07 | no | YES |

## checker: qwen3-14b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-2-1-1) | acts on 7-1? | acts on 4-2-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 1198 | 9.37 | 94.78 | 3.52 | no | YES |
| original | 608 | 10.11 | 82.67 | 4.17 | no | YES |
| perturbed/preserving | 282 | 12.62 | 225.00 | 3.89 | no | YES |
| perturbed/breaking | 308 | 6.34 | 79.20 | 2.07 | no | YES |
