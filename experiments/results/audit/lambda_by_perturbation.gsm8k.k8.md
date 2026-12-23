# Lambda by perturbation stratum -- gsm8k (k = 8)

`Lambda` is the judge-select selection likelihood ratio, estimated within the stratum.
The two `bar(...)` columns are the prior odds ratios favouring the majority in the most
frequent strong-vote and moderate-vote splits, also estimated within the stratum. Eq. (2) acts only where Lambda exceeds the bar, so a
stratum where that comparison flips is a stratum the pooled estimate decides wrongly.

## checker: gemma-3-12b-it

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 5.70 | 93.63 | 351.00 | no | no |
| original | 175 | 4.22 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 6.23 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 7.79 | 82.67 | 171.00 | no | no |

## checker: gemma-3-27b-it

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 7.53 | 93.63 | 351.00 | no | no |
| original | 175 | 6.74 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 13.26 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 6.89 | 82.67 | 171.00 | no | no |

## checker: gpt-oss-120b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 20.15 | 93.63 | 351.00 | no | no |
| original | 175 | 10.44 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 14.91 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 174.99 | 82.67 | 171.00 | YES | YES |

## checker: gpt-oss-20b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 14.07 | 93.63 | 351.00 | no | no |
| original | 175 | 8.06 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 12.82 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 38.89 | 82.67 | 171.00 | no | no |

## checker: llama-3.1-8b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 2.67 | 93.63 | 351.00 | no | no |
| original | 175 | 2.75 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 2.19 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 2.76 | 82.67 | 171.00 | no | no |

## checker: llama-3.3-70b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 6.20 | 93.63 | 351.00 | no | no |
| original | 175 | 4.98 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 7.17 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 7.40 | 82.67 | 171.00 | no | no |

## checker: mistral-small-3.2-24b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 6.04 | 93.63 | 351.00 | no | no |
| original | 175 | 4.92 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 6.91 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 7.14 | 82.67 | 171.00 | no | no |

## checker: qwen3-14b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 392 | 13.60 | 93.63 | 351.00 | no | no |
| original | 175 | 8.65 | 76.00 | - | no | - |
| perturbed/preserving | 70 | 15.16 | 324.00 | 55.00 | no | no |
| perturbed/breaking | 147 | 24.01 | 82.67 | 171.00 | no | no |
