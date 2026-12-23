# Eq. (2) audit (checker `qwen3-14b`, k = 8, bar conditioned on split)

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
| gsm8k | dev | 100 | 289 | 10.1 | 14.8 | 12.6 |  | 20 |
| gsm8k | test | 261 | 529 | 11.5 | 11.9 | 14.2 |  | 33 |
| gsm8k | all | 361 | 818 | 11.1 | 12.8 | 13.6 | [9.3, 21.8] | 53 |
| jeebench | dev | 237 | 1296 | 4.6 | 5.5 | 7.4 |  | 104 |
| jeebench | test | 549 | 2704 | 6.1 | 6.8 | 10.5 |  | 172 |
| jeebench | all | 786 | 4000 | 5.6 | 6.3 | 9.4 | [7.8, 11.3] | 276 |
| math500 | dev | 135 | 726 | 8.5 | 12.5 | 25.1 |  | 24 |
| math500 | test | 496 | 2490 | 9.8 | 15.8 | 29.6 |  | 72 |
| math500 | all | 631 | 3216 | 9.4 | 14.9 | 28.5 | [22.3, 38.9] | 96 |
| pooled (diagnostic only) | dev | 472 | 2311 | 6.7 | 8.7 | 11.2 |  | 148 |
| pooled (diagnostic only) | test | 1306 | 5723 | 8.6 | 11.0 | 16.2 |  | 277 |
| pooled (diagnostic only) | all | 1778 | 8034 | 8.0 | 10.3 | 14.5 | [12.6, 16.9] | 425 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 41 | 26 | 7 | +19 | 0.001 |
| strong vote | NOT licensed | 66 | 19 | 38 | -19 | 0.016 |
| moderate vote | licensed | 133 | 90 | 16 | +74 | 0.000 |
| moderate vote | NOT licensed | 61 | 33 | 16 | +17 | 0.021 |
| weak vote | licensed | 291 | 182 | 28 | +154 | 0.000 |
| weak vote | NOT licensed | 6 | 3 | 1 | +2 | 0.625 |
| ragged | licensed | 77 | 37 | 15 | +22 | 0.003 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 542 | 335 | 66 | **+269** | 0.000 |
| **all buckets** | **NOT licensed** | 134 | 55 | 55 | **+0** | 1.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 16 | 9 | 4 | +5 | 0.267 |
| strong vote | NOT licensed | 69 | 23 | 38 | -15 | 0.072 |
| moderate vote | licensed | 97 | 57 | 17 | +40 | 0.000 |
| moderate vote | NOT licensed | 56 | 21 | 17 | +4 | 0.627 |
| weak vote | licensed | 212 | 93 | 25 | +68 | 0.000 |
| weak vote | NOT licensed | 7 | 2 | 2 | +0 | 1.000 |
| ragged | licensed | 49 | 17 | 12 | +5 | 0.458 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 374 | 176 | 58 | **+118** | 0.000 |
| **all buckets** | **NOT licensed** | 133 | 46 | 57 | **-11** | 0.324 |

### A4: CVS accuracy (5079 scored; 542/676 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3828/5079 (75.4%) | 222 | 115 | +107 | 0.000 |
| Judge-select | 3990/5079 (78.6%) | 390 | 121 | +269 | 0.000 |
| CVS (licensed selection) | 3990/5079 (78.6%) | 335 | 66 | +269 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 239 | 77 | 0.000 |
| CVS vs Judge-select | 55 | 55 | 1.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1485/1584 (93.8%) | 39 | 15 | +24 | 0.001 |
| Judge-select | 1494/1584 (94.3%) | 51 | 18 | +33 | 0.000 |
| CVS (licensed selection) | 1482/1584 (93.6%) | 29 | 8 | +21 | 0.001 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 40 | 13 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 22 | 25 | 0.771 |
| CVS vs Judge-select | 10 | 22 | 0.050 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 802/1543 (52.0%) | 102 | 72 | +30 | 0.028 |
| Judge-select | 883/1543 (57.2%) | 193 | 82 | +111 | 0.000 |
| CVS (licensed selection) | 898/1543 (58.2%) | 174 | 48 | +126 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 134 | 38 | 0.000 |
| CVS vs Judge-select | 34 | 19 | 0.053 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1541/1952 (78.9%) | 81 | 28 | +53 | 0.000 |
| Judge-select | 1613/1952 (82.6%) | 146 | 21 | +125 | 0.000 |
| CVS (licensed selection) | 1610/1952 (82.5%) | 132 | 10 | +122 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 154 | 17 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 83 | 14 | 0.000 |
| CVS vs Judge-select | 11 | 14 | 0.690 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 42 | 26 | 8 | +18 | 0.003 |
| strong vote | NOT licensed | 65 | 19 | 37 | -18 | 0.022 |
| moderate vote | licensed | 120 | 76 | 17 | +59 | 0.000 |
| moderate vote | NOT licensed | 74 | 47 | 15 | +32 | 0.000 |
| weak vote | licensed | 286 | 177 | 28 | +149 | 0.000 |
| weak vote | NOT licensed | 11 | 8 | 1 | +7 | 0.039 |
| ragged | licensed | 77 | 37 | 15 | +22 | 0.003 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 525 | 316 | 68 | **+248** | 0.000 |
| **all buckets** | **NOT licensed** | 151 | 74 | 53 | **+21** | 0.076 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 16 | 9 | 4 | +5 | 0.267 |
| strong vote | NOT licensed | 69 | 23 | 38 | -15 | 0.072 |
| moderate vote | licensed | 84 | 46 | 18 | +28 | 0.001 |
| moderate vote | NOT licensed | 69 | 32 | 16 | +16 | 0.029 |
| weak vote | licensed | 210 | 91 | 25 | +66 | 0.000 |
| weak vote | NOT licensed | 9 | 4 | 2 | +2 | 0.688 |
| ragged | licensed | 49 | 17 | 12 | +5 | 0.458 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 359 | 163 | 59 | **+104** | 0.000 |
| **all buckets** | **NOT licensed** | 148 | 59 | 56 | **+3** | 0.852 |

### A4: CVS accuracy (5079 scored; 525/676 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3828/5079 (75.4%) | 222 | 115 | +107 | 0.000 |
| Judge-select | 3990/5079 (78.6%) | 390 | 121 | +269 | 0.000 |
| CVS (licensed selection) | 3969/5079 (78.1%) | 316 | 68 | +248 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 229 | 88 | 0.000 |
| CVS vs Judge-select | 53 | 74 | 0.076 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1485/1584 (93.8%) | 39 | 15 | +24 | 0.001 |
| Judge-select | 1494/1584 (94.3%) | 51 | 18 | +33 | 0.000 |
| CVS (licensed selection) | 1472/1584 (92.9%) | 19 | 8 | +11 | 0.052 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 30 | 13 | 0.014 |
| CVS vs ESV v3 (strict SOUND) | 18 | 31 | 0.085 |
| CVS vs Judge-select | 10 | 32 | 0.001 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 802/1543 (52.0%) | 102 | 72 | +30 | 0.028 |
| Judge-select | 883/1543 (57.2%) | 193 | 82 | +111 | 0.000 |
| CVS (licensed selection) | 898/1543 (58.2%) | 174 | 48 | +126 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 134 | 38 | 0.000 |
| CVS vs Judge-select | 34 | 19 | 0.053 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1541/1952 (78.9%) | 81 | 28 | +53 | 0.000 |
| Judge-select | 1613/1952 (82.6%) | 146 | 21 | +125 | 0.000 |
| CVS (licensed selection) | 1599/1952 (81.9%) | 123 | 12 | +111 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 145 | 19 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 77 | 19 | 0.000 |
| CVS vs Judge-select | 9 | 23 | 0.020 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 24 | 18 | 2 | +16 | 0.000 |
| strong vote | NOT licensed | 48 | 16 | 24 | -8 | 0.268 |
| moderate vote | licensed | 91 | 60 | 11 | +49 | 0.000 |
| moderate vote | NOT licensed | 36 | 25 | 7 | +18 | 0.002 |
| weak vote | licensed | 177 | 109 | 17 | +92 | 0.000 |
| weak vote | NOT licensed | 33 | 23 | 3 | +20 | 0.000 |
| ragged | licensed | 43 | 22 | 9 | +13 | 0.029 |
| ragged | NOT licensed | 12 | 6 | 2 | +4 | 0.289 |
| **all buckets** | **licensed** | 335 | 209 | 39 | **+170** | 0.000 |
| **all buckets** | **NOT licensed** | 129 | 70 | 36 | **+34** | 0.001 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 10 | 7 | 2 | +5 | 0.180 |
| strong vote | NOT licensed | 52 | 18 | 27 | -9 | 0.233 |
| moderate vote | licensed | 62 | 41 | 6 | +35 | 0.000 |
| moderate vote | NOT licensed | 37 | 13 | 12 | +1 | 1.000 |
| weak vote | licensed | 121 | 52 | 10 | +42 | 0.000 |
| weak vote | NOT licensed | 29 | 14 | 7 | +7 | 0.189 |
| ragged | licensed | 24 | 8 | 5 | +3 | 0.581 |
| ragged | NOT licensed | 11 | 4 | 3 | +1 | 1.000 |
| **all buckets** | **licensed** | 217 | 108 | 23 | **+85** | 0.000 |
| **all buckets** | **NOT licensed** | 129 | 49 | 49 | **+0** | 1.000 |

### A4: CVS accuracy (3640 scored; 335/464 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2769/3640 (76.1%) | 157 | 72 | +85 | 0.000 |
| Judge-select | 2888/3640 (79.3%) | 279 | 75 | +204 | 0.000 |
| CVS (licensed selection) | 2854/3640 (78.4%) | 209 | 39 | +170 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 151 | 66 | 0.000 |
| CVS vs Judge-select | 36 | 70 | 0.001 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 1038/1104 (94.0%) | 24 | 12 | +12 | 0.065 |
| Judge-select | 1041/1104 (94.3%) | 29 | 14 | +15 | 0.032 |
| CVS (licensed selection) | 1036/1104 (93.8%) | 16 | 6 | +10 | 0.052 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 23 | 10 | 0.035 |
| CVS vs ESV v3 (strict SOUND) | 13 | 15 | 0.851 |
| CVS vs Judge-select | 8 | 13 | 0.383 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 578/1064 (54.3%) | 65 | 42 | +23 | 0.033 |
| Judge-select | 636/1064 (59.8%) | 129 | 48 | +81 | 0.000 |
| CVS (licensed selection) | 637/1064 (59.9%) | 111 | 29 | +82 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 85 | 26 | 0.000 |
| CVS vs Judge-select | 19 | 18 | 1.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1153/1472 (78.3%) | 68 | 18 | +50 | 0.000 |
| Judge-select | 1211/1472 (82.3%) | 121 | 13 | +108 | 0.000 |
| CVS (licensed selection) | 1181/1472 (80.2%) | 82 | 4 | +78 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 101 | 18 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 53 | 25 | 0.002 |
| CVS vs Judge-select | 9 | 39 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 66 | 745 | 0/66 (0.0%) | 0/745 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 289 | 59 | 289/289 (100.0%) | 51/59 (86.4%) | 1.2 |
| gsm8k | SOUND, flagged | 4 | 1 | 0/4 (0.0%) | 0/1 (0.0%) | n/a |
| gsm8k | unreadable | 2 | 11 | 0/2 (0.0%) | 0/11 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 446 | 3646 | 0/446 (0.0%) | 0/3646 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 10 | - | 0/10 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 320 | 277 | 317/320 (99.1%) | 255/277 (92.1%) | 1.1 |
| jeebench | SOUND, flagged | 16 | 30 | 0/16 (0.0%) | 0/30 (0.0%) | n/a |
| jeebench | unreadable | 4 | 34 | 0/4 (0.0%) | 0/34 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 198 | 2979 | 0/198 (0.0%) | 0/2979 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 1 | 0 | 0/1 (0.0%) | - | n/a |
| math500 | SOUND, 0 flags | 413 | 225 | 400/413 (96.9%) | 137/225 (60.9%) | 1.6 |
| math500 | SOUND, flagged | 19 | 8 | 0/19 (0.0%) | 0/8 (0.0%) | n/a |
| math500 | unreadable | 0 | 3 | - | 0/3 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 710 | 7370 | 0/710 (0.0%) | 0/7370 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 0 | 5 | - | 0/5 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 11 | 0/1 (0.0%) | 0/11 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 1022 | 561 | 1006/1022 (98.4%) | 443/561 (79.0%) | 1.2 |
| pooled | SOUND, flagged | 39 | 39 | 0/39 (0.0%) | 0/39 (0.0%) | n/a |
| pooled | unreadable | 6 | 48 | 0/6 (0.0%) | 0/48 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 66 | 745 | 34/66 (51.5%) | 18/745 (2.4%) | 21.3 |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 289 | 59 | 279/289 (96.5%) | 34/59 (57.6%) | 1.7 |
| gsm8k | SOUND, flagged | 4 | 1 | 4/4 (100.0%) | 1/1 (100.0%) | 1.0 |
| gsm8k | unreadable | 2 | 11 | 1/2 (50.0%) | 0/11 (0.0%) | inf |
| jeebench | FLAWED, step + fact | 446 | 3646 | 195/446 (43.7%) | 156/3646 (4.3%) | 10.2 |
| jeebench | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 10 | - | 0/10 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 320 | 277 | 298/320 (93.1%) | 106/277 (38.3%) | 2.4 |
| jeebench | SOUND, flagged | 16 | 30 | 14/16 (87.5%) | 14/30 (46.7%) | 1.9 |
| jeebench | unreadable | 4 | 34 | 1/4 (25.0%) | 0/34 (0.0%) | inf |
| math500 | FLAWED, step + fact | 198 | 2979 | 129/198 (65.2%) | 43/2979 (1.4%) | 45.1 |
| math500 | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 1 | 0 | 1/1 (100.0%) | - | n/a |
| math500 | SOUND, 0 flags | 413 | 225 | 388/413 (93.9%) | 50/225 (22.2%) | 4.2 |
| math500 | SOUND, flagged | 19 | 8 | 19/19 (100.0%) | 3/8 (37.5%) | 2.7 |
| math500 | unreadable | 0 | 3 | - | 0/3 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 710 | 7370 | 358/710 (50.4%) | 217/7370 (2.9%) | 17.1 |
| pooled | FLAWED, step or fact | 0 | 5 | - | 0/5 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 11 | 1/1 (100.0%) | 0/11 (0.0%) | inf |
| pooled | SOUND, 0 flags | 1022 | 561 | 965/1022 (94.4%) | 190/561 (33.9%) | 2.8 |
| pooled | SOUND, flagged | 39 | 39 | 37/39 (94.9%) | 18/39 (46.2%) | 2.1 |
| pooled | unreadable | 6 | 48 | 2/6 (33.3%) | 0/48 (0.0%) | inf |
