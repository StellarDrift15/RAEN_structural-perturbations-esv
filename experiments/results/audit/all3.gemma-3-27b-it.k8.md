# Eq. (2) audit (checker `gemma-3-27b-it`, k = 8, bar conditioned on split)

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
| gsm8k | dev | 100 | 289 | 2.7 | 5.4 | 5.5 |  | 37 |
| gsm8k | test | 261 | 529 | 3.2 | 5.2 | 8.8 |  | 50 |
| gsm8k | all | 361 | 818 | 3.0 | 5.3 | 7.5 | [5.8, 10.1] | 87 |
| jeebench | dev | 237 | 1296 | 1.7 | 1.9 | 1.9 |  | 225 |
| jeebench | test | 549 | 2704 | 1.6 | 2.0 | 2.4 |  | 465 |
| jeebench | all | 786 | 4000 | 1.6 | 2.0 | 2.3 | [1.9, 2.6] | 690 |
| math500 | dev | 135 | 726 | 2.5 | 3.8 | 6.3 |  | 79 |
| math500 | test | 496 | 2490 | 3.0 | 4.6 | 6.6 |  | 259 |
| math500 | all | 631 | 3216 | 2.9 | 4.4 | 6.5 | [5.6, 7.6] | 338 |
| pooled (diagnostic only) | dev | 472 | 2311 | 2.3 | 3.1 | 3.5 |  | 341 |
| pooled (diagnostic only) | test | 1306 | 5723 | 2.6 | 3.7 | 4.5 |  | 774 |
| pooled (diagnostic only) | all | 1778 | 8034 | 2.5 | 3.5 | 4.2 | [3.8, 4.6] | 1115 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 23 | 5 | 10 | -5 | 0.302 |
| strong vote | NOT licensed | 159 | 21 | 111 | -90 | 0.000 |
| moderate vote | licensed | 87 | 36 | 22 | +14 | 0.087 |
| moderate vote | NOT licensed | 190 | 45 | 77 | -32 | 0.005 |
| weak vote | licensed | 289 | 81 | 31 | +50 | 0.000 |
| weak vote | NOT licensed | 204 | 32 | 45 | -13 | 0.171 |
| ragged | NOT licensed | 119 | 27 | 31 | -4 | 0.694 |
| **all buckets** | **licensed** | 399 | 122 | 63 | **+59** | 0.000 |
| **all buckets** | **NOT licensed** | 672 | 125 | 264 | **-139** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 144 | 17 | 114 | -97 | 0.000 |
| moderate vote | licensed | 36 | 14 | 11 | +3 | 0.690 |
| moderate vote | NOT licensed | 143 | 27 | 69 | -42 | 0.000 |
| weak vote | licensed | 128 | 24 | 16 | +8 | 0.268 |
| weak vote | NOT licensed | 155 | 25 | 40 | -15 | 0.082 |
| ragged | NOT licensed | 81 | 19 | 24 | -5 | 0.542 |
| **all buckets** | **licensed** | 164 | 38 | 27 | **+11** | 0.215 |
| **all buckets** | **NOT licensed** | 523 | 88 | 247 | **-159** | 0.000 |

### A4: CVS accuracy (5079 scored; 399/1071 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3573/5079 (70.3%) | 126 | 274 | -148 | 0.000 |
| Judge-select | 3641/5079 (71.7%) | 247 | 327 | -80 | 0.001 |
| CVS (licensed selection) | 3780/5079 (74.4%) | 122 | 63 | +59 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 332 | 125 | 0.000 |
| CVS vs Judge-select | 264 | 125 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1440/1584 (90.9%) | 20 | 41 | -21 | 0.010 |
| Judge-select | 1464/1584 (92.4%) | 34 | 31 | +3 | 0.804 |
| CVS (licensed selection) | 1466/1584 (92.6%) | 13 | 8 | +5 | 0.383 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 21 | 10 | 0.071 |
| CVS vs ESV v3 (strict SOUND) | 49 | 23 | 0.003 |
| CVS vs Judge-select | 23 | 21 | 0.880 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 698/1543 (45.2%) | 61 | 135 | -74 | 0.000 |
| Judge-select | 681/1543 (44.1%) | 112 | 203 | -91 | 0.000 |
| CVS (licensed selection) | 778/1543 (50.4%) | 37 | 31 | +6 | 0.545 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 151 | 71 | 0.000 |
| CVS vs Judge-select | 172 | 75 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1435/1952 (73.5%) | 45 | 98 | -53 | 0.000 |
| Judge-select | 1496/1952 (76.6%) | 101 | 93 | +8 | 0.615 |
| CVS (licensed selection) | 1536/1952 (78.7%) | 72 | 24 | +48 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 95 | 32 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 132 | 31 | 0.000 |
| CVS vs Judge-select | 69 | 29 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 18 | 0 | 10 | -10 | 0.002 |
| strong vote | NOT licensed | 164 | 26 | 111 | -85 | 0.000 |
| moderate vote | licensed | 77 | 30 | 22 | +8 | 0.332 |
| moderate vote | NOT licensed | 200 | 51 | 77 | -26 | 0.027 |
| weak vote | licensed | 297 | 79 | 44 | +35 | 0.002 |
| weak vote | NOT licensed | 196 | 34 | 32 | +2 | 0.902 |
| ragged | NOT licensed | 119 | 27 | 31 | -4 | 0.694 |
| **all buckets** | **licensed** | 392 | 109 | 76 | **+33** | 0.018 |
| **all buckets** | **NOT licensed** | 679 | 138 | 251 | **-113** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 144 | 17 | 114 | -97 | 0.000 |
| moderate vote | licensed | 36 | 14 | 11 | +3 | 0.690 |
| moderate vote | NOT licensed | 143 | 27 | 69 | -42 | 0.000 |
| weak vote | licensed | 119 | 21 | 26 | -5 | 0.560 |
| weak vote | NOT licensed | 164 | 28 | 30 | -2 | 0.896 |
| ragged | NOT licensed | 81 | 19 | 24 | -5 | 0.542 |
| **all buckets** | **licensed** | 155 | 35 | 37 | **-2** | 0.906 |
| **all buckets** | **NOT licensed** | 532 | 91 | 237 | **-146** | 0.000 |

### A4: CVS accuracy (5079 scored; 392/1071 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3573/5079 (70.3%) | 126 | 274 | -148 | 0.000 |
| Judge-select | 3641/5079 (71.7%) | 247 | 327 | -80 | 0.001 |
| CVS (licensed selection) | 3754/5079 (73.9%) | 109 | 76 | +33 | 0.018 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 317 | 136 | 0.000 |
| CVS vs Judge-select | 251 | 138 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1440/1584 (90.9%) | 20 | 41 | -21 | 0.010 |
| Judge-select | 1464/1584 (92.4%) | 34 | 31 | +3 | 0.804 |
| CVS (licensed selection) | 1461/1584 (92.2%) | 8 | 8 | +0 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 17 | 11 | 0.345 |
| CVS vs ESV v3 (strict SOUND) | 45 | 24 | 0.015 |
| CVS vs Judge-select | 23 | 26 | 0.775 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 698/1543 (45.2%) | 61 | 135 | -74 | 0.000 |
| Judge-select | 681/1543 (44.1%) | 112 | 203 | -91 | 0.000 |
| CVS (licensed selection) | 766/1543 (49.6%) | 33 | 39 | -6 | 0.556 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 145 | 77 | 0.000 |
| CVS vs Judge-select | 164 | 79 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1435/1952 (73.5%) | 45 | 98 | -53 | 0.000 |
| Judge-select | 1496/1952 (76.6%) | 101 | 93 | +8 | 0.615 |
| CVS (licensed selection) | 1527/1952 (78.2%) | 68 | 29 | +39 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 88 | 34 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 127 | 35 | 0.000 |
| CVS vs Judge-select | 64 | 33 | 0.002 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 17 | 4 | 8 | -4 | 0.388 |
| strong vote | NOT licensed | 110 | 15 | 73 | -58 | 0.000 |
| moderate vote | licensed | 79 | 29 | 25 | +4 | 0.683 |
| moderate vote | NOT licensed | 110 | 31 | 39 | -8 | 0.403 |
| weak vote | licensed | 197 | 43 | 29 | +14 | 0.125 |
| weak vote | NOT licensed | 154 | 37 | 29 | +8 | 0.389 |
| ragged | NOT licensed | 88 | 19 | 23 | -4 | 0.644 |
| **all buckets** | **licensed** | 293 | 76 | 62 | **+14** | 0.268 |
| **all buckets** | **NOT licensed** | 462 | 102 | 164 | **-62** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 5 | 2 | 1 | +1 | 1.000 |
| strong vote | NOT licensed | 84 | 9 | 69 | -60 | 0.000 |
| moderate vote | licensed | 36 | 10 | 15 | -5 | 0.424 |
| moderate vote | NOT licensed | 100 | 23 | 45 | -22 | 0.010 |
| weak vote | licensed | 93 | 18 | 14 | +4 | 0.597 |
| weak vote | NOT licensed | 112 | 18 | 30 | -12 | 0.111 |
| ragged | NOT licensed | 57 | 12 | 17 | -5 | 0.458 |
| **all buckets** | **licensed** | 134 | 30 | 30 | **+0** | 1.000 |
| **all buckets** | **NOT licensed** | 353 | 62 | 161 | **-99** | 0.000 |

### A4: CVS accuracy (3640 scored; 293/755 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2585/3640 (71.0%) | 92 | 191 | -99 | 0.000 |
| Judge-select | 2636/3640 (72.4%) | 178 | 226 | -48 | 0.019 |
| CVS (licensed selection) | 2698/3640 (74.1%) | 76 | 62 | +14 | 0.268 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 221 | 108 | 0.000 |
| CVS vs Judge-select | 164 | 102 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 1008/1104 (91.3%) | 13 | 31 | -18 | 0.010 |
| Judge-select | 1026/1104 (92.9%) | 21 | 21 | +0 | 1.000 |
| CVS (licensed selection) | 1026/1104 (92.9%) | 9 | 9 | +0 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 15 | 12 | 0.701 |
| CVS vs ESV v3 (strict SOUND) | 35 | 17 | 0.018 |
| CVS vs Judge-select | 12 | 12 | 1.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 504/1064 (47.4%) | 41 | 92 | -51 | 0.000 |
| Judge-select | 493/1064 (46.3%) | 74 | 136 | -62 | 0.000 |
| CVS (licensed selection) | 549/1064 (51.6%) | 33 | 39 | -6 | 0.556 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 101 | 56 | 0.000 |
| CVS vs Judge-select | 97 | 41 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1073/1472 (72.9%) | 38 | 68 | -30 | 0.005 |
| Judge-select | 1117/1472 (75.9%) | 83 | 69 | +14 | 0.292 |
| CVS (licensed selection) | 1123/1472 (76.3%) | 34 | 14 | +20 | 0.006 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 56 | 31 | 0.010 |
| CVS vs ESV v3 (strict SOUND) | 85 | 35 | 0.000 |
| CVS vs Judge-select | 55 | 49 | 0.624 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 131 | 645 | 0/131 (0.0%) | 0/645 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 1 | 0 | 0/1 (0.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 220 | 167 | 214/220 (97.3%) | 92/167 (55.1%) | 1.8 |
| gsm8k | SOUND, flagged | 9 | 6 | 0/9 (0.0%) | 0/6 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 603 | 3426 | 0/603 (0.0%) | 0/3426 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 9 | - | 0/9 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 5 | 11 | 0/5 (0.0%) | 0/11 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 176 | 543 | 159/176 (90.3%) | 412/543 (75.9%) | 1.2 |
| jeebench | SOUND, flagged | 2 | 11 | 0/2 (0.0%) | 0/11 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 333 | 2683 | 0/333 (0.0%) | 0/2683 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 1 | 5 | 0/1 (0.0%) | 0/5 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 2 | 6 | 0/2 (0.0%) | 0/6 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 288 | 519 | 262/288 (91.0%) | 305/519 (58.8%) | 1.5 |
| math500 | SOUND, flagged | 7 | 3 | 0/7 (0.0%) | 0/3 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 1067 | 6754 | 0/1067 (0.0%) | 0/6754 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 1 | 14 | 0/1 (0.0%) | 0/14 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 8 | 17 | 0/8 (0.0%) | 0/17 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 684 | 1229 | 635/684 (92.8%) | 809/1229 (65.8%) | 1.4 |
| pooled | SOUND, flagged | 18 | 20 | 0/18 (0.0%) | 0/20 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 131 | 645 | 81/131 (61.8%) | 47/645 (7.3%) | 8.5 |
| gsm8k | FLAWED, unlocalised | 1 | 0 | 1/1 (100.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 220 | 167 | 199/220 (90.5%) | 37/167 (22.2%) | 4.1 |
| gsm8k | SOUND, flagged | 9 | 6 | 8/9 (88.9%) | 3/6 (50.0%) | 1.8 |
| jeebench | FLAWED, step + fact | 603 | 3426 | 187/603 (31.0%) | 431/3426 (12.6%) | 2.5 |
| jeebench | FLAWED, step or fact | 0 | 9 | - | 2/9 (22.2%) | n/a |
| jeebench | FLAWED, unlocalised | 5 | 11 | 1/5 (20.0%) | 0/11 (0.0%) | inf |
| jeebench | SOUND, 0 flags | 176 | 543 | 117/176 (66.5%) | 251/543 (46.2%) | 1.4 |
| jeebench | SOUND, flagged | 2 | 11 | 2/2 (100.0%) | 6/11 (54.5%) | 1.8 |
| math500 | FLAWED, step + fact | 333 | 2683 | 181/333 (54.4%) | 180/2683 (6.7%) | 8.1 |
| math500 | FLAWED, step or fact | 1 | 5 | 1/1 (100.0%) | 0/5 (0.0%) | inf |
| math500 | FLAWED, unlocalised | 2 | 6 | 0/2 (0.0%) | 1/6 (16.7%) | 0.0 |
| math500 | SOUND, 0 flags | 288 | 519 | 245/288 (85.1%) | 155/519 (29.9%) | 2.8 |
| math500 | SOUND, flagged | 7 | 3 | 6/7 (85.7%) | 2/3 (66.7%) | 1.3 |
| pooled | FLAWED, step + fact | 1067 | 6754 | 449/1067 (42.1%) | 658/6754 (9.7%) | 4.3 |
| pooled | FLAWED, step or fact | 1 | 14 | 1/1 (100.0%) | 2/14 (14.3%) | 7.0 |
| pooled | FLAWED, unlocalised | 8 | 17 | 2/8 (25.0%) | 1/17 (5.9%) | 4.2 |
| pooled | SOUND, 0 flags | 684 | 1229 | 561/684 (82.0%) | 443/1229 (36.0%) | 2.3 |
| pooled | SOUND, flagged | 18 | 20 | 16/18 (88.9%) | 11/20 (55.0%) | 1.6 |
