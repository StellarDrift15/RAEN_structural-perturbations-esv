# Lambda by perturbation stratum -- math500 (k = 8)

`Lambda` is the judge-select selection likelihood ratio, estimated within the stratum.
The two `bar(...)` columns are the prior odds ratios favouring the majority in the most
frequent strong-vote and moderate-vote splits, also estimated within the stratum. Eq. (2) acts only where Lambda exceeds the bar, so a
stratum where that comparison flips is a stratum the pooled estimate decides wrongly.

## checker: gemma-3-12b-it

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 6.67 | 1237.67 | 28.60 | no | no |
| original | 435 | 6.99 | inf | 51.67 | no | no |
| perturbed/preserving | 194 | 7.71 | inf | 10.71 | no | no |
| perturbed/breaking | 267 | 5.59 | 272.33 | 28.50 | no | no |

## checker: gemma-3-27b-it

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 6.53 | 1237.67 | 28.60 | no | no |
| original | 435 | 6.51 | inf | 51.67 | no | no |
| perturbed/preserving | 194 | 8.44 | inf | 10.71 | no | no |
| perturbed/breaking | 267 | 5.50 | 272.33 | 28.50 | no | no |

## checker: gemma-3-4b-it

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 657 | 2.90 | 1753.75 | 51.75 | no | no |
| original | 325 | 3.22 | inf | 70.00 | no | no |
| perturbed/preserving | 138 | 2.83 | - | 21.25 | - | no |
| perturbed/breaking | 194 | 2.48 | 362.67 | 93.00 | no | no |

## checker: gpt-oss-120b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 89.83 | 1237.67 | 28.60 | no | YES |
| original | 435 | 65.97 | inf | 51.67 | no | YES |
| perturbed/preserving | 194 | 92.28 | inf | 10.71 | no | YES |
| perturbed/breaking | 267 | 187.91 | 272.33 | 28.50 | no | YES |

## checker: gpt-oss-20b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 56.26 | 1237.67 | 28.60 | no | YES |
| original | 435 | 47.59 | inf | 51.67 | no | no |
| perturbed/preserving | 194 | 70.73 | inf | 10.71 | no | YES |
| perturbed/breaking | 267 | 65.84 | 272.33 | 28.50 | no | YES |

## checker: granite-4.2-8b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 828 | 100.09 | 721.00 | 28.60 | no | YES |
| original | 399 | 88.47 | inf | 51.67 | no | YES |
| perturbed/preserving | 184 | 107.75 | inf | 10.71 | no | YES |
| perturbed/breaking | 245 | 116.29 | 144.00 | 28.50 | no | YES |

## checker: llama-3.1-8b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 2.78 | 1237.67 | 28.60 | no | no |
| original | 435 | 2.82 | inf | 51.67 | no | no |
| perturbed/preserving | 194 | 3.17 | inf | 10.71 | no | no |
| perturbed/breaking | 267 | 2.41 | 272.33 | 28.50 | no | no |

## checker: llama-3.3-70b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 4.86 | 1237.67 | 28.60 | no | no |
| original | 435 | 4.77 | inf | 51.67 | no | no |
| perturbed/preserving | 194 | 6.19 | inf | 10.71 | no | no |
| perturbed/breaking | 267 | 4.16 | 272.33 | 28.50 | no | no |

## checker: mistral-nemo

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(5-2-1) | acts on 7-1? | acts on 5-2-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 466 | 2.63 | 682.35 | 12.00 | no | no |
| original | 220 | 2.70 | inf | 5.28 | no | no |
| perturbed/preserving | 95 | 2.59 | inf | 11.00 | no | no |
| perturbed/breaking | 151 | 2.54 | 230.40 | inf | no | no |

## checker: mistral-small-3.2-24b-instruct

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 5.27 | 1237.67 | 28.60 | no | no |
| original | 435 | 5.43 | inf | 51.67 | no | no |
| perturbed/preserving | 194 | 6.23 | inf | 10.71 | no | no |
| perturbed/breaking | 267 | 4.40 | 272.33 | 28.50 | no | no |

## checker: phi-4

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 735 | 5.14 | inf | 34.73 | no | no |
| original | 361 | 5.40 | inf | 146.71 | no | no |
| perturbed/preserving | 165 | 5.31 | inf | 10.71 | no | no |
| perturbed/breaking | 209 | 4.56 | inf | 25.00 | no | no |

## checker: qwen3-14b

| stratum | gate-open n | Lambda(judge) | bar(7-1) | bar(4-1-1-1-1) | acts on 7-1? | acts on 4-1-1-1-1? |
|---|---|---|---|---|---|---|
| ALL (pooled) | 896 | 28.51 | 1237.67 | 28.60 | no | no |
| original | 435 | 24.78 | inf | 51.67 | no | no |
| perturbed/preserving | 194 | 62.42 | inf | 10.71 | no | YES |
| perturbed/breaking | 267 | 25.03 | 272.33 | 28.50 | no | no |
