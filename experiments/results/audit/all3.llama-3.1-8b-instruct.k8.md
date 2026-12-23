# Eq. (2) audit (checker `llama-3.1-8b-instruct`, k = 8, bar conditioned on split)

Offline re-scoring of stored records; no model calls. Dev pairs are < 60, test pairs >= 60. Every fit is **per benchmark**.

## jeebench

Solvers: gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4. Instances: 1543.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 39 | 88 | 127 |
| 6-2 | strong vote | 14 | 49 | 63 |
| 6-1-1 | strong vote | 23 | 41 | 64 |
| 5-3 | moderate vote | 6 | 17 | 23 |
| 5-2-1 | moderate vote | 22 | 40 | 62 |
| 5-1-1-1 | moderate vote | 10 | 26 | 36 |
| 4-3-1 | moderate vote | 16 | 45 | 61 |
| 4-2-2 | moderate vote | 9 | 18 | 27 |
| 4-2-1-1 | moderate vote | 28 | 35 | 63 |
| 4-1-1-1-1 | moderate vote | 16 | 23 | 39 |
| 4-4 | weak vote | 9 | 13 | 22 |
| 3-3-2 | weak vote | 6 | 14 | 20 |
| 3-3-1-1 | weak vote | 3 | 18 | 21 |
| 3-2-2-1 | weak vote | 11 | 35 | 46 |
| 3-2-1-1-1 | weak vote | 25 | 50 | 75 |
| 3-1-1-1-1-1 | weak vote | 15 | 27 | 42 |
| 2-2-2-2 | weak vote | 1 | 3 | 4 |
| 2-2-2-1-1 | weak vote | 7 | 13 | 20 |
| 2-2-1-1-1-1 | weak vote | 22 | 35 | 57 |
| 2-1-1-1-1-1-1 | weak vote | 23 | 59 | 82 |
| 1-1-1-1-1-1-1-1 | weak vote | 14 | 36 | 50 |
| ragged | ragged | 60 | 134 | 194 |

Gate closed (unanimous, no call): 345. Gate open: 1198.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 173.7 | 76.3 | 94.8 | 101/127 | 5/127 |
| 6-2 | strong vote | 0.7 | 3.0 | 2.1 | 29/63 | 18/63 |
| 6-1-1 | strong vote | 6.3 | 9.7 | 8.3 | 31/64 | 13/128 |
| 5-3 | moderate vote | 10.0 | 4.1 | 5.2 | 12/23 | 4/23 |
| 5-2-1 | moderate vote | 29.3 | 6.9 | 10.8 | 37/62 | 15/124 |
| 5-1-1-1 | moderate vote | 6.0 | 25.2 | 16.1 | 19/36 | 7/108 |
| 4-3-1 | moderate vote | 1.0 | 2.1 | 1.7 | 20/61 | 27/122 |
| 4-2-2 | moderate vote | 4.4 | 5.0 | 4.6 | 13/27 | 9/54 |
| 4-2-1-1 | moderate vote | 1.7 | 6.4 | 3.5 | 22/63 | 25/189 |
| 4-1-1-1-1 | moderate vote | 6.8 | 20.2 | 12.9 | 16/39 | 8/156 |
| 4-4 | weak vote | 0.1 | 1.9 | 0.6 | 8/22 | 11/22 |
| 3-3-2 | weak vote | 0.6 | 0.7 | 0.7 | 4/20 | 11/40 |
| 3-3-1-1 | weak vote | 16.0 | 5.4 | 6.2 | 10/21 | 8/63 |
| 3-2-2-1 | weak vote | 5.7 | 2.8 | 3.2 | 15/46 | 18/138 |
| 3-2-1-1-1 | weak vote | 1.0 | 3.0 | 2.3 | 13/75 | 25/300 |
| 3-1-1-1-1-1 | weak vote | 9.1 | 3.2 | 4.3 | 8/42 | 11/210 |
| 2-2-2-2 | weak vote | 0.0 | 0.0 | 0.0 | 0/4 | 4/12 |
| 2-2-2-1-1 | weak vote | 2.2 | 0.8 | 1.2 | 2/20 | 7/80 |
| 2-2-1-1-1-1 | weak vote | 1.3 | 2.4 | 2.0 | 8/57 | 22/285 |
| 2-1-1-1-1-1-1 | weak vote | 3.2 | 3.0 | 3.1 | 9/82 | 19/492 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | 2.8 | 2.0 | 3/50 | 11/350 |
| ragged | ragged | 2.0 | 4.0 | 3.2 | 63/194 | 65/502 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 60.7 | 52.8 | 54.8 |
| 2-vote over a 7-vote majority | 27.4 | 17.1 | 19.7 |
| 3-vote over a 7-vote majority | 13.4 | 10.1 | 11.0 |
| 4-vote over a 7-vote majority | 10.6 | 5.0 | 6.4 |
| 5-vote over a 7-vote majority | 2.9 | 3.3 | 3.1 |
| 6-vote over a 7-vote majority | 6.7 | 2.9 | 3.7 |
| 1-vote over a 6-vote majority | 9.0 | 18.1 | 14.7 |
| 2-vote over a 6-vote majority | 4.1 | 5.9 | 5.3 |
| 3-vote over a 6-vote majority | 2.0 | 3.5 | 2.9 |
| 4-vote over a 6-vote majority | 1.6 | 1.7 | 1.7 |
| 5-vote over a 6-vote majority | 0.4 | 1.1 | 0.8 |
| 1-vote over a 5-vote majority | 21.1 | 16.1 | 17.5 |
| 2-vote over a 5-vote majority | 9.5 | 5.2 | 6.3 |
| 3-vote over a 5-vote majority | 4.7 | 3.1 | 3.5 |
| 4-vote over a 5-vote majority | 3.7 | 1.5 | 2.0 |
| 1-vote over a 4-vote majority | 5.7 | 10.5 | 8.6 |
| 2-vote over a 4-vote majority | 2.6 | 3.4 | 3.1 |
| 3-vote over a 4-vote majority | 1.3 | 2.0 | 1.7 |
| 1-vote over a 3-vote majority | 4.5 | 5.2 | 5.0 |
| 2-vote over a 3-vote majority | 2.0 | 1.7 | 1.8 |
| 1-vote over a 2-vote majority | 2.2 | 3.1 | 2.8 |

## math500

Solvers: gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4. Instances: 1952.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 38 | 121 | 159 |
| 6-2 | strong vote | 9 | 42 | 51 |
| 6-1-1 | strong vote | 16 | 51 | 67 |
| 5-3 | moderate vote | 6 | 20 | 26 |
| 5-2-1 | moderate vote | 6 | 26 | 32 |
| 5-1-1-1 | moderate vote | 6 | 26 | 32 |
| 4-3-1 | moderate vote | 6 | 24 | 30 |
| 4-2-2 | moderate vote | 1 | 6 | 7 |
| 4-2-1-1 | moderate vote | 5 | 29 | 34 |
| 4-1-1-1-1 | moderate vote | 6 | 40 | 46 |
| 4-4 | weak vote | 2 | 5 | 7 |
| 3-3-2 | weak vote | 1 | 6 | 7 |
| 3-3-1-1 | weak vote | 5 | 9 | 14 |
| 3-2-2-1 | weak vote | 1 | 14 | 15 |
| 3-2-1-1-1 | weak vote | 11 | 42 | 53 |
| 3-1-1-1-1-1 | weak vote | 11 | 32 | 43 |
| 2-2-2-2 | weak vote | 1 | 2 | 3 |
| 2-2-2-1-1 | weak vote | 3 | 10 | 13 |
| 2-2-1-1-1-1 | weak vote | 10 | 40 | 50 |
| 2-1-1-1-1-1-1 | weak vote | 18 | 55 | 73 |
| 1-1-1-1-1-1-1-1 | weak vote | 26 | 69 | 95 |
| ragged | ragged | 7 | 32 | 39 |

Gate closed (unanimous, no call): 1056. Gate open: 896.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | inf | 917.1 | 1237.7 | 141/159 | 1/159 |
| 6-2 | strong vote | 64.0 | 26.8 | 29.9 | 39/51 | 5/51 |
| 6-1-1 | strong vote | 465.0 | 375.0 | 374.3 | 60/67 | 3/134 |
| 5-3 | moderate vote | 10.0 | 0.4 | 0.7 | 10/26 | 12/26 |
| 5-2-1 | moderate vote | 5.5 | 17.8 | 14.1 | 19/32 | 6/64 |
| 5-1-1-1 | moderate vote | 8.0 | 34.9 | 25.0 | 20/32 | 6/96 |
| 4-3-1 | moderate vote | 5.0 | 2.6 | 3.0 | 12/30 | 11/60 |
| 4-2-2 | moderate vote | 0.0 | 55.0 | 15.0 | 5/7 | 2/14 |
| 4-2-1-1 | moderate vote | inf | 4.2 | 5.8 | 14/34 | 11/102 |
| 4-1-1-1-1 | moderate vote | 46.0 | 26.7 | 28.6 | 26/46 | 8/184 |
| 4-4 | weak vote | 1.0 | 6.0 | 3.3 | 4/7 | 2/7 |
| 3-3-2 | weak vote | 0.0 | 2.5 | 1.5 | 2/7 | 3/14 |
| 3-3-1-1 | weak vote | 56.0 | 1.3 | 4.5 | 6/14 | 6/42 |
| 3-2-2-1 | weak vote | n/a | 6.0 | 7.4 | 8/15 | 6/45 |
| 3-2-1-1-1 | weak vote | 4.5 | 4.8 | 4.7 | 18/53 | 21/212 |
| 3-1-1-1-1-1 | weak vote | inf | 14.1 | 22.5 | 15/43 | 5/215 |
| 2-2-2-2 | weak vote | 0.0 | 0.0 | 0.0 | 0/3 | 2/9 |
| 2-2-2-1-1 | weak vote | 0.0 | 1.4 | 1.0 | 2/13 | 8/52 |
| 2-2-1-1-1-1 | weak vote | 2.9 | 3.9 | 3.6 | 11/50 | 18/250 |
| 2-1-1-1-1-1-1 | weak vote | 7.0 | 3.9 | 4.3 | 14/73 | 23/438 |
| 1-1-1-1-1-1-1-1 | weak vote | 1.2 | 0.5 | 0.7 | 2/95 | 19/665 |
| ragged | ragged | inf | 7.0 | 10.0 | 17/39 | 8/112 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 267.5 | 179.1 | 195.3 |
| 2-vote over a 7-vote majority | 39.3 | 35.5 | 36.3 |
| 3-vote over a 7-vote majority | 13.7 | 13.4 | 13.5 |
| 4-vote over a 7-vote majority | 6.5 | 8.2 | 7.9 |
| 5-vote over a 7-vote majority | 7.0 | 6.2 | 6.4 |
| 6-vote over a 7-vote majority | 0.7 | 1.6 | 1.4 |
| 1-vote over a 6-vote majority | 377.7 | 108.9 | 135.2 |
| 2-vote over a 6-vote majority | 55.5 | 21.6 | 25.1 |
| 3-vote over a 6-vote majority | 19.3 | 8.2 | 9.4 |
| 4-vote over a 6-vote majority | 9.2 | 5.0 | 5.5 |
| 5-vote over a 6-vote majority | 9.8 | 3.8 | 4.4 |
| 1-vote over a 5-vote majority | 38.5 | 28.9 | 30.7 |
| 2-vote over a 5-vote majority | 5.7 | 5.7 | 5.7 |
| 3-vote over a 5-vote majority | 2.0 | 2.2 | 2.1 |
| 4-vote over a 5-vote majority | 0.9 | 1.3 | 1.3 |
| 1-vote over a 4-vote majority | 40.9 | 21.9 | 24.6 |
| 2-vote over a 4-vote majority | 6.0 | 4.3 | 4.6 |
| 3-vote over a 4-vote majority | 2.1 | 1.6 | 1.7 |
| 1-vote over a 3-vote majority | 19.5 | 13.3 | 14.5 |
| 2-vote over a 3-vote majority | 2.9 | 2.6 | 2.7 |
| 1-vote over a 2-vote majority | 6.8 | 5.0 | 5.4 |

## gsm8k

Solvers: gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4. Instances: 1584.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 26 | 91 | 117 |
| 6-2 | strong vote | 10 | 36 | 46 |
| 6-1-1 | strong vote | 12 | 28 | 40 |
| 5-3 | moderate vote | 7 | 19 | 26 |
| 5-2-1 | moderate vote | 6 | 22 | 28 |
| 5-1-1-1 | moderate vote | 12 | 10 | 22 |
| 4-3-1 | moderate vote | 5 | 10 | 15 |
| 4-2-2 | moderate vote | 0 | 3 | 3 |
| 4-2-1-1 | moderate vote | 5 | 6 | 11 |
| 4-1-1-1-1 | moderate vote | 2 | 11 | 13 |
| 4-4 | weak vote | 5 | 7 | 12 |
| 3-3-1-1 | weak vote | 1 | 2 | 3 |
| 3-2-2-1 | weak vote | 1 | 3 | 4 |
| 3-2-1-1-1 | weak vote | 3 | 8 | 11 |
| 3-1-1-1-1-1 | weak vote | 7 | 3 | 10 |
| 2-2-2-1-1 | weak vote | 1 | 1 | 2 |
| 2-2-1-1-1-1 | weak vote | 3 | 4 | 7 |
| 2-1-1-1-1-1-1 | weak vote | 6 | 5 | 11 |
| 1-1-1-1-1-1-1-1 | weak vote | 2 | 2 | 4 |
| ragged | ragged | 0 | 7 | 7 |

Gate closed (unanimous, no call): 1192. Gate open: 392.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 92.0 | 94.5 | 93.6 | 105/117 | 10/117 |
| 6-2 | strong vote | 81.0 | 25.7 | 31.7 | 38/46 | 6/46 |
| 6-1-1 | strong vote | 69.0 | 330.0 | 183.9 | 33/40 | 2/80 |
| 5-3 | moderate vote | 1.9 | 14.1 | 7.5 | 18/26 | 6/26 |
| 5-2-1 | moderate vote | n/a | 210.0 | 351.0 | 26/28 | 2/56 |
| 5-1-1-1 | moderate vote | 33.0 | 116.0 | 52.7 | 17/22 | 4/66 |
| 4-3-1 | moderate vote | 1.6 | 36.0 | 10.0 | 10/15 | 5/30 |
| 4-2-2 | moderate vote | n/a | 1.0 | 1.0 | 1/3 | 2/6 |
| 4-2-1-1 | moderate vote | 9.8 | 16.0 | 12.7 | 7/11 | 4/33 |
| 4-1-1-1-1 | moderate vote | 0.0 | 36.4 | 15.0 | 8/13 | 5/52 |
| 4-4 | weak vote | 0.2 | 8.0 | 1.4 | 5/12 | 4/12 |
| 3-3-1-1 | weak vote | 0.0 | 5.0 | 1.8 | 1/3 | 2/9 |
| 3-2-2-1 | weak vote | inf | 16.0 | 11.0 | 2/4 | 1/12 |
| 3-2-1-1-1 | weak vote | 5.5 | 45.0 | 23.9 | 7/11 | 3/44 |
| 3-1-1-1-1-1 | weak vote | 45.3 | 7.0 | 24.0 | 5/10 | 2/50 |
| 2-2-2-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/2 | 2/8 |
| 2-2-1-1-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/7 | 6/35 |
| 2-1-1-1-1-1-1 | weak vote | 3.4 | 9.3 | 5.8 | 3/11 | 4/66 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | inf | 0.0 | 0/4 | 1/28 |
| ragged | ragged | n/a | inf | inf | 4/7 | 0/11 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 126.8 | 120.1 | 124.9 |
| 2-vote over a 7-vote majority | 31.6 | 75.4 | 57.1 |
| 3-vote over a 7-vote majority | 9.8 | 20.7 | 16.2 |
| 4-vote over a 7-vote majority | 11.1 | 6.4 | 7.8 |
| 5-vote over a 7-vote majority | 3.0 | 1.7 | 2.1 |
| 6-vote over a 7-vote majority | 1.7 | 2.0 | 1.9 |
| 1-vote over a 6-vote majority | 74.4 | 60.4 | 65.1 |
| 2-vote over a 6-vote majority | 18.6 | 37.9 | 29.8 |
| 3-vote over a 6-vote majority | 5.7 | 10.4 | 8.4 |
| 4-vote over a 6-vote majority | 6.5 | 3.2 | 4.1 |
| 5-vote over a 6-vote majority | 1.8 | 0.8 | 1.1 |
| 1-vote over a 5-vote majority | 42.5 | 72.5 | 59.0 |
| 2-vote over a 5-vote majority | 10.6 | 45.5 | 27.0 |
| 3-vote over a 5-vote majority | 3.3 | 12.5 | 7.6 |
| 4-vote over a 5-vote majority | 3.7 | 3.9 | 3.7 |
| 1-vote over a 4-vote majority | 11.4 | 18.7 | 16.1 |
| 2-vote over a 4-vote majority | 2.9 | 11.8 | 7.3 |
| 3-vote over a 4-vote majority | 0.9 | 3.2 | 2.1 |
| 1-vote over a 3-vote majority | 13.0 | 5.8 | 7.7 |
| 2-vote over a 3-vote majority | 3.2 | 3.6 | 3.5 |
| 1-vote over a 2-vote majority | 4.0 | 1.6 | 2.2 |

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| gsm8k | dev | 100 | 289 | 1.2 | 1.4 | 2.5 |  | 57 |
| gsm8k | test | 261 | 529 | 1.8 | 2.1 | 2.7 |  | 117 |
| gsm8k | all | 361 | 818 | 1.5 | 1.7 | 2.7 | [2.2, 3.2] | 174 |
| jeebench | dev | 237 | 1296 | 1.9 | 2.1 | 2.0 |  | 257 |
| jeebench | test | 549 | 2704 | 1.3 | 1.5 | 2.1 |  | 533 |
| jeebench | all | 786 | 4000 | 1.5 | 1.7 | 2.0 | [1.8, 2.3] | 790 |
| math500 | dev | 135 | 726 | 1.0 | 1.2 | 2.5 |  | 126 |
| math500 | test | 496 | 2490 | 1.5 | 1.5 | 2.9 |  | 436 |
| math500 | all | 631 | 3216 | 1.4 | 1.4 | 2.8 | [2.4, 3.2] | 562 |
| pooled (diagnostic only) | dev | 472 | 2311 | 1.5 | 1.7 | 2.2 |  | 440 |
| pooled (diagnostic only) | test | 1306 | 5723 | 1.4 | 1.5 | 2.5 |  | 1086 |
| pooled (diagnostic only) | all | 1778 | 8034 | 1.4 | 1.6 | 2.5 | [2.3, 2.7] | 1526 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 217 | 25 | 158 | -133 | 0.000 |
| moderate vote | licensed | 46 | 15 | 15 | +0 | 1.000 |
| moderate vote | NOT licensed | 267 | 39 | 133 | -94 | 0.000 |
| weak vote | licensed | 164 | 25 | 13 | +12 | 0.073 |
| weak vote | NOT licensed | 366 | 30 | 92 | -62 | 0.000 |
| ragged | NOT licensed | 141 | 27 | 38 | -11 | 0.215 |
| **all buckets** | **licensed** | 210 | 40 | 28 | **+12** | 0.182 |
| **all buckets** | **NOT licensed** | 991 | 121 | 421 | **-300** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 92 | 9 | 70 | -61 | 0.000 |
| moderate vote | licensed | 3 | 1 | 1 | +0 | 1.000 |
| moderate vote | NOT licensed | 130 | 25 | 73 | -48 | 0.000 |
| weak vote | licensed | 39 | 6 | 4 | +2 | 0.754 |
| weak vote | NOT licensed | 177 | 15 | 38 | -23 | 0.002 |
| ragged | NOT licensed | 63 | 8 | 22 | -14 | 0.016 |
| **all buckets** | **licensed** | 42 | 7 | 5 | **+2** | 0.774 |
| **all buckets** | **NOT licensed** | 462 | 57 | 203 | **-146** | 0.000 |

### A4: CVS accuracy (5079 scored; 210/1201 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3577/5079 (70.4%) | 64 | 208 | -144 | 0.000 |
| Judge-select | 3433/5079 (67.6%) | 161 | 449 | -288 | 0.000 |
| CVS (licensed selection) | 3733/5079 (73.5%) | 40 | 28 | +12 | 0.182 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 236 | 80 | 0.000 |
| CVS vs Judge-select | 421 | 121 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1443/1584 (91.1%) | 6 | 24 | -18 | 0.001 |
| Judge-select | 1385/1584 (87.4%) | 24 | 100 | -76 | 0.000 |
| CVS (licensed selection) | 1462/1584 (92.3%) | 5 | 4 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 15 | 8 | 0.210 |
| CVS vs ESV v3 (strict SOUND) | 28 | 9 | 0.003 |
| CVS vs Judge-select | 96 | 19 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 722/1543 (46.8%) | 40 | 90 | -50 | 0.000 |
| Judge-select | 680/1543 (44.1%) | 82 | 174 | -92 | 0.000 |
| CVS (licensed selection) | 773/1543 (50.1%) | 21 | 20 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 103 | 52 | 0.000 |
| CVS vs Judge-select | 154 | 61 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1412/1952 (72.3%) | 18 | 94 | -76 | 0.000 |
| Judge-select | 1368/1952 (70.1%) | 55 | 175 | -120 | 0.000 |
| CVS (licensed selection) | 1498/1952 (76.7%) | 14 | 4 | +10 | 0.031 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 67 | 42 | 0.021 |
| CVS vs ESV v3 (strict SOUND) | 105 | 19 | 0.000 |
| CVS vs Judge-select | 171 | 41 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 10 | 0 | 8 | -8 | 0.008 |
| strong vote | NOT licensed | 207 | 25 | 150 | -125 | 0.000 |
| moderate vote | licensed | 50 | 14 | 21 | -7 | 0.311 |
| moderate vote | NOT licensed | 263 | 40 | 127 | -87 | 0.000 |
| weak vote | licensed | 147 | 19 | 18 | +1 | 1.000 |
| weak vote | NOT licensed | 383 | 36 | 87 | -51 | 0.000 |
| ragged | NOT licensed | 141 | 27 | 38 | -11 | 0.215 |
| **all buckets** | **licensed** | 207 | 33 | 47 | **-14** | 0.146 |
| **all buckets** | **NOT licensed** | 994 | 128 | 402 | **-274** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 92 | 9 | 70 | -61 | 0.000 |
| moderate vote | licensed | 7 | 1 | 5 | -4 | 0.219 |
| moderate vote | NOT licensed | 126 | 25 | 69 | -44 | 0.000 |
| weak vote | licensed | 40 | 6 | 5 | +1 | 1.000 |
| weak vote | NOT licensed | 176 | 15 | 37 | -22 | 0.003 |
| ragged | NOT licensed | 63 | 8 | 22 | -14 | 0.016 |
| **all buckets** | **licensed** | 47 | 7 | 10 | **-3** | 0.629 |
| **all buckets** | **NOT licensed** | 457 | 57 | 198 | **-141** | 0.000 |

### A4: CVS accuracy (5079 scored; 207/1201 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3577/5079 (70.4%) | 64 | 208 | -144 | 0.000 |
| Judge-select | 3433/5079 (67.6%) | 161 | 449 | -288 | 0.000 |
| CVS (licensed selection) | 3707/5079 (73.0%) | 33 | 47 | -14 | 0.146 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 231 | 101 | 0.000 |
| CVS vs Judge-select | 402 | 128 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1443/1584 (91.1%) | 6 | 24 | -18 | 0.001 |
| Judge-select | 1385/1584 (87.4%) | 24 | 100 | -76 | 0.000 |
| CVS (licensed selection) | 1460/1584 (92.2%) | 3 | 4 | -1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 14 | 9 | 0.405 |
| CVS vs ESV v3 (strict SOUND) | 27 | 10 | 0.008 |
| CVS vs Judge-select | 96 | 21 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 722/1543 (46.8%) | 40 | 90 | -50 | 0.000 |
| Judge-select | 680/1543 (44.1%) | 82 | 174 | -92 | 0.000 |
| CVS (licensed selection) | 759/1543 (49.2%) | 16 | 29 | -13 | 0.072 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 100 | 63 | 0.005 |
| CVS vs Judge-select | 145 | 66 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1412/1952 (72.3%) | 18 | 94 | -76 | 0.000 |
| Judge-select | 1368/1952 (70.1%) | 55 | 175 | -120 | 0.000 |
| CVS (licensed selection) | 1488/1952 (76.2%) | 14 | 14 | +0 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 61 | 46 | 0.176 |
| CVS vs ESV v3 (strict SOUND) | 104 | 28 | 0.000 |
| CVS vs Judge-select | 161 | 41 | 0.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 17 | 5 | 7 | -2 | 0.774 |
| strong vote | NOT licensed | 143 | 14 | 112 | -98 | 0.000 |
| moderate vote | licensed | 60 | 16 | 28 | -12 | 0.096 |
| moderate vote | NOT licensed | 159 | 26 | 80 | -54 | 0.000 |
| weak vote | licensed | 139 | 16 | 20 | -4 | 0.618 |
| weak vote | NOT licensed | 241 | 22 | 58 | -36 | 0.000 |
| ragged | licensed | 74 | 13 | 16 | -3 | 0.711 |
| ragged | NOT licensed | 25 | 4 | 10 | -6 | 0.180 |
| **all buckets** | **licensed** | 290 | 50 | 71 | **-21** | 0.069 |
| **all buckets** | **NOT licensed** | 568 | 66 | 260 | **-194** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 6 | 3 | 2 | +1 | 1.000 |
| strong vote | NOT licensed | 64 | 3 | 51 | -48 | 0.000 |
| moderate vote | licensed | 19 | 5 | 7 | -2 | 0.774 |
| moderate vote | NOT licensed | 80 | 14 | 47 | -33 | 0.000 |
| weak vote | licensed | 52 | 10 | 8 | +2 | 0.815 |
| weak vote | NOT licensed | 110 | 6 | 28 | -22 | 0.000 |
| ragged | licensed | 37 | 4 | 12 | -8 | 0.077 |
| ragged | NOT licensed | 8 | 0 | 4 | -4 | 0.125 |
| **all buckets** | **licensed** | 114 | 22 | 29 | **-7** | 0.401 |
| **all buckets** | **NOT licensed** | 262 | 23 | 130 | **-107** | 0.000 |

### A4: CVS accuracy (3640 scored; 290/858 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2570/3640 (70.6%) | 45 | 159 | -114 | 0.000 |
| Judge-select | 2469/3640 (67.8%) | 116 | 331 | -215 | 0.000 |
| CVS (licensed selection) | 2663/3640 (73.2%) | 50 | 71 | -21 | 0.069 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 185 | 92 | 0.000 |
| CVS vs Judge-select | 260 | 66 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 1015/1104 (91.9%) | 4 | 15 | -11 | 0.019 |
| Judge-select | 967/1104 (87.6%) | 18 | 77 | -59 | 0.000 |
| CVS (licensed selection) | 1017/1104 (92.1%) | 7 | 16 | -9 | 0.093 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 12 | 18 | 0.362 |
| CVS vs ESV v3 (strict SOUND) | 18 | 16 | 0.864 |
| CVS vs Judge-select | 61 | 11 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 511/1064 (48.0%) | 25 | 69 | -44 | 0.000 |
| Judge-select | 481/1064 (45.2%) | 51 | 125 | -74 | 0.000 |
| CVS (licensed selection) | 542/1064 (50.9%) | 36 | 49 | -13 | 0.193 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 87 | 56 | 0.012 |
| CVS vs Judge-select | 76 | 15 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1044/1472 (70.9%) | 16 | 75 | -59 | 0.000 |
| Judge-select | 1021/1472 (69.4%) | 47 | 129 | -82 | 0.000 |
| CVS (licensed selection) | 1104/1472 (75.0%) | 7 | 6 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 42 | 36 | 0.572 |
| CVS vs ESV v3 (strict SOUND) | 80 | 20 | 0.000 |
| CVS vs Judge-select | 123 | 40 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 215 | 495 | 0/215 (0.0%) | 0/495 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 23 | 74 | 0/23 (0.0%) | 0/74 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 58 | 131 | 0/58 (0.0%) | 0/131 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 41 | 65 | 40/41 (97.6%) | 52/65 (80.0%) | 1.2 |
| gsm8k | SOUND, flagged | 16 | 22 | 0/16 (0.0%) | 0/22 (0.0%) | n/a |
| gsm8k | unreadable | 8 | 31 | 0/8 (0.0%) | 0/31 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 411 | 2182 | 0/411 (0.0%) | 0/2182 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 34 | 197 | 0/34 (0.0%) | 0/197 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 88 | 537 | 0/88 (0.0%) | 0/537 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 119 | 387 | 104/119 (87.4%) | 315/387 (81.4%) | 1.1 |
| jeebench | SOUND, flagged | 43 | 163 | 0/43 (0.0%) | 0/163 (0.0%) | n/a |
| jeebench | unreadable | 91 | 534 | 0/91 (0.0%) | 0/534 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 338 | 1953 | 0/338 (0.0%) | 0/1953 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 42 | 189 | 0/42 (0.0%) | 0/189 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 116 | 527 | 0/116 (0.0%) | 0/527 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 77 | 296 | 70/77 (90.9%) | 248/296 (83.8%) | 1.1 |
| math500 | SOUND, flagged | 34 | 109 | 0/34 (0.0%) | 0/109 (0.0%) | n/a |
| math500 | unreadable | 24 | 142 | 0/24 (0.0%) | 0/142 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 964 | 4630 | 0/964 (0.0%) | 0/4630 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 99 | 460 | 0/99 (0.0%) | 0/460 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 262 | 1195 | 0/262 (0.0%) | 0/1195 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 237 | 748 | 214/237 (90.3%) | 615/748 (82.2%) | 1.1 |
| pooled | SOUND, flagged | 93 | 294 | 0/93 (0.0%) | 0/294 (0.0%) | n/a |
| pooled | unreadable | 123 | 707 | 0/123 (0.0%) | 0/707 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 215 | 495 | 122/215 (56.7%) | 87/495 (17.6%) | 3.2 |
| gsm8k | FLAWED, step or fact | 23 | 74 | 7/23 (30.4%) | 20/74 (27.0%) | 1.1 |
| gsm8k | FLAWED, unlocalised | 58 | 131 | 33/58 (56.9%) | 30/131 (22.9%) | 2.5 |
| gsm8k | SOUND, 0 flags | 41 | 65 | 30/41 (73.2%) | 26/65 (40.0%) | 1.8 |
| gsm8k | SOUND, flagged | 16 | 22 | 9/16 (56.2%) | 7/22 (31.8%) | 1.8 |
| gsm8k | unreadable | 8 | 31 | 4/8 (50.0%) | 4/31 (12.9%) | 3.9 |
| jeebench | FLAWED, step + fact | 411 | 2182 | 155/411 (37.7%) | 355/2182 (16.3%) | 2.3 |
| jeebench | FLAWED, step or fact | 34 | 197 | 19/34 (55.9%) | 34/197 (17.3%) | 3.2 |
| jeebench | FLAWED, unlocalised | 88 | 537 | 33/88 (37.5%) | 108/537 (20.1%) | 1.9 |
| jeebench | SOUND, 0 flags | 119 | 387 | 58/119 (48.7%) | 137/387 (35.4%) | 1.4 |
| jeebench | SOUND, flagged | 43 | 163 | 27/43 (62.8%) | 59/163 (36.2%) | 1.7 |
| jeebench | unreadable | 91 | 534 | 26/91 (28.6%) | 97/534 (18.2%) | 1.6 |
| math500 | FLAWED, step + fact | 338 | 1953 | 146/338 (43.2%) | 273/1953 (14.0%) | 3.1 |
| math500 | FLAWED, step or fact | 42 | 189 | 23/42 (54.8%) | 31/189 (16.4%) | 3.3 |
| math500 | FLAWED, unlocalised | 116 | 527 | 57/116 (49.1%) | 89/527 (16.9%) | 2.9 |
| math500 | SOUND, 0 flags | 77 | 296 | 47/77 (61.0%) | 105/296 (35.5%) | 1.7 |
| math500 | SOUND, flagged | 34 | 109 | 23/34 (67.6%) | 36/109 (33.0%) | 2.0 |
| math500 | unreadable | 24 | 142 | 10/24 (41.7%) | 28/142 (19.7%) | 2.1 |
| pooled | FLAWED, step + fact | 964 | 4630 | 423/964 (43.9%) | 715/4630 (15.4%) | 2.8 |
| pooled | FLAWED, step or fact | 99 | 460 | 49/99 (49.5%) | 85/460 (18.5%) | 2.7 |
| pooled | FLAWED, unlocalised | 262 | 1195 | 123/262 (46.9%) | 227/1195 (19.0%) | 2.5 |
| pooled | SOUND, 0 flags | 237 | 748 | 135/237 (57.0%) | 268/748 (35.8%) | 1.6 |
| pooled | SOUND, flagged | 93 | 294 | 59/93 (63.4%) | 102/294 (34.7%) | 1.8 |
| pooled | unreadable | 123 | 707 | 40/123 (32.5%) | 129/707 (18.2%) | 1.8 |
