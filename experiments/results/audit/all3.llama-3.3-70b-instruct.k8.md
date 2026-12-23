# Eq. (2) audit (checker `llama-3.3-70b-instruct`, k = 8, bar conditioned on split)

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
| gsm8k | dev | 100 | 289 | 3.7 | 5.4 | 7.9 |  | 28 |
| gsm8k | test | 261 | 529 | 3.2 | 4.0 | 5.5 |  | 74 |
| gsm8k | all | 361 | 818 | 3.4 | 4.4 | 6.2 | [4.9, 8.0] | 102 |
| jeebench | dev | 237 | 1296 | 1.6 | 1.8 | 2.3 |  | 222 |
| jeebench | test | 549 | 2704 | 2.2 | 2.6 | 2.5 |  | 468 |
| jeebench | all | 786 | 4000 | 2.0 | 2.3 | 2.5 | [2.2, 2.8] | 690 |
| math500 | dev | 135 | 726 | 2.9 | 3.7 | 4.8 |  | 89 |
| math500 | test | 496 | 2490 | 3.2 | 4.4 | 4.9 |  | 317 |
| math500 | all | 631 | 3216 | 3.1 | 4.2 | 4.9 | [4.3, 5.6] | 406 |
| pooled (diagnostic only) | dev | 472 | 2311 | 2.3 | 2.9 | 3.6 |  | 339 |
| pooled (diagnostic only) | test | 1306 | 5723 | 2.9 | 3.6 | 3.8 |  | 859 |
| pooled (diagnostic only) | all | 1778 | 8034 | 2.7 | 3.4 | 3.8 | [3.5, 4.2] | 1198 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 25 | 9 | 10 | -1 | 1.000 |
| strong vote | NOT licensed | 183 | 25 | 127 | -102 | 0.000 |
| moderate vote | licensed | 63 | 28 | 18 | +10 | 0.184 |
| moderate vote | NOT licensed | 228 | 56 | 96 | -40 | 0.001 |
| weak vote | licensed | 314 | 79 | 44 | +35 | 0.002 |
| weak vote | NOT licensed | 133 | 18 | 35 | -17 | 0.027 |
| ragged | NOT licensed | 125 | 25 | 34 | -9 | 0.298 |
| **all buckets** | **licensed** | 402 | 116 | 72 | **+44** | 0.002 |
| **all buckets** | **NOT licensed** | 669 | 124 | 292 | **-168** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 22 | 8 | 9 | -1 | 1.000 |
| strong vote | NOT licensed | 166 | 18 | 127 | -109 | 0.000 |
| moderate vote | licensed | 43 | 20 | 11 | +9 | 0.150 |
| moderate vote | NOT licensed | 217 | 38 | 105 | -67 | 0.000 |
| weak vote | licensed | 217 | 41 | 23 | +18 | 0.033 |
| weak vote | NOT licensed | 199 | 21 | 55 | -34 | 0.000 |
| ragged | NOT licensed | 101 | 23 | 22 | +1 | 1.000 |
| **all buckets** | **licensed** | 282 | 69 | 43 | **+26** | 0.018 |
| **all buckets** | **NOT licensed** | 683 | 100 | 309 | **-209** | 0.000 |

### A4: CVS accuracy (5079 scored; 402/1071 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3538/5079 (69.7%) | 169 | 352 | -183 | 0.000 |
| Judge-select | 3597/5079 (70.8%) | 240 | 364 | -124 | 0.000 |
| CVS (licensed selection) | 3765/5079 (74.1%) | 116 | 72 | +44 | 0.002 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 371 | 144 | 0.000 |
| CVS vs Judge-select | 292 | 124 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1423/1584 (89.8%) | 23 | 61 | -38 | 0.000 |
| Judge-select | 1451/1584 (91.6%) | 41 | 51 | -10 | 0.348 |
| CVS (licensed selection) | 1469/1584 (92.7%) | 12 | 4 | +8 | 0.077 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 23 | 9 | 0.020 |
| CVS vs ESV v3 (strict SOUND) | 66 | 20 | 0.000 |
| CVS vs Judge-select | 47 | 29 | 0.050 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 689/1543 (44.7%) | 89 | 172 | -83 | 0.000 |
| Judge-select | 698/1543 (45.2%) | 114 | 188 | -74 | 0.000 |
| CVS (licensed selection) | 785/1543 (50.9%) | 50 | 37 | +13 | 0.198 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 168 | 72 | 0.000 |
| CVS vs Judge-select | 151 | 64 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1426/1952 (73.1%) | 57 | 119 | -62 | 0.000 |
| Judge-select | 1448/1952 (74.2%) | 85 | 125 | -40 | 0.007 |
| CVS (licensed selection) | 1511/1952 (77.4%) | 54 | 31 | +23 | 0.017 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 82 | 44 | 0.001 |
| CVS vs ESV v3 (strict SOUND) | 137 | 52 | 0.000 |
| CVS vs Judge-select | 94 | 31 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 25 | 9 | 10 | -1 | 1.000 |
| strong vote | NOT licensed | 183 | 25 | 127 | -102 | 0.000 |
| moderate vote | licensed | 63 | 28 | 18 | +10 | 0.184 |
| moderate vote | NOT licensed | 228 | 56 | 96 | -40 | 0.001 |
| weak vote | licensed | 284 | 60 | 44 | +16 | 0.141 |
| weak vote | NOT licensed | 163 | 37 | 35 | +2 | 0.906 |
| ragged | NOT licensed | 125 | 25 | 34 | -9 | 0.298 |
| **all buckets** | **licensed** | 372 | 97 | 72 | **+25** | 0.065 |
| **all buckets** | **NOT licensed** | 699 | 143 | 292 | **-149** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 17 | 3 | 9 | -6 | 0.146 |
| strong vote | NOT licensed | 171 | 23 | 127 | -104 | 0.000 |
| moderate vote | licensed | 43 | 20 | 11 | +9 | 0.150 |
| moderate vote | NOT licensed | 217 | 38 | 105 | -67 | 0.000 |
| weak vote | licensed | 219 | 32 | 40 | -8 | 0.410 |
| weak vote | NOT licensed | 197 | 30 | 38 | -8 | 0.396 |
| ragged | NOT licensed | 101 | 23 | 22 | +1 | 1.000 |
| **all buckets** | **licensed** | 279 | 55 | 60 | **-5** | 0.709 |
| **all buckets** | **NOT licensed** | 686 | 114 | 292 | **-178** | 0.000 |

### A4: CVS accuracy (5079 scored; 372/1071 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3538/5079 (69.7%) | 169 | 352 | -183 | 0.000 |
| Judge-select | 3597/5079 (70.8%) | 240 | 364 | -124 | 0.000 |
| CVS (licensed selection) | 3746/5079 (73.8%) | 97 | 72 | +25 | 0.065 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 359 | 151 | 0.000 |
| CVS vs Judge-select | 292 | 143 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1423/1584 (89.8%) | 23 | 61 | -38 | 0.000 |
| Judge-select | 1451/1584 (91.6%) | 41 | 51 | -10 | 0.348 |
| CVS (licensed selection) | 1466/1584 (92.6%) | 9 | 4 | +5 | 0.267 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 20 | 9 | 0.061 |
| CVS vs ESV v3 (strict SOUND) | 63 | 20 | 0.000 |
| CVS vs Judge-select | 47 | 32 | 0.115 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 689/1543 (44.7%) | 89 | 172 | -83 | 0.000 |
| Judge-select | 698/1543 (45.2%) | 114 | 188 | -74 | 0.000 |
| CVS (licensed selection) | 782/1543 (50.7%) | 47 | 37 | +10 | 0.326 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 168 | 75 | 0.000 |
| CVS vs Judge-select | 151 | 67 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1426/1952 (73.1%) | 57 | 119 | -62 | 0.000 |
| Judge-select | 1448/1952 (74.2%) | 85 | 125 | -40 | 0.007 |
| CVS (licensed selection) | 1498/1952 (76.7%) | 41 | 31 | +10 | 0.289 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 73 | 48 | 0.029 |
| CVS vs ESV v3 (strict SOUND) | 128 | 56 | 0.000 |
| CVS vs Judge-select | 94 | 44 | 0.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 17 | 5 | 7 | -2 | 0.774 |
| strong vote | NOT licensed | 135 | 19 | 92 | -73 | 0.000 |
| moderate vote | licensed | 65 | 20 | 27 | -7 | 0.382 |
| moderate vote | NOT licensed | 144 | 40 | 56 | -16 | 0.125 |
| weak vote | licensed | 202 | 45 | 31 | +14 | 0.135 |
| weak vote | NOT licensed | 129 | 25 | 27 | -2 | 0.890 |
| ragged | licensed | 72 | 13 | 22 | -9 | 0.175 |
| ragged | NOT licensed | 19 | 5 | 5 | +0 | 1.000 |
| **all buckets** | **licensed** | 356 | 83 | 87 | **-4** | 0.818 |
| **all buckets** | **NOT licensed** | 427 | 89 | 180 | **-91** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 16 | 6 | 7 | -1 | 1.000 |
| strong vote | NOT licensed | 119 | 14 | 88 | -74 | 0.000 |
| moderate vote | licensed | 57 | 13 | 27 | -14 | 0.038 |
| moderate vote | NOT licensed | 132 | 29 | 60 | -31 | 0.001 |
| weak vote | licensed | 145 | 27 | 20 | +7 | 0.382 |
| weak vote | NOT licensed | 144 | 19 | 35 | -16 | 0.040 |
| ragged | NOT licensed | 74 | 18 | 15 | +3 | 0.728 |
| **all buckets** | **licensed** | 218 | 46 | 54 | **-8** | 0.484 |
| **all buckets** | **NOT licensed** | 469 | 80 | 198 | **-118** | 0.000 |

### A4: CVS accuracy (3640 scored; 356/783 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2558/3640 (70.3%) | 126 | 252 | -126 | 0.000 |
| Judge-select | 2589/3640 (71.1%) | 172 | 267 | -95 | 0.000 |
| CVS (licensed selection) | 2680/3640 (73.6%) | 83 | 87 | -4 | 0.818 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 245 | 123 | 0.000 |
| CVS vs Judge-select | 180 | 89 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 989/1104 (89.6%) | 12 | 49 | -37 | 0.000 |
| Judge-select | 1009/1104 (91.4%) | 24 | 41 | -17 | 0.046 |
| CVS (licensed selection) | 1024/1104 (92.8%) | 13 | 15 | -2 | 0.851 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 18 | 17 | 1.000 |
| CVS vs ESV v3 (strict SOUND) | 48 | 13 | 0.000 |
| CVS vs Judge-select | 26 | 11 | 0.020 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 499/1064 (46.9%) | 63 | 119 | -56 | 0.000 |
| Judge-select | 500/1064 (47.0%) | 77 | 132 | -55 | 0.000 |
| CVS (licensed selection) | 548/1064 (51.5%) | 50 | 57 | -7 | 0.562 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 106 | 57 | 0.000 |
| CVS vs Judge-select | 75 | 27 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1070/1472 (72.7%) | 51 | 84 | -33 | 0.006 |
| Judge-select | 1080/1472 (73.4%) | 71 | 94 | -23 | 0.086 |
| CVS (licensed selection) | 1108/1472 (75.3%) | 20 | 15 | +5 | 0.500 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 51 | 41 | 0.348 |
| CVS vs ESV v3 (strict SOUND) | 91 | 53 | 0.002 |
| CVS vs Judge-select | 79 | 51 | 0.018 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 117 | 653 | 0/117 (0.0%) | 0/653 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 240 | 155 | 235/240 (97.9%) | 121/155 (78.1%) | 1.3 |
| gsm8k | SOUND, flagged | 4 | 8 | 0/4 (0.0%) | 0/8 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 487 | 3245 | 0/487 (0.0%) | 0/3245 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 2 | 8 | 0/2 (0.0%) | 0/8 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 1 | 0 | 0/1 (0.0%) | - | n/a |
| jeebench | SOUND, 0 flags | 284 | 711 | 264/284 (93.0%) | 575/711 (80.9%) | 1.1 |
| jeebench | SOUND, flagged | 12 | 36 | 0/12 (0.0%) | 0/36 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 270 | 2629 | 0/270 (0.0%) | 0/2629 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 4 | 6 | 0/4 (0.0%) | 0/6 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 349 | 567 | 323/349 (92.6%) | 390/567 (68.8%) | 1.3 |
| math500 | SOUND, flagged | 8 | 14 | 0/8 (0.0%) | 0/14 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 874 | 6527 | 0/874 (0.0%) | 0/6527 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 6 | 15 | 0/6 (0.0%) | 0/15 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 873 | 1433 | 822/873 (94.2%) | 1086/1433 (75.8%) | 1.2 |
| pooled | SOUND, flagged | 24 | 58 | 0/24 (0.0%) | 0/58 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 117 | 653 | 58/117 (49.6%) | 42/653 (6.4%) | 7.7 |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 240 | 155 | 217/240 (90.4%) | 54/155 (34.8%) | 2.6 |
| gsm8k | SOUND, flagged | 4 | 8 | 4/4 (100.0%) | 6/8 (75.0%) | 1.3 |
| jeebench | FLAWED, step + fact | 487 | 3245 | 112/487 (23.0%) | 317/3245 (9.8%) | 2.4 |
| jeebench | FLAWED, step or fact | 2 | 8 | 2/2 (100.0%) | 4/8 (50.0%) | 2.0 |
| jeebench | FLAWED, unlocalised | 1 | 0 | 0/1 (0.0%) | - | n/a |
| jeebench | SOUND, 0 flags | 284 | 711 | 214/284 (75.4%) | 347/711 (48.8%) | 1.5 |
| jeebench | SOUND, flagged | 12 | 36 | 9/12 (75.0%) | 22/36 (61.1%) | 1.2 |
| math500 | FLAWED, step + fact | 270 | 2629 | 98/270 (36.3%) | 154/2629 (5.9%) | 6.2 |
| math500 | FLAWED, step or fact | 4 | 6 | 3/4 (75.0%) | 1/6 (16.7%) | 4.5 |
| math500 | SOUND, 0 flags | 349 | 567 | 280/349 (80.2%) | 248/567 (43.7%) | 1.8 |
| math500 | SOUND, flagged | 8 | 14 | 6/8 (75.0%) | 3/14 (21.4%) | 3.5 |
| pooled | FLAWED, step + fact | 874 | 6527 | 268/874 (30.7%) | 513/6527 (7.9%) | 3.9 |
| pooled | FLAWED, step or fact | 6 | 15 | 5/6 (83.3%) | 5/15 (33.3%) | 2.5 |
| pooled | FLAWED, unlocalised | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 873 | 1433 | 711/873 (81.4%) | 649/1433 (45.3%) | 1.8 |
| pooled | SOUND, flagged | 24 | 58 | 19/24 (79.2%) | 31/58 (53.4%) | 1.5 |
