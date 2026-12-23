# Eq. (2) audit (checker `gemma-3-12b-it`, k = 8, bar conditioned on split)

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
| gsm8k | dev | 100 | 289 | 3.3 | 5.4 | 5.9 |  | 34 |
| gsm8k | test | 261 | 529 | 3.0 | 4.6 | 5.6 |  | 71 |
| gsm8k | all | 361 | 818 | 3.1 | 4.8 | 5.7 | [4.5, 7.4] | 105 |
| jeebench | dev | 237 | 1296 | 1.3 | 1.7 | 2.4 |  | 204 |
| jeebench | test | 549 | 2704 | 1.8 | 2.3 | 2.8 |  | 409 |
| jeebench | all | 786 | 4000 | 1.7 | 2.1 | 2.7 | [2.3, 3.1] | 613 |
| math500 | dev | 135 | 726 | 2.6 | 3.8 | 7.0 |  | 70 |
| math500 | test | 496 | 2490 | 3.2 | 5.3 | 6.6 |  | 250 |
| math500 | all | 631 | 3216 | 3.0 | 4.9 | 6.7 | [5.7, 7.8] | 320 |
| pooled (diagnostic only) | dev | 472 | 2311 | 2.2 | 3.1 | 4.0 |  | 308 |
| pooled (diagnostic only) | test | 1306 | 5723 | 2.8 | 4.0 | 4.5 |  | 730 |
| pooled (diagnostic only) | all | 1778 | 8034 | 2.6 | 3.7 | 4.4 | [4.0, 4.8] | 1038 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 23 | 7 | 11 | -4 | 0.481 |
| strong vote | NOT licensed | 162 | 20 | 114 | -94 | 0.000 |
| moderate vote | licensed | 76 | 34 | 12 | +22 | 0.002 |
| moderate vote | NOT licensed | 197 | 49 | 89 | -40 | 0.001 |
| weak vote | licensed | 285 | 83 | 38 | +45 | 0.000 |
| weak vote | NOT licensed | 151 | 21 | 37 | -16 | 0.048 |
| ragged | NOT licensed | 107 | 29 | 28 | +1 | 1.000 |
| **all buckets** | **licensed** | 384 | 124 | 61 | **+63** | 0.000 |
| **all buckets** | **NOT licensed** | 617 | 119 | 268 | **-149** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 103 | 15 | 82 | -67 | 0.000 |
| moderate vote | licensed | 32 | 11 | 9 | +2 | 0.824 |
| moderate vote | NOT licensed | 106 | 22 | 55 | -33 | 0.000 |
| weak vote | licensed | 163 | 31 | 27 | +4 | 0.694 |
| weak vote | NOT licensed | 110 | 15 | 27 | -12 | 0.088 |
| ragged | NOT licensed | 62 | 11 | 18 | -7 | 0.265 |
| **all buckets** | **licensed** | 195 | 42 | 36 | **+6** | 0.572 |
| **all buckets** | **NOT licensed** | 381 | 63 | 182 | **-119** | 0.000 |

### A4: CVS accuracy (5079 scored; 384/1001 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3608/5079 (71.0%) | 105 | 218 | -113 | 0.000 |
| Judge-select | 3635/5079 (71.6%) | 243 | 329 | -86 | 0.000 |
| CVS (licensed selection) | 3784/5079 (74.5%) | 124 | 61 | +63 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 286 | 110 | 0.000 |
| CVS vs Judge-select | 268 | 119 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1437/1584 (90.7%) | 18 | 42 | -24 | 0.003 |
| Judge-select | 1442/1584 (91.0%) | 39 | 58 | -19 | 0.067 |
| CVS (licensed selection) | 1467/1584 (92.6%) | 9 | 3 | +6 | 0.146 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 21 | 9 | 0.043 |
| CVS vs ESV v3 (strict SOUND) | 48 | 18 | 0.000 |
| CVS vs Judge-select | 55 | 30 | 0.009 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 719/1543 (46.6%) | 52 | 105 | -53 | 0.000 |
| Judge-select | 699/1543 (45.3%) | 112 | 185 | -73 | 0.000 |
| CVS (licensed selection) | 782/1543 (50.7%) | 46 | 36 | +10 | 0.320 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 130 | 67 | 0.000 |
| CVS vs Judge-select | 149 | 66 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1452/1952 (74.4%) | 35 | 71 | -36 | 0.001 |
| Judge-select | 1494/1952 (76.5%) | 92 | 86 | +6 | 0.708 |
| CVS (licensed selection) | 1535/1952 (78.6%) | 69 | 22 | +47 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 89 | 27 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 108 | 25 | 0.000 |
| CVS vs Judge-select | 64 | 23 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 23 | 7 | 11 | -4 | 0.481 |
| strong vote | NOT licensed | 162 | 20 | 114 | -94 | 0.000 |
| moderate vote | licensed | 76 | 34 | 12 | +22 | 0.002 |
| moderate vote | NOT licensed | 197 | 49 | 89 | -40 | 0.001 |
| weak vote | licensed | 290 | 81 | 47 | +34 | 0.003 |
| weak vote | NOT licensed | 146 | 23 | 28 | -5 | 0.576 |
| ragged | NOT licensed | 107 | 29 | 28 | +1 | 1.000 |
| **all buckets** | **licensed** | 389 | 122 | 70 | **+52** | 0.000 |
| **all buckets** | **NOT licensed** | 612 | 121 | 259 | **-138** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 6 | 0 | 6 | -6 | 0.031 |
| strong vote | NOT licensed | 97 | 15 | 76 | -61 | 0.000 |
| moderate vote | licensed | 32 | 11 | 9 | +2 | 0.824 |
| moderate vote | NOT licensed | 106 | 22 | 55 | -33 | 0.000 |
| weak vote | licensed | 153 | 26 | 31 | -5 | 0.597 |
| weak vote | NOT licensed | 120 | 20 | 23 | -3 | 0.761 |
| ragged | NOT licensed | 62 | 11 | 18 | -7 | 0.265 |
| **all buckets** | **licensed** | 191 | 37 | 46 | **-9** | 0.380 |
| **all buckets** | **NOT licensed** | 385 | 68 | 172 | **-104** | 0.000 |

### A4: CVS accuracy (5079 scored; 389/1001 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3608/5079 (71.0%) | 105 | 218 | -113 | 0.000 |
| Judge-select | 3635/5079 (71.6%) | 243 | 329 | -86 | 0.000 |
| CVS (licensed selection) | 3773/5079 (74.3%) | 122 | 70 | +52 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 279 | 114 | 0.000 |
| CVS vs Judge-select | 259 | 121 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1437/1584 (90.7%) | 18 | 42 | -24 | 0.003 |
| Judge-select | 1442/1584 (91.0%) | 39 | 58 | -19 | 0.067 |
| CVS (licensed selection) | 1464/1584 (92.4%) | 9 | 6 | +3 | 0.607 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 20 | 11 | 0.150 |
| CVS vs ESV v3 (strict SOUND) | 46 | 19 | 0.001 |
| CVS vs Judge-select | 52 | 30 | 0.020 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 719/1543 (46.6%) | 52 | 105 | -53 | 0.000 |
| Judge-select | 699/1543 (45.3%) | 112 | 185 | -73 | 0.000 |
| CVS (licensed selection) | 779/1543 (50.5%) | 45 | 38 | +7 | 0.510 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 128 | 68 | 0.000 |
| CVS vs Judge-select | 147 | 67 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1452/1952 (74.4%) | 35 | 71 | -36 | 0.001 |
| Judge-select | 1494/1952 (76.5%) | 92 | 86 | +6 | 0.708 |
| CVS (licensed selection) | 1530/1952 (78.4%) | 68 | 26 | +42 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 86 | 29 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 105 | 27 | 0.000 |
| CVS vs Judge-select | 60 | 24 | 0.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 19 | 5 | 10 | -5 | 0.302 |
| strong vote | NOT licensed | 120 | 17 | 84 | -67 | 0.000 |
| moderate vote | licensed | 76 | 27 | 20 | +7 | 0.382 |
| moderate vote | NOT licensed | 111 | 31 | 45 | -14 | 0.135 |
| weak vote | licensed | 176 | 54 | 28 | +26 | 0.005 |
| weak vote | NOT licensed | 136 | 27 | 28 | -1 | 1.000 |
| ragged | licensed | 60 | 15 | 15 | +0 | 1.000 |
| ragged | NOT licensed | 17 | 6 | 5 | +1 | 1.000 |
| **all buckets** | **licensed** | 331 | 101 | 73 | **+28** | 0.040 |
| **all buckets** | **NOT licensed** | 384 | 81 | 162 | **-81** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 6 | 2 | 4 | -2 | 0.688 |
| strong vote | NOT licensed | 62 | 9 | 50 | -41 | 0.000 |
| moderate vote | licensed | 30 | 4 | 13 | -9 | 0.049 |
| moderate vote | NOT licensed | 62 | 15 | 29 | -14 | 0.049 |
| weak vote | licensed | 104 | 19 | 19 | +0 | 1.000 |
| weak vote | NOT licensed | 92 | 16 | 24 | -8 | 0.268 |
| ragged | NOT licensed | 41 | 8 | 14 | -6 | 0.286 |
| **all buckets** | **licensed** | 140 | 25 | 36 | **-11** | 0.200 |
| **all buckets** | **NOT licensed** | 257 | 48 | 117 | **-69** | 0.000 |

### A4: CVS accuracy (3640 scored; 331/715 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2604/3640 (71.5%) | 73 | 153 | -80 | 0.000 |
| Judge-select | 2631/3640 (72.3%) | 182 | 235 | -53 | 0.011 |
| CVS (licensed selection) | 2712/3640 (74.5%) | 101 | 73 | +28 | 0.040 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 204 | 96 | 0.000 |
| CVS vs Judge-select | 162 | 81 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 1003/1104 (90.9%) | 9 | 32 | -23 | 0.000 |
| Judge-select | 1008/1104 (91.3%) | 26 | 44 | -18 | 0.041 |
| CVS (licensed selection) | 1026/1104 (92.9%) | 12 | 12 | +0 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 17 | 14 | 0.720 |
| CVS vs ESV v3 (strict SOUND) | 38 | 15 | 0.002 |
| CVS vs Judge-select | 32 | 14 | 0.011 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 518/1064 (48.7%) | 35 | 72 | -37 | 0.000 |
| Judge-select | 507/1064 (47.7%) | 80 | 128 | -48 | 0.001 |
| CVS (licensed selection) | 562/1064 (52.8%) | 55 | 48 | +7 | 0.555 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 99 | 55 | 0.000 |
| CVS vs Judge-select | 80 | 25 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1083/1472 (73.6%) | 29 | 49 | -20 | 0.031 |
| Judge-select | 1116/1472 (75.8%) | 76 | 63 | +13 | 0.309 |
| CVS (licensed selection) | 1124/1472 (76.4%) | 34 | 13 | +21 | 0.003 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 53 | 27 | 0.005 |
| CVS vs ESV v3 (strict SOUND) | 67 | 26 | 0.000 |
| CVS vs Judge-select | 50 | 42 | 0.466 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 161 | 671 | 0/161 (0.0%) | 0/671 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 196 | 139 | 186/196 (94.9%) | 87/139 (62.6%) | 1.5 |
| gsm8k | SOUND, flagged | 4 | 6 | 0/4 (0.0%) | 0/6 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 627 | 3488 | 0/627 (0.0%) | 0/3488 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 1 | 10 | 0/1 (0.0%) | 0/10 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 15 | - | 0/15 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 155 | 478 | 141/155 (91.0%) | 345/478 (72.2%) | 1.3 |
| jeebench | SOUND, flagged | 3 | 8 | 0/3 (0.0%) | 0/8 (0.0%) | n/a |
| jeebench | unreadable | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 383 | 2774 | 0/383 (0.0%) | 0/2774 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 2 | 23 | 0/2 (0.0%) | 0/23 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 0 | 5 | - | 0/5 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 241 | 410 | 225/241 (93.4%) | 234/410 (57.1%) | 1.6 |
| math500 | SOUND, flagged | 5 | 4 | 0/5 (0.0%) | 0/4 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 1171 | 6933 | 0/1171 (0.0%) | 0/6933 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 3 | 35 | 0/3 (0.0%) | 0/35 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 0 | 20 | - | 0/20 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 592 | 1027 | 552/592 (93.2%) | 666/1027 (64.8%) | 1.4 |
| pooled | SOUND, flagged | 12 | 18 | 0/12 (0.0%) | 0/18 (0.0%) | n/a |
| pooled | unreadable | 0 | 1 | - | 0/1 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 161 | 671 | 96/161 (59.6%) | 75/671 (11.2%) | 5.3 |
| gsm8k | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 196 | 139 | 164/196 (83.7%) | 27/139 (19.4%) | 4.3 |
| gsm8k | SOUND, flagged | 4 | 6 | 4/4 (100.0%) | 3/6 (50.0%) | 2.0 |
| jeebench | FLAWED, step + fact | 627 | 3488 | 235/627 (37.5%) | 457/3488 (13.1%) | 2.9 |
| jeebench | FLAWED, step or fact | 1 | 10 | 0/1 (0.0%) | 1/10 (10.0%) | 0.0 |
| jeebench | FLAWED, unlocalised | 0 | 15 | - | 2/15 (13.3%) | n/a |
| jeebench | SOUND, 0 flags | 155 | 478 | 85/155 (54.8%) | 149/478 (31.2%) | 1.8 |
| jeebench | SOUND, flagged | 3 | 8 | 1/3 (33.3%) | 3/8 (37.5%) | 0.9 |
| jeebench | unreadable | 0 | 1 | - | 1/1 (100.0%) | n/a |
| math500 | FLAWED, step + fact | 383 | 2774 | 212/383 (55.4%) | 225/2774 (8.1%) | 6.8 |
| math500 | FLAWED, step or fact | 2 | 23 | 1/2 (50.0%) | 1/23 (4.3%) | 11.5 |
| math500 | FLAWED, unlocalised | 0 | 5 | - | 0/5 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 241 | 410 | 203/241 (84.2%) | 93/410 (22.7%) | 3.7 |
| math500 | SOUND, flagged | 5 | 4 | 3/5 (60.0%) | 1/4 (25.0%) | 2.4 |
| pooled | FLAWED, step + fact | 1171 | 6933 | 543/1171 (46.4%) | 757/6933 (10.9%) | 4.2 |
| pooled | FLAWED, step or fact | 3 | 35 | 1/3 (33.3%) | 2/35 (5.7%) | 5.8 |
| pooled | FLAWED, unlocalised | 0 | 20 | - | 2/20 (10.0%) | n/a |
| pooled | SOUND, 0 flags | 592 | 1027 | 452/592 (76.4%) | 269/1027 (26.2%) | 2.9 |
| pooled | SOUND, flagged | 12 | 18 | 8/12 (66.7%) | 7/18 (38.9%) | 1.7 |
| pooled | unreadable | 0 | 1 | - | 1/1 (100.0%) | n/a |
