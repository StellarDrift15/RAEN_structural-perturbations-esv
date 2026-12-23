# Eq. (2) audit (checker `gpt-oss-120b`, k = 8, bar conditioned on split)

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
| gsm8k | dev | 100 | 289 | 16.9 | 19.5 | 20.5 |  | 13 |
| gsm8k | test | 261 | 529 | 23.3 | 23.1 | 20.0 |  | 24 |
| gsm8k | all | 361 | 818 | 20.6 | 21.8 | 20.1 | [12.9, 36.1] | 37 |
| jeebench | dev | 237 | 1296 | 41.8 | 41.0 | 152.3 |  | 7 |
| jeebench | test | 549 | 2704 | 36.2 | 52.9 | 102.1 |  | 22 |
| jeebench | all | 786 | 4000 | 37.8 | 48.4 | 114.2 | [76.7, 197.2] | 29 |
| math500 | dev | 135 | 726 | 14.3 | 33.8 | 66.1 |  | 10 |
| math500 | test | 496 | 2490 | 20.9 | 46.9 | 100.6 |  | 22 |
| math500 | all | 631 | 3216 | 18.9 | 43.2 | 89.8 | [61.8, 150.6] | 32 |
| pooled (diagnostic only) | dev | 472 | 2311 | 21.9 | 33.5 | 66.9 |  | 30 |
| pooled (diagnostic only) | test | 1306 | 5723 | 26.2 | 44.9 | 73.1 |  | 68 |
| pooled (diagnostic only) | all | 1778 | 8034 | 24.9 | 41.1 | 71.2 | [54.8, 96.6] | 98 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 38 | 35 | 3 | +32 | 0.000 |
| strong vote | NOT licensed | 31 | 17 | 13 | +4 | 0.585 |
| moderate vote | licensed | 152 | 137 | 9 | +128 | 0.000 |
| moderate vote | NOT licensed | 9 | 6 | 3 | +3 | 0.508 |
| weak vote | licensed | 249 | 231 | 7 | +224 | 0.000 |
| weak vote | NOT licensed | 5 | 4 | 0 | +4 | 0.125 |
| ragged | licensed | 58 | 51 | 5 | +46 | 0.000 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 497 | 454 | 24 | **+430** | 0.000 |
| **all buckets** | **NOT licensed** | 46 | 27 | 16 | **+11** | 0.126 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 20 | 19 | 1 | +18 | 0.000 |
| strong vote | NOT licensed | 34 | 14 | 18 | -4 | 0.597 |
| moderate vote | licensed | 94 | 82 | 5 | +77 | 0.000 |
| moderate vote | NOT licensed | 4 | 3 | 1 | +2 | 0.625 |
| weak vote | licensed | 145 | 120 | 10 | +110 | 0.000 |
| weak vote | NOT licensed | 3 | 3 | 0 | +3 | 0.250 |
| ragged | licensed | 25 | 19 | 5 | +14 | 0.007 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 284 | 240 | 21 | **+219** | 0.000 |
| **all buckets** | **NOT licensed** | 42 | 20 | 19 | **+1** | 1.000 |

### A4: CVS accuracy (5079 scored; 497/543 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3941/5079 (77.6%) | 260 | 40 | +220 | 0.000 |
| Judge-select | 4162/5079 (81.9%) | 481 | 40 | +441 | 0.000 |
| CVS (licensed selection) | 4151/5079 (81.7%) | 454 | 24 | +430 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 249 | 39 | 0.000 |
| CVS vs Judge-select | 16 | 27 | 0.126 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1495/1584 (94.4%) | 48 | 14 | +34 | 0.000 |
| Judge-select | 1502/1584 (94.8%) | 59 | 18 | +41 | 0.000 |
| CVS (licensed selection) | 1492/1584 (94.2%) | 36 | 5 | +31 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 43 | 6 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 15 | 18 | 0.728 |
| CVS vs Judge-select | 13 | 23 | 0.132 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 871/1543 (56.4%) | 118 | 19 | +99 | 0.000 |
| Judge-select | 1027/1543 (66.6%) | 268 | 13 | +255 | 0.000 |
| CVS (licensed selection) | 1027/1543 (66.6%) | 268 | 13 | +255 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 168 | 12 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1575/1952 (80.7%) | 94 | 7 | +87 | 0.000 |
| Judge-select | 1633/1952 (83.7%) | 154 | 9 | +145 | 0.000 |
| CVS (licensed selection) | 1632/1952 (83.6%) | 150 | 6 | +144 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 169 | 10 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 66 | 9 | 0.000 |
| CVS vs Judge-select | 3 | 4 | 1.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 33 | 30 | 3 | +27 | 0.000 |
| strong vote | NOT licensed | 36 | 22 | 13 | +9 | 0.175 |
| moderate vote | licensed | 144 | 129 | 9 | +120 | 0.000 |
| moderate vote | NOT licensed | 17 | 14 | 3 | +11 | 0.013 |
| weak vote | licensed | 247 | 229 | 7 | +222 | 0.000 |
| weak vote | NOT licensed | 7 | 6 | 0 | +6 | 0.031 |
| ragged | licensed | 58 | 51 | 5 | +46 | 0.000 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 482 | 439 | 24 | **+415** | 0.000 |
| **all buckets** | **NOT licensed** | 61 | 42 | 16 | **+26** | 0.001 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 20 | 19 | 1 | +18 | 0.000 |
| strong vote | NOT licensed | 34 | 14 | 18 | -4 | 0.597 |
| moderate vote | licensed | 86 | 74 | 5 | +69 | 0.000 |
| moderate vote | NOT licensed | 12 | 11 | 1 | +10 | 0.006 |
| weak vote | licensed | 144 | 119 | 10 | +109 | 0.000 |
| weak vote | NOT licensed | 4 | 4 | 0 | +4 | 0.125 |
| ragged | licensed | 25 | 19 | 5 | +14 | 0.007 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 275 | 231 | 21 | **+210** | 0.000 |
| **all buckets** | **NOT licensed** | 51 | 29 | 19 | **+10** | 0.193 |

### A4: CVS accuracy (5079 scored; 482/543 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3941/5079 (77.6%) | 260 | 40 | +220 | 0.000 |
| Judge-select | 4162/5079 (81.9%) | 481 | 40 | +441 | 0.000 |
| CVS (licensed selection) | 4136/5079 (81.4%) | 439 | 24 | +415 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 246 | 51 | 0.000 |
| CVS vs Judge-select | 16 | 42 | 0.001 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1495/1584 (94.4%) | 48 | 14 | +34 | 0.000 |
| Judge-select | 1502/1584 (94.8%) | 59 | 18 | +41 | 0.000 |
| CVS (licensed selection) | 1482/1584 (93.6%) | 26 | 5 | +21 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 34 | 7 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 14 | 27 | 0.060 |
| CVS vs Judge-select | 13 | 33 | 0.005 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 871/1543 (56.4%) | 118 | 19 | +99 | 0.000 |
| Judge-select | 1027/1543 (66.6%) | 268 | 13 | +255 | 0.000 |
| CVS (licensed selection) | 1022/1543 (66.2%) | 263 | 13 | +250 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 166 | 15 | 0.000 |
| CVS vs Judge-select | 0 | 5 | 0.062 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1575/1952 (80.7%) | 94 | 7 | +87 | 0.000 |
| Judge-select | 1633/1952 (83.7%) | 154 | 9 | +145 | 0.000 |
| CVS (licensed selection) | 1632/1952 (83.6%) | 150 | 6 | +144 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 169 | 10 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 66 | 9 | 0.000 |
| CVS vs Judge-select | 3 | 4 | 1.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 20 | 20 | 0 | +20 | 0.000 |
| strong vote | NOT licensed | 28 | 16 | 11 | +5 | 0.442 |
| moderate vote | licensed | 95 | 86 | 6 | +80 | 0.000 |
| moderate vote | NOT licensed | 15 | 12 | 2 | +10 | 0.013 |
| weak vote | licensed | 167 | 155 | 4 | +151 | 0.000 |
| weak vote | NOT licensed | 13 | 12 | 1 | +11 | 0.003 |
| ragged | licensed | 36 | 31 | 3 | +28 | 0.000 |
| ragged | NOT licensed | 7 | 6 | 0 | +6 | 0.031 |
| **all buckets** | **licensed** | 318 | 292 | 13 | **+279** | 0.000 |
| **all buckets** | **NOT licensed** | 63 | 46 | 14 | **+32** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 12 | 11 | 1 | +10 | 0.006 |
| strong vote | NOT licensed | 27 | 13 | 13 | +0 | 1.000 |
| moderate vote | licensed | 49 | 46 | 2 | +44 | 0.000 |
| moderate vote | NOT licensed | 13 | 12 | 0 | +12 | 0.000 |
| weak vote | licensed | 94 | 82 | 4 | +78 | 0.000 |
| weak vote | NOT licensed | 13 | 10 | 3 | +7 | 0.092 |
| ragged | licensed | 12 | 9 | 2 | +7 | 0.065 |
| ragged | NOT licensed | 7 | 4 | 2 | +2 | 0.688 |
| **all buckets** | **licensed** | 167 | 148 | 9 | **+139** | 0.000 |
| **all buckets** | **NOT licensed** | 60 | 39 | 18 | **+21** | 0.008 |

### A4: CVS accuracy (3640 scored; 318/381 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2844/3640 (78.1%) | 187 | 27 | +160 | 0.000 |
| Judge-select | 2995/3640 (82.3%) | 338 | 27 | +311 | 0.000 |
| CVS (licensed selection) | 2963/3640 (81.4%) | 292 | 13 | +279 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 164 | 45 | 0.000 |
| CVS vs Judge-select | 14 | 46 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 1042/1104 (94.4%) | 25 | 9 | +16 | 0.009 |
| Judge-select | 1046/1104 (94.7%) | 33 | 13 | +20 | 0.005 |
| CVS (licensed selection) | 1039/1104 (94.1%) | 17 | 4 | +13 | 0.007 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 22 | 6 | 0.004 |
| CVS vs ESV v3 (strict SOUND) | 9 | 12 | 0.664 |
| CVS vs Judge-select | 9 | 16 | 0.230 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 624/1064 (58.6%) | 81 | 12 | +69 | 0.000 |
| Judge-select | 728/1064 (68.4%) | 182 | 9 | +173 | 0.000 |
| CVS (licensed selection) | 726/1064 (68.2%) | 178 | 7 | +171 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 113 | 11 | 0.000 |
| CVS vs Judge-select | 2 | 4 | 0.688 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1178/1472 (80.0%) | 81 | 6 | +75 | 0.000 |
| Judge-select | 1221/1472 (82.9%) | 123 | 5 | +118 | 0.000 |
| CVS (licensed selection) | 1198/1472 (81.4%) | 97 | 2 | +95 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 112 | 12 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 42 | 22 | 0.017 |
| CVS vs Judge-select | 3 | 26 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 61 | 785 | 0/61 (0.0%) | 0/785 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 298 | 32 | 298/298 (100.0%) | 31/32 (96.9%) | 1.0 |
| gsm8k | SOUND, flagged | 2 | 1 | 0/2 (0.0%) | 0/1 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 426 | 3901 | 0/426 (0.0%) | 0/3901 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 22 | - | 0/22 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 1 | 5 | 0/1 (0.0%) | 0/5 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 353 | 48 | 352/353 (99.7%) | 37/48 (77.1%) | 1.3 |
| jeebench | SOUND, flagged | 4 | 0 | 0/4 (0.0%) | - | n/a |
| jeebench | unreadable | 2 | 24 | 0/2 (0.0%) | 0/24 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 192 | 3090 | 0/192 (0.0%) | 0/3090 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 1 | 7 | 0/1 (0.0%) | 0/7 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 435 | 118 | 424/435 (97.5%) | 50/118 (42.4%) | 2.3 |
| math500 | SOUND, flagged | 3 | 0 | 0/3 (0.0%) | - | n/a |
| pooled | FLAWED, step + fact | 679 | 7776 | 0/679 (0.0%) | 0/7776 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 1 | 29 | 0/1 (0.0%) | 0/29 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 6 | 0/1 (0.0%) | 0/6 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 1086 | 198 | 1074/1086 (98.9%) | 118/198 (59.6%) | 1.7 |
| pooled | SOUND, flagged | 9 | 1 | 0/9 (0.0%) | 0/1 (0.0%) | n/a |
| pooled | unreadable | 2 | 24 | 0/2 (0.0%) | 0/24 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 61 | 785 | 37/61 (60.7%) | 12/785 (1.5%) | 39.7 |
| gsm8k | SOUND, 0 flags | 298 | 32 | 290/298 (97.3%) | 24/32 (75.0%) | 1.3 |
| gsm8k | SOUND, flagged | 2 | 1 | 2/2 (100.0%) | 1/1 (100.0%) | 1.0 |
| jeebench | FLAWED, step + fact | 426 | 3901 | 302/426 (70.9%) | 16/3901 (0.4%) | 172.8 |
| jeebench | FLAWED, step or fact | 0 | 22 | - | 0/22 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 1 | 5 | 1/1 (100.0%) | 0/5 (0.0%) | inf |
| jeebench | SOUND, 0 flags | 353 | 48 | 343/353 (97.2%) | 13/48 (27.1%) | 3.6 |
| jeebench | SOUND, flagged | 4 | 0 | 4/4 (100.0%) | - | n/a |
| jeebench | unreadable | 2 | 24 | 1/2 (50.0%) | 0/24 (0.0%) | inf |
| math500 | FLAWED, step + fact | 192 | 3090 | 144/192 (75.0%) | 3/3090 (0.1%) | 772.5 |
| math500 | FLAWED, step or fact | 1 | 7 | 0/1 (0.0%) | 0/7 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 435 | 118 | 418/435 (96.1%) | 29/118 (24.6%) | 3.9 |
| math500 | SOUND, flagged | 3 | 0 | 2/3 (66.7%) | - | n/a |
| pooled | FLAWED, step + fact | 679 | 7776 | 483/679 (71.1%) | 31/7776 (0.4%) | 178.4 |
| pooled | FLAWED, step or fact | 1 | 29 | 0/1 (0.0%) | 0/29 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 6 | 1/1 (100.0%) | 0/6 (0.0%) | inf |
| pooled | SOUND, 0 flags | 1086 | 198 | 1051/1086 (96.8%) | 66/198 (33.3%) | 2.9 |
| pooled | SOUND, flagged | 9 | 1 | 8/9 (88.9%) | 1/1 (100.0%) | 0.9 |
| pooled | unreadable | 2 | 24 | 1/2 (50.0%) | 0/24 (0.0%) | inf |
