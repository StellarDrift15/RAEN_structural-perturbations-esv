# Eq. (2) audit (checker `mistral-small-3.2-24b-instruct`, k = 8, bar conditioned on split)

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
| gsm8k | dev | 100 | 289 | 2.9 | 4.4 | 6.1 |  | 33 |
| gsm8k | test | 261 | 529 | 3.7 | 5.3 | 5.9 |  | 69 |
| gsm8k | all | 361 | 818 | 3.4 | 5.0 | 6.0 | [4.8, 7.9] | 102 |
| jeebench | dev | 237 | 1296 | 1.6 | 2.6 | 2.3 |  | 235 |
| jeebench | test | 549 | 2704 | 1.7 | 2.6 | 2.5 |  | 478 |
| jeebench | all | 786 | 4000 | 1.7 | 2.6 | 2.5 | [2.2, 2.8] | 713 |
| math500 | dev | 135 | 726 | 2.3 | 4.3 | 4.7 |  | 93 |
| math500 | test | 496 | 2490 | 2.5 | 4.5 | 5.5 |  | 288 |
| math500 | all | 631 | 3216 | 2.4 | 4.5 | 5.3 | [4.6, 6.0] | 381 |
| pooled (diagnostic only) | dev | 472 | 2311 | 2.0 | 3.3 | 3.4 |  | 361 |
| pooled (diagnostic only) | test | 1306 | 5723 | 2.2 | 3.7 | 4.0 |  | 835 |
| pooled (diagnostic only) | all | 1778 | 8034 | 2.1 | 3.6 | 3.8 | [3.5, 4.1] | 1196 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 17 | 7 | 5 | +2 | 0.774 |
| strong vote | NOT licensed | 174 | 28 | 113 | -85 | 0.000 |
| moderate vote | licensed | 60 | 29 | 16 | +13 | 0.072 |
| moderate vote | NOT licensed | 240 | 62 | 100 | -38 | 0.004 |
| weak vote | licensed | 330 | 71 | 47 | +24 | 0.034 |
| weak vote | NOT licensed | 167 | 24 | 41 | -17 | 0.046 |
| ragged | NOT licensed | 124 | 24 | 34 | -10 | 0.237 |
| **all buckets** | **licensed** | 407 | 107 | 68 | **+39** | 0.004 |
| **all buckets** | **NOT licensed** | 705 | 138 | 288 | **-150** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 28 | 11 | 11 | +0 | 1.000 |
| strong vote | NOT licensed | 142 | 21 | 103 | -82 | 0.000 |
| moderate vote | licensed | 47 | 23 | 13 | +10 | 0.132 |
| moderate vote | NOT licensed | 181 | 38 | 73 | -35 | 0.001 |
| weak vote | licensed | 199 | 37 | 21 | +16 | 0.048 |
| weak vote | NOT licensed | 159 | 21 | 39 | -18 | 0.027 |
| ragged | NOT licensed | 94 | 16 | 21 | -5 | 0.511 |
| **all buckets** | **licensed** | 274 | 71 | 45 | **+26** | 0.020 |
| **all buckets** | **NOT licensed** | 576 | 96 | 236 | **-140** | 0.000 |

### A4: CVS accuracy (5079 scored; 407/1112 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3607/5079 (71.0%) | 167 | 281 | -114 | 0.000 |
| Judge-select | 3610/5079 (71.1%) | 245 | 356 | -111 | 0.000 |
| CVS (licensed selection) | 3760/5079 (74.0%) | 107 | 68 | +39 | 0.004 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 306 | 153 | 0.000 |
| CVS vs Judge-select | 288 | 138 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1437/1584 (90.7%) | 18 | 42 | -24 | 0.003 |
| Judge-select | 1449/1584 (91.5%) | 40 | 52 | -12 | 0.251 |
| CVS (licensed selection) | 1467/1584 (92.6%) | 9 | 3 | +6 | 0.146 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 21 | 9 | 0.043 |
| CVS vs ESV v3 (strict SOUND) | 47 | 17 | 0.000 |
| CVS vs Judge-select | 49 | 31 | 0.057 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 726/1543 (47.1%) | 92 | 138 | -46 | 0.003 |
| Judge-select | 698/1543 (45.2%) | 114 | 188 | -74 | 0.000 |
| CVS (licensed selection) | 786/1543 (50.9%) | 43 | 29 | +14 | 0.125 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 147 | 87 | 0.000 |
| CVS vs Judge-select | 159 | 71 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1444/1952 (74.0%) | 57 | 101 | -44 | 0.001 |
| Judge-select | 1463/1952 (74.9%) | 91 | 116 | -25 | 0.095 |
| CVS (licensed selection) | 1507/1952 (77.2%) | 55 | 36 | +19 | 0.059 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 84 | 50 | 0.004 |
| CVS vs ESV v3 (strict SOUND) | 112 | 49 | 0.000 |
| CVS vs Judge-select | 80 | 36 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 17 | 7 | 5 | +2 | 0.774 |
| strong vote | NOT licensed | 174 | 28 | 113 | -85 | 0.000 |
| moderate vote | licensed | 65 | 29 | 21 | +8 | 0.322 |
| moderate vote | NOT licensed | 235 | 62 | 95 | -33 | 0.010 |
| weak vote | licensed | 314 | 61 | 48 | +13 | 0.250 |
| weak vote | NOT licensed | 183 | 34 | 40 | -6 | 0.561 |
| ragged | NOT licensed | 124 | 24 | 34 | -10 | 0.237 |
| **all buckets** | **licensed** | 396 | 97 | 74 | **+23** | 0.092 |
| **all buckets** | **NOT licensed** | 716 | 148 | 282 | **-134** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 28 | 11 | 11 | +0 | 1.000 |
| strong vote | NOT licensed | 142 | 21 | 103 | -82 | 0.000 |
| moderate vote | licensed | 47 | 23 | 13 | +10 | 0.132 |
| moderate vote | NOT licensed | 181 | 38 | 73 | -35 | 0.001 |
| weak vote | licensed | 199 | 32 | 34 | -2 | 0.902 |
| weak vote | NOT licensed | 159 | 26 | 26 | +0 | 1.000 |
| ragged | NOT licensed | 94 | 16 | 21 | -5 | 0.511 |
| **all buckets** | **licensed** | 274 | 66 | 58 | **+8** | 0.530 |
| **all buckets** | **NOT licensed** | 576 | 101 | 223 | **-122** | 0.000 |

### A4: CVS accuracy (5079 scored; 396/1112 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3607/5079 (71.0%) | 167 | 281 | -114 | 0.000 |
| Judge-select | 3610/5079 (71.1%) | 245 | 356 | -111 | 0.000 |
| CVS (licensed selection) | 3744/5079 (73.7%) | 97 | 74 | +23 | 0.092 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 297 | 160 | 0.000 |
| CVS vs Judge-select | 282 | 148 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1437/1584 (90.7%) | 18 | 42 | -24 | 0.003 |
| Judge-select | 1449/1584 (91.5%) | 40 | 52 | -12 | 0.251 |
| CVS (licensed selection) | 1464/1584 (92.4%) | 7 | 4 | +3 | 0.549 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 19 | 10 | 0.136 |
| CVS vs ESV v3 (strict SOUND) | 45 | 18 | 0.001 |
| CVS vs Judge-select | 48 | 33 | 0.119 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 726/1543 (47.1%) | 92 | 138 | -46 | 0.003 |
| Judge-select | 698/1543 (45.2%) | 114 | 188 | -74 | 0.000 |
| CVS (licensed selection) | 784/1543 (50.8%) | 41 | 29 | +12 | 0.188 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 146 | 88 | 0.000 |
| CVS vs Judge-select | 159 | 73 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1444/1952 (74.0%) | 57 | 101 | -44 | 0.001 |
| Judge-select | 1463/1952 (74.9%) | 91 | 116 | -25 | 0.095 |
| CVS (licensed selection) | 1496/1952 (76.6%) | 49 | 41 | +8 | 0.461 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 77 | 54 | 0.054 |
| CVS vs ESV v3 (strict SOUND) | 106 | 54 | 0.000 |
| CVS vs Judge-select | 75 | 42 | 0.003 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 10 | 3 | 4 | -1 | 1.000 |
| strong vote | NOT licensed | 126 | 22 | 81 | -59 | 0.000 |
| moderate vote | licensed | 63 | 21 | 25 | -4 | 0.659 |
| moderate vote | NOT licensed | 135 | 40 | 51 | -11 | 0.294 |
| weak vote | licensed | 194 | 40 | 32 | +8 | 0.410 |
| weak vote | NOT licensed | 164 | 29 | 35 | -6 | 0.532 |
| ragged | licensed | 72 | 13 | 17 | -4 | 0.585 |
| ragged | NOT licensed | 18 | 6 | 6 | +0 | 1.000 |
| **all buckets** | **licensed** | 339 | 77 | 78 | **-1** | 1.000 |
| **all buckets** | **NOT licensed** | 443 | 97 | 173 | **-76** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 19 | 7 | 7 | +0 | 1.000 |
| strong vote | NOT licensed | 102 | 15 | 73 | -58 | 0.000 |
| moderate vote | licensed | 47 | 17 | 19 | -2 | 0.868 |
| moderate vote | NOT licensed | 120 | 31 | 46 | -15 | 0.110 |
| weak vote | licensed | 106 | 17 | 14 | +3 | 0.720 |
| weak vote | NOT licensed | 145 | 24 | 33 | -9 | 0.289 |
| ragged | licensed | 55 | 8 | 13 | -5 | 0.383 |
| ragged | NOT licensed | 14 | 4 | 2 | +2 | 0.688 |
| **all buckets** | **licensed** | 227 | 49 | 53 | **-4** | 0.767 |
| **all buckets** | **NOT licensed** | 381 | 74 | 154 | **-80** | 0.000 |

### A4: CVS accuracy (3640 scored; 339/782 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2600/3640 (71.4%) | 123 | 207 | -84 | 0.000 |
| Judge-select | 2607/3640 (71.6%) | 174 | 251 | -77 | 0.000 |
| CVS (licensed selection) | 2683/3640 (73.7%) | 77 | 78 | -1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 213 | 130 | 0.000 |
| CVS vs Judge-select | 173 | 97 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 1007/1104 (91.2%) | 13 | 32 | -19 | 0.007 |
| Judge-select | 1011/1104 (91.6%) | 23 | 38 | -15 | 0.072 |
| CVS (licensed selection) | 1024/1104 (92.8%) | 10 | 12 | -2 | 0.832 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 17 | 16 | 1.000 |
| CVS vs ESV v3 (strict SOUND) | 34 | 17 | 0.024 |
| CVS vs Judge-select | 26 | 13 | 0.053 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 517/1064 (48.6%) | 59 | 97 | -38 | 0.003 |
| Judge-select | 501/1064 (47.1%) | 74 | 128 | -54 | 0.000 |
| CVS (licensed selection) | 551/1064 (51.8%) | 45 | 49 | -4 | 0.757 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 96 | 62 | 0.008 |
| CVS vs Judge-select | 79 | 29 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1076/1472 (73.1%) | 51 | 78 | -27 | 0.022 |
| Judge-select | 1095/1472 (74.4%) | 77 | 85 | -8 | 0.582 |
| CVS (licensed selection) | 1108/1472 (75.3%) | 22 | 17 | +5 | 0.522 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 53 | 43 | 0.358 |
| CVS vs ESV v3 (strict SOUND) | 83 | 51 | 0.007 |
| CVS vs Judge-select | 68 | 55 | 0.279 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 98 | 644 | 0/98 (0.0%) | 0/644 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 1 | 0 | 0/1 (0.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 250 | 168 | 243/250 (97.2%) | 110/168 (65.5%) | 1.5 |
| gsm8k | SOUND, flagged | 12 | 5 | 0/12 (0.0%) | 0/5 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 351 | 2657 | 0/351 (0.0%) | 0/2657 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 5 | 23 | 0/5 (0.0%) | 0/23 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 421 | 1262 | 350/421 (83.1%) | 683/1262 (54.1%) | 1.5 |
| jeebench | SOUND, flagged | 8 | 57 | 0/8 (0.0%) | 0/57 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 207 | 2321 | 0/207 (0.0%) | 0/2321 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 1 | 4 | 0/1 (0.0%) | 0/4 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 414 | 868 | 374/414 (90.3%) | 427/868 (49.2%) | 1.8 |
| math500 | SOUND, flagged | 9 | 21 | 0/9 (0.0%) | 0/21 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 656 | 5622 | 0/656 (0.0%) | 0/5622 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 5 | 26 | 0/5 (0.0%) | 0/26 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 3 | 5 | 0/3 (0.0%) | 0/5 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 1085 | 2298 | 967/1085 (89.1%) | 1220/2298 (53.1%) | 1.7 |
| pooled | SOUND, flagged | 29 | 83 | 0/29 (0.0%) | 0/83 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 98 | 644 | 48/98 (49.0%) | 33/644 (5.1%) | 9.6 |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 1 | 0 | 1/1 (100.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 250 | 168 | 212/250 (84.8%) | 68/168 (40.5%) | 2.1 |
| gsm8k | SOUND, flagged | 12 | 5 | 11/12 (91.7%) | 1/5 (20.0%) | 4.6 |
| jeebench | FLAWED, step + fact | 351 | 2657 | 83/351 (23.6%) | 260/2657 (9.8%) | 2.4 |
| jeebench | FLAWED, step or fact | 5 | 23 | 1/5 (20.0%) | 1/23 (4.3%) | 4.6 |
| jeebench | FLAWED, unlocalised | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 421 | 1262 | 256/421 (60.8%) | 426/1262 (33.8%) | 1.8 |
| jeebench | SOUND, flagged | 8 | 57 | 4/8 (50.0%) | 26/57 (45.6%) | 1.1 |
| math500 | FLAWED, step + fact | 207 | 2321 | 59/207 (28.5%) | 123/2321 (5.3%) | 5.4 |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 1 | 4 | 0/1 (0.0%) | 0/4 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 414 | 868 | 327/414 (79.0%) | 254/868 (29.3%) | 2.7 |
| math500 | SOUND, flagged | 9 | 21 | 8/9 (88.9%) | 4/21 (19.0%) | 4.7 |
| pooled | FLAWED, step + fact | 656 | 5622 | 190/656 (29.0%) | 416/5622 (7.4%) | 3.9 |
| pooled | FLAWED, step or fact | 5 | 26 | 1/5 (20.0%) | 1/26 (3.8%) | 5.2 |
| pooled | FLAWED, unlocalised | 3 | 5 | 1/3 (33.3%) | 0/5 (0.0%) | inf |
| pooled | SOUND, 0 flags | 1085 | 2298 | 795/1085 (73.3%) | 748/2298 (32.6%) | 2.3 |
| pooled | SOUND, flagged | 29 | 83 | 23/29 (79.3%) | 31/83 (37.3%) | 2.1 |
