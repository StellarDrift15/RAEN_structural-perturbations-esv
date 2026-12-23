# Eq. (2) audit (checker `gpt-oss-20b`, k = 8, bar conditioned on split)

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
| gsm8k | dev | 100 | 289 | 15.2 | 19.5 | 15.3 |  | 17 |
| gsm8k | test | 261 | 529 | 14.9 | 16.5 | 13.5 |  | 35 |
| gsm8k | all | 361 | 818 | 15.0 | 17.4 | 14.1 | [9.8, 21.8] | 52 |
| jeebench | dev | 237 | 1296 | 17.0 | 20.1 | 41.8 |  | 25 |
| jeebench | test | 549 | 2704 | 16.5 | 24.0 | 49.1 |  | 44 |
| jeebench | all | 786 | 4000 | 16.7 | 22.7 | 46.5 | [35.0, 65.7] | 69 |
| math500 | dev | 135 | 726 | 12.9 | 22.3 | 48.8 |  | 13 |
| math500 | test | 496 | 2490 | 18.4 | 39.4 | 58.8 |  | 38 |
| math500 | all | 631 | 3216 | 16.8 | 33.5 | 56.3 | [41.1, 82.8] | 51 |
| pooled (diagnostic only) | dev | 472 | 2311 | 15.5 | 21.8 | 35.5 |  | 55 |
| pooled (diagnostic only) | test | 1306 | 5723 | 17.9 | 29.0 | 41.8 |  | 117 |
| pooled (diagnostic only) | all | 1778 | 8034 | 17.2 | 26.5 | 39.8 | [32.8, 50.0] | 172 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 40 | 32 | 4 | +28 | 0.000 |
| strong vote | NOT licensed | 40 | 17 | 22 | -5 | 0.522 |
| moderate vote | licensed | 151 | 126 | 13 | +113 | 0.000 |
| moderate vote | NOT licensed | 13 | 10 | 2 | +8 | 0.039 |
| weak vote | licensed | 263 | 229 | 8 | +221 | 0.000 |
| weak vote | NOT licensed | 5 | 4 | 0 | +4 | 0.125 |
| ragged | licensed | 56 | 46 | 5 | +41 | 0.000 |
| ragged | NOT licensed | 3 | 0 | 1 | -1 | 1.000 |
| **all buckets** | **licensed** | 510 | 433 | 30 | **+403** | 0.000 |
| **all buckets** | **NOT licensed** | 61 | 31 | 25 | **+6** | 0.504 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 20 | 19 | 1 | +18 | 0.000 |
| strong vote | NOT licensed | 37 | 12 | 24 | -12 | 0.065 |
| moderate vote | licensed | 101 | 80 | 12 | +68 | 0.000 |
| moderate vote | NOT licensed | 8 | 5 | 3 | +2 | 0.727 |
| weak vote | licensed | 162 | 120 | 12 | +108 | 0.000 |
| weak vote | NOT licensed | 2 | 0 | 0 | +0 | n/a |
| ragged | licensed | 27 | 16 | 7 | +9 | 0.093 |
| **all buckets** | **licensed** | 310 | 235 | 32 | **+203** | 0.000 |
| **all buckets** | **NOT licensed** | 47 | 17 | 27 | **-10** | 0.174 |

### A4: CVS accuracy (5079 scored; 510/571 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3914/5079 (77.1%) | 252 | 59 | +193 | 0.000 |
| Judge-select | 4130/5079 (81.3%) | 464 | 55 | +409 | 0.000 |
| CVS (licensed selection) | 4124/5079 (81.2%) | 433 | 30 | +403 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 270 | 60 | 0.000 |
| CVS vs Judge-select | 25 | 31 | 0.504 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1496/1584 (94.4%) | 50 | 15 | +35 | 0.000 |
| Judge-select | 1496/1584 (94.4%) | 54 | 19 | +35 | 0.000 |
| CVS (licensed selection) | 1486/1584 (93.8%) | 30 | 5 | +25 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 39 | 8 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 15 | 25 | 0.154 |
| CVS vs Judge-select | 14 | 24 | 0.143 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 852/1543 (55.2%) | 108 | 28 | +80 | 0.000 |
| Judge-select | 1005/1543 (65.1%) | 255 | 22 | +233 | 0.000 |
| CVS (licensed selection) | 1008/1543 (65.3%) | 251 | 15 | +236 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 176 | 20 | 0.000 |
| CVS vs Judge-select | 7 | 4 | 0.549 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1566/1952 (80.2%) | 94 | 16 | +78 | 0.000 |
| Judge-select | 1629/1952 (83.5%) | 155 | 14 | +141 | 0.000 |
| CVS (licensed selection) | 1630/1952 (83.5%) | 152 | 10 | +142 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 171 | 14 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 79 | 15 | 0.000 |
| CVS vs Judge-select | 4 | 3 | 1.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 40 | 32 | 4 | +28 | 0.000 |
| strong vote | NOT licensed | 40 | 17 | 22 | -5 | 0.522 |
| moderate vote | licensed | 144 | 119 | 13 | +106 | 0.000 |
| moderate vote | NOT licensed | 20 | 17 | 2 | +15 | 0.001 |
| weak vote | licensed | 261 | 227 | 8 | +219 | 0.000 |
| weak vote | NOT licensed | 7 | 6 | 0 | +6 | 0.031 |
| ragged | licensed | 56 | 46 | 5 | +41 | 0.000 |
| ragged | NOT licensed | 3 | 0 | 1 | -1 | 1.000 |
| **all buckets** | **licensed** | 501 | 424 | 30 | **+394** | 0.000 |
| **all buckets** | **NOT licensed** | 70 | 40 | 25 | **+15** | 0.082 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 17 | 16 | 1 | +15 | 0.000 |
| strong vote | NOT licensed | 40 | 15 | 24 | -9 | 0.200 |
| moderate vote | licensed | 88 | 67 | 12 | +55 | 0.000 |
| moderate vote | NOT licensed | 21 | 18 | 3 | +15 | 0.001 |
| weak vote | licensed | 160 | 118 | 12 | +106 | 0.000 |
| weak vote | NOT licensed | 4 | 2 | 0 | +2 | 0.500 |
| ragged | licensed | 27 | 16 | 7 | +9 | 0.093 |
| **all buckets** | **licensed** | 292 | 217 | 32 | **+185** | 0.000 |
| **all buckets** | **NOT licensed** | 65 | 35 | 27 | **+8** | 0.374 |

### A4: CVS accuracy (5079 scored; 501/571 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3721/5079 (73.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 3914/5079 (77.1%) | 252 | 59 | +193 | 0.000 |
| Judge-select | 4130/5079 (81.3%) | 464 | 55 | +409 | 0.000 |
| CVS (licensed selection) | 4115/5079 (81.0%) | 424 | 30 | +394 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 270 | 69 | 0.000 |
| CVS vs Judge-select | 25 | 40 | 0.082 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1461/1584 (92.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1455/1584 (91.9%) | 7 | 13 | -6 | 0.263 |
| ESV v3 (strict SOUND) | 1496/1584 (94.4%) | 50 | 15 | +35 | 0.000 |
| Judge-select | 1496/1584 (94.4%) | 54 | 19 | +35 | 0.000 |
| CVS (licensed selection) | 1477/1584 (93.2%) | 21 | 5 | +16 | 0.002 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 30 | 8 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 15 | 34 | 0.009 |
| CVS vs Judge-select | 14 | 33 | 0.008 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 772/1543 (50.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 852/1543 (55.2%) | 108 | 28 | +80 | 0.000 |
| Judge-select | 1005/1543 (65.1%) | 255 | 22 | +233 | 0.000 |
| CVS (licensed selection) | 1008/1543 (65.3%) | 251 | 15 | +236 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 176 | 20 | 0.000 |
| CVS vs Judge-select | 7 | 4 | 0.549 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1488/1952 (76.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1473/1952 (75.5%) | 41 | 56 | -15 | 0.155 |
| ESV v3 (strict SOUND) | 1566/1952 (80.2%) | 94 | 16 | +78 | 0.000 |
| Judge-select | 1629/1952 (83.5%) | 155 | 14 | +141 | 0.000 |
| CVS (licensed selection) | 1630/1952 (83.5%) | 152 | 10 | +142 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 171 | 14 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 79 | 15 | 0.000 |
| CVS vs Judge-select | 4 | 3 | 1.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 21 | 19 | 1 | +18 | 0.000 |
| strong vote | NOT licensed | 35 | 16 | 19 | -3 | 0.736 |
| moderate vote | licensed | 92 | 78 | 7 | +71 | 0.000 |
| moderate vote | NOT licensed | 15 | 13 | 1 | +12 | 0.002 |
| weak vote | licensed | 173 | 153 | 5 | +148 | 0.000 |
| weak vote | NOT licensed | 19 | 16 | 1 | +15 | 0.000 |
| ragged | licensed | 29 | 23 | 2 | +21 | 0.000 |
| ragged | NOT licensed | 10 | 6 | 1 | +5 | 0.125 |
| **all buckets** | **licensed** | 315 | 273 | 15 | **+258** | 0.000 |
| **all buckets** | **NOT licensed** | 79 | 51 | 22 | **+29** | 0.001 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 13 | 12 | 1 | +11 | 0.003 |
| strong vote | NOT licensed | 30 | 12 | 18 | -6 | 0.362 |
| moderate vote | licensed | 48 | 41 | 4 | +37 | 0.000 |
| moderate vote | NOT licensed | 21 | 14 | 6 | +8 | 0.115 |
| weak vote | licensed | 107 | 82 | 4 | +78 | 0.000 |
| weak vote | NOT licensed | 14 | 10 | 3 | +7 | 0.092 |
| ragged | licensed | 14 | 8 | 4 | +4 | 0.388 |
| ragged | NOT licensed | 7 | 4 | 2 | +2 | 0.688 |
| **all buckets** | **licensed** | 182 | 143 | 13 | **+130** | 0.000 |
| **all buckets** | **NOT licensed** | 72 | 40 | 29 | **+11** | 0.228 |

### A4: CVS accuracy (3640 scored; 315/394 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2684/3640 (73.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2825/3640 (77.6%) | 183 | 42 | +141 | 0.000 |
| Judge-select | 2971/3640 (81.6%) | 324 | 37 | +287 | 0.000 |
| CVS (licensed selection) | 2942/3640 (80.8%) | 273 | 15 | +258 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 171 | 54 | 0.000 |
| CVS vs Judge-select | 22 | 51 | 0.001 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1026/1104 (92.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1023/1104 (92.7%) | 6 | 9 | -3 | 0.607 |
| ESV v3 (strict SOUND) | 1040/1104 (94.2%) | 25 | 11 | +14 | 0.029 |
| Judge-select | 1042/1104 (94.4%) | 30 | 14 | +16 | 0.023 |
| CVS (licensed selection) | 1039/1104 (94.1%) | 16 | 3 | +13 | 0.004 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 23 | 7 | 0.005 |
| CVS vs ESV v3 (strict SOUND) | 13 | 14 | 1.000 |
| CVS vs Judge-select | 11 | 14 | 0.690 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 555/1064 (52.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 610/1064 (57.3%) | 76 | 21 | +55 | 0.000 |
| Judge-select | 707/1064 (66.4%) | 165 | 13 | +152 | 0.000 |
| CVS (licensed selection) | 710/1064 (66.7%) | 162 | 7 | +155 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 113 | 13 | 0.000 |
| CVS vs Judge-select | 6 | 3 | 0.508 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1472 (74.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1098/1472 (74.6%) | 33 | 38 | -5 | 0.635 |
| ESV v3 (strict SOUND) | 1175/1472 (79.8%) | 82 | 10 | +72 | 0.000 |
| Judge-select | 1222/1472 (83.0%) | 129 | 10 | +119 | 0.000 |
| CVS (licensed selection) | 1193/1472 (81.0%) | 95 | 5 | +90 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 112 | 17 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 45 | 27 | 0.044 |
| CVS vs Judge-select | 5 | 34 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 64 | 769 | 0/64 (0.0%) | 0/769 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 284 | 38 | 284/284 (100.0%) | 37/38 (97.4%) | 1.0 |
| gsm8k | SOUND, flagged | 13 | 7 | 0/13 (0.0%) | 0/7 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 408 | 3812 | 0/408 (0.0%) | 0/3812 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 2 | 13 | 0/2 (0.0%) | 0/13 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 8 | - | 0/8 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 346 | 104 | 343/346 (99.1%) | 77/104 (74.0%) | 1.3 |
| jeebench | SOUND, flagged | 28 | 10 | 0/28 (0.0%) | 0/10 (0.0%) | n/a |
| jeebench | unreadable | 2 | 53 | 0/2 (0.0%) | 0/53 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 197 | 3081 | 0/197 (0.0%) | 0/3081 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 413 | 125 | 401/413 (97.1%) | 61/125 (48.8%) | 2.0 |
| math500 | SOUND, flagged | 21 | 7 | 0/21 (0.0%) | 0/7 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 669 | 7662 | 0/669 (0.0%) | 0/7662 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 2 | 17 | 0/2 (0.0%) | 0/17 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 0 | 11 | - | 0/11 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 1043 | 267 | 1028/1043 (98.6%) | 175/267 (65.5%) | 1.5 |
| pooled | SOUND, flagged | 62 | 24 | 0/62 (0.0%) | 0/24 (0.0%) | n/a |
| pooled | unreadable | 2 | 53 | 0/2 (0.0%) | 0/53 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 64 | 769 | 37/64 (57.8%) | 23/769 (3.0%) | 19.3 |
| gsm8k | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 284 | 38 | 273/284 (96.1%) | 25/38 (65.8%) | 1.5 |
| gsm8k | SOUND, flagged | 13 | 7 | 13/13 (100.0%) | 4/7 (57.1%) | 1.8 |
| jeebench | FLAWED, step + fact | 408 | 3812 | 273/408 (66.9%) | 41/3812 (1.1%) | 62.2 |
| jeebench | FLAWED, step or fact | 2 | 13 | 1/2 (50.0%) | 0/13 (0.0%) | inf |
| jeebench | FLAWED, unlocalised | 0 | 8 | - | 0/8 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 346 | 104 | 329/346 (95.1%) | 25/104 (24.0%) | 4.0 |
| jeebench | SOUND, flagged | 28 | 10 | 26/28 (92.9%) | 1/10 (10.0%) | 9.3 |
| jeebench | unreadable | 2 | 53 | 1/2 (50.0%) | 2/53 (3.8%) | 13.2 |
| math500 | FLAWED, step + fact | 197 | 3081 | 148/197 (75.1%) | 24/3081 (0.8%) | 96.4 |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 413 | 125 | 394/413 (95.4%) | 26/125 (20.8%) | 4.6 |
| math500 | SOUND, flagged | 21 | 7 | 21/21 (100.0%) | 1/7 (14.3%) | 7.0 |
| pooled | FLAWED, step + fact | 669 | 7662 | 458/669 (68.5%) | 88/7662 (1.1%) | 59.6 |
| pooled | FLAWED, step or fact | 2 | 17 | 1/2 (50.0%) | 0/17 (0.0%) | inf |
| pooled | FLAWED, unlocalised | 0 | 11 | - | 0/11 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 1043 | 267 | 996/1043 (95.5%) | 76/267 (28.5%) | 3.4 |
| pooled | SOUND, flagged | 62 | 24 | 60/62 (96.8%) | 6/24 (25.0%) | 3.9 |
| pooled | unreadable | 2 | 53 | 1/2 (50.0%) | 2/53 (3.8%) | 13.2 |
