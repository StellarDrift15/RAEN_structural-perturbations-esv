# Eq. (2) audit (checker `granite-4.2-8b`, k = 8, bar conditioned on split)

Offline re-scoring of stored records; no model calls. Dev pairs are < 60, test pairs >= 60. Every fit is **per benchmark**.

## jeebench

Solvers: gemma-3-4b-it, mistral-nemo, phi-4. Instances: 1158.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 20 | 54 | 74 |
| 6-2 | strong vote | 11 | 42 | 53 |
| 6-1-1 | strong vote | 18 | 35 | 53 |
| 5-3 | moderate vote | 5 | 16 | 21 |
| 5-2-1 | moderate vote | 20 | 35 | 55 |
| 5-1-1-1 | moderate vote | 8 | 22 | 30 |
| 4-3-1 | moderate vote | 16 | 41 | 57 |
| 4-2-2 | moderate vote | 8 | 17 | 25 |
| 4-2-1-1 | moderate vote | 26 | 35 | 61 |
| 4-1-1-1-1 | moderate vote | 16 | 21 | 37 |
| 4-4 | weak vote | 6 | 10 | 16 |
| 3-3-2 | weak vote | 6 | 14 | 20 |
| 3-3-1-1 | weak vote | 3 | 17 | 20 |
| 3-2-2-1 | weak vote | 11 | 34 | 45 |
| 3-2-1-1-1 | weak vote | 24 | 48 | 72 |
| 3-1-1-1-1-1 | weak vote | 15 | 27 | 42 |
| 2-2-2-2 | weak vote | 1 | 3 | 4 |
| 2-2-2-1-1 | weak vote | 7 | 13 | 20 |
| 2-2-1-1-1-1 | weak vote | 22 | 35 | 57 |
| 2-1-1-1-1-1-1 | weak vote | 23 | 59 | 82 |
| 1-1-1-1-1-1-1-1 | weak vote | 14 | 36 | 50 |
| ragged | ragged | 48 | 108 | 156 |

Gate closed (unanimous, no call): 108. Gate open: 1050.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 35.3 | 37.0 | 36.5 | 50/74 | 4/74 |
| 6-2 | strong vote | 0.2 | 3.2 | 1.8 | 23/53 | 16/53 |
| 6-1-1 | strong vote | 2.4 | 5.8 | 4.3 | 20/53 | 13/106 |
| 5-3 | moderate vote | 6.0 | 3.4 | 3.9 | 10/21 | 4/21 |
| 5-2-1 | moderate vote | 22.9 | 4.6 | 7.6 | 30/55 | 15/110 |
| 5-1-1-1 | moderate vote | 2.3 | 18.6 | 10.4 | 14/30 | 7/90 |
| 4-3-1 | moderate vote | 1.0 | 1.7 | 1.4 | 17/57 | 26/114 |
| 4-2-2 | moderate vote | 3.0 | 4.1 | 3.6 | 11/25 | 9/50 |
| 4-2-1-1 | moderate vote | 1.1 | 6.4 | 3.1 | 20/61 | 25/183 |
| 4-1-1-1-1 | moderate vote | 6.8 | 15.0 | 10.7 | 14/37 | 8/148 |
| 4-4 | weak vote | 0.2 | 3.5 | 1.3 | 7/16 | 6/16 |
| 3-3-2 | weak vote | 0.6 | 0.7 | 0.7 | 4/20 | 11/40 |
| 3-3-1-1 | weak vote | 16.0 | 4.4 | 5.3 | 9/20 | 8/60 |
| 3-2-2-1 | weak vote | 5.7 | 2.4 | 2.9 | 14/45 | 18/135 |
| 3-2-1-1-1 | weak vote | 0.5 | 2.4 | 1.7 | 10/72 | 25/288 |
| 3-1-1-1-1-1 | weak vote | 9.1 | 3.2 | 4.3 | 8/42 | 11/210 |
| 2-2-2-2 | weak vote | 0.0 | 0.0 | 0.0 | 0/4 | 4/12 |
| 2-2-2-1-1 | weak vote | 2.2 | 0.8 | 1.2 | 2/20 | 7/80 |
| 2-2-1-1-1-1 | weak vote | 1.3 | 2.4 | 2.0 | 8/57 | 22/285 |
| 2-1-1-1-1-1-1 | weak vote | 3.2 | 3.0 | 3.1 | 9/82 | 19/492 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | 2.8 | 2.0 | 3/50 | 11/350 |
| ragged | ragged | 1.0 | 2.3 | 1.8 | 34/156 | 59/441 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 23.2 | 30.5 | 28.1 |
| 2-vote over a 7-vote majority | 11.1 | 10.6 | 10.8 |
| 3-vote over a 7-vote majority | 6.2 | 6.3 | 6.3 |
| 4-vote over a 7-vote majority | 5.1 | 3.6 | 4.1 |
| 5-vote over a 7-vote majority | 1.6 | 2.6 | 2.2 |
| 6-vote over a 7-vote majority | 6.6 | 2.2 | 2.9 |
| 1-vote over a 6-vote majority | 3.5 | 14.0 | 9.8 |
| 2-vote over a 6-vote majority | 1.7 | 4.9 | 3.8 |
| 3-vote over a 6-vote majority | 0.9 | 2.9 | 2.2 |
| 4-vote over a 6-vote majority | 0.8 | 1.6 | 1.4 |
| 5-vote over a 6-vote majority | 0.2 | 1.2 | 0.8 |
| 1-vote over a 5-vote majority | 14.7 | 11.8 | 12.6 |
| 2-vote over a 5-vote majority | 7.0 | 4.1 | 4.8 |
| 3-vote over a 5-vote majority | 3.9 | 2.5 | 2.8 |
| 4-vote over a 5-vote majority | 3.3 | 1.4 | 1.8 |
| 1-vote over a 4-vote majority | 4.5 | 8.5 | 6.9 |
| 2-vote over a 4-vote majority | 2.2 | 3.0 | 2.6 |
| 3-vote over a 4-vote majority | 1.2 | 1.8 | 1.5 |
| 1-vote over a 3-vote majority | 3.8 | 4.8 | 4.5 |
| 2-vote over a 3-vote majority | 1.8 | 1.7 | 1.7 |
| 1-vote over a 2-vote majority | 2.1 | 2.9 | 2.6 |

## math500

Solvers: gemma-3-4b-it, mistral-nemo, phi-4. Instances: 1464.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 31 | 89 | 120 |
| 6-2 | strong vote | 9 | 38 | 47 |
| 6-1-1 | strong vote | 14 | 44 | 58 |
| 5-3 | moderate vote | 5 | 19 | 24 |
| 5-2-1 | moderate vote | 6 | 26 | 32 |
| 5-1-1-1 | moderate vote | 5 | 26 | 31 |
| 4-3-1 | moderate vote | 6 | 24 | 30 |
| 4-2-2 | moderate vote | 1 | 6 | 7 |
| 4-2-1-1 | moderate vote | 5 | 29 | 34 |
| 4-1-1-1-1 | moderate vote | 6 | 40 | 46 |
| 4-4 | weak vote | 2 | 5 | 7 |
| 3-3-2 | weak vote | 1 | 5 | 6 |
| 3-3-1-1 | weak vote | 5 | 9 | 14 |
| 3-2-2-1 | weak vote | 1 | 14 | 15 |
| 3-2-1-1-1 | weak vote | 11 | 42 | 53 |
| 3-1-1-1-1-1 | weak vote | 11 | 32 | 43 |
| 2-2-2-2 | weak vote | 1 | 2 | 3 |
| 2-2-2-1-1 | weak vote | 3 | 10 | 13 |
| 2-2-1-1-1-1 | weak vote | 10 | 40 | 50 |
| 2-1-1-1-1-1-1 | weak vote | 18 | 53 | 71 |
| 1-1-1-1-1-1-1-1 | weak vote | 26 | 69 | 95 |
| ragged | ragged | 3 | 26 | 29 |

Gate closed (unanimous, no call): 636. Gate open: 828.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | inf | 514.5 | 721.0 | 103/120 | 1/120 |
| 6-2 | strong vote | 64.0 | 20.9 | 24.5 | 35/47 | 5/47 |
| 6-1-1 | strong vote | 351.0 | 272.3 | 274.4 | 51/58 | 3/116 |
| 5-3 | moderate vote | 6.0 | 0.4 | 0.7 | 9/24 | 11/24 |
| 5-2-1 | moderate vote | 5.5 | 17.8 | 14.1 | 19/32 | 6/64 |
| 5-1-1-1 | moderate vote | 4.3 | 34.9 | 23.0 | 19/31 | 6/93 |
| 4-3-1 | moderate vote | 5.0 | 2.6 | 3.0 | 12/30 | 11/60 |
| 4-2-2 | moderate vote | 0.0 | 55.0 | 15.0 | 5/7 | 2/14 |
| 4-2-1-1 | moderate vote | inf | 4.2 | 5.8 | 14/34 | 11/102 |
| 4-1-1-1-1 | moderate vote | 46.0 | 26.7 | 28.6 | 26/46 | 8/184 |
| 4-4 | weak vote | 1.0 | 6.0 | 3.3 | 4/7 | 2/7 |
| 3-3-2 | weak vote | 0.0 | 1.0 | 0.6 | 1/6 | 3/12 |
| 3-3-1-1 | weak vote | 56.0 | 1.3 | 4.5 | 6/14 | 6/42 |
| 3-2-2-1 | weak vote | n/a | 6.0 | 7.4 | 8/15 | 6/45 |
| 3-2-1-1-1 | weak vote | 4.5 | 4.8 | 4.7 | 18/53 | 21/212 |
| 3-1-1-1-1-1 | weak vote | inf | 14.1 | 22.5 | 15/43 | 5/215 |
| 2-2-2-2 | weak vote | 0.0 | 0.0 | 0.0 | 0/3 | 2/9 |
| 2-2-2-1-1 | weak vote | 0.0 | 1.4 | 1.0 | 2/13 | 8/52 |
| 2-2-1-1-1-1 | weak vote | 2.9 | 3.9 | 3.6 | 11/50 | 18/250 |
| 2-1-1-1-1-1-1 | weak vote | 7.0 | 3.5 | 3.9 | 13/71 | 23/426 |
| 1-1-1-1-1-1-1-1 | weak vote | 1.2 | 0.5 | 0.7 | 2/95 | 19/665 |
| ragged | ragged | inf | 3.4 | 4.0 | 8/29 | 8/93 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 203.9 | 132.5 | 145.8 |
| 2-vote over a 7-vote majority | 30.8 | 27.3 | 28.1 |
| 3-vote over a 7-vote majority | 10.5 | 10.6 | 10.6 |
| 4-vote over a 7-vote majority | 5.2 | 6.6 | 6.4 |
| 5-vote over a 7-vote majority | 8.7 | 4.6 | 5.2 |
| 6-vote over a 7-vote majority | 0.6 | 1.5 | 1.3 |
| 1-vote over a 6-vote majority | 317.2 | 89.3 | 111.5 |
| 2-vote over a 6-vote majority | 47.9 | 18.4 | 21.5 |
| 3-vote over a 6-vote majority | 16.3 | 7.1 | 8.1 |
| 4-vote over a 6-vote majority | 8.1 | 4.5 | 4.9 |
| 5-vote over a 6-vote majority | 13.5 | 3.1 | 4.0 |
| 1-vote over a 5-vote majority | 23.5 | 28.8 | 28.1 |
| 2-vote over a 5-vote majority | 3.5 | 5.9 | 5.4 |
| 3-vote over a 5-vote majority | 1.2 | 2.3 | 2.0 |
| 4-vote over a 5-vote majority | 0.6 | 1.4 | 1.2 |
| 1-vote over a 4-vote majority | 39.3 | 20.0 | 22.7 |
| 2-vote over a 4-vote majority | 5.9 | 4.1 | 4.4 |
| 3-vote over a 4-vote majority | 2.0 | 1.6 | 1.7 |
| 1-vote over a 3-vote majority | 19.4 | 12.5 | 13.7 |
| 2-vote over a 3-vote majority | 2.9 | 2.6 | 2.6 |
| 1-vote over a 2-vote majority | 6.6 | 4.9 | 5.2 |

## gsm8k

Solvers: gemma-3-4b-it, mistral-nemo, phi-4. Instances: 1188.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 21 | 77 | 98 |
| 6-2 | strong vote | 9 | 27 | 36 |
| 6-1-1 | strong vote | 12 | 28 | 40 |
| 5-3 | moderate vote | 7 | 14 | 21 |
| 5-2-1 | moderate vote | 6 | 22 | 28 |
| 5-1-1-1 | moderate vote | 12 | 10 | 22 |
| 4-3-1 | moderate vote | 4 | 9 | 13 |
| 4-2-2 | moderate vote | 0 | 3 | 3 |
| 4-2-1-1 | moderate vote | 5 | 6 | 11 |
| 4-1-1-1-1 | moderate vote | 2 | 10 | 12 |
| 4-4 | weak vote | 4 | 5 | 9 |
| 3-3-1-1 | weak vote | 1 | 2 | 3 |
| 3-2-2-1 | weak vote | 1 | 3 | 4 |
| 3-2-1-1-1 | weak vote | 3 | 8 | 11 |
| 3-1-1-1-1-1 | weak vote | 6 | 3 | 9 |
| 2-2-2-1-1 | weak vote | 0 | 1 | 1 |
| 2-2-1-1-1-1 | weak vote | 3 | 4 | 7 |
| 2-1-1-1-1-1-1 | weak vote | 6 | 5 | 11 |
| 1-1-1-1-1-1-1-1 | weak vote | 2 | 2 | 4 |
| ragged | ragged | 0 | 4 | 4 |

Gate closed (unanimous, no call): 841. Gate open: 347.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 57.0 | 118.3 | 99.0 | 88/98 | 8/98 |
| 6-2 | strong vote | 64.0 | 35.2 | 40.0 | 30/36 | 4/36 |
| 6-1-1 | strong vote | 69.0 | 330.0 | 183.9 | 33/40 | 2/80 |
| 5-3 | moderate vote | 1.9 | 13.4 | 6.4 | 14/21 | 5/21 |
| 5-2-1 | moderate vote | n/a | 210.0 | 351.0 | 26/28 | 2/56 |
| 5-1-1-1 | moderate vote | 33.0 | 116.0 | 52.7 | 17/22 | 4/66 |
| 4-3-1 | moderate vote | 3.0 | 28.0 | 12.4 | 9/13 | 4/26 |
| 4-2-2 | moderate vote | n/a | 1.0 | 1.0 | 1/3 | 2/6 |
| 4-2-1-1 | moderate vote | 9.8 | 16.0 | 12.7 | 7/11 | 4/33 |
| 4-1-1-1-1 | moderate vote | 0.0 | 76.0 | 22.0 | 8/12 | 4/48 |
| 4-4 | weak vote | 0.1 | 6.0 | 1.0 | 4/9 | 4/9 |
| 3-3-1-1 | weak vote | 0.0 | 5.0 | 1.8 | 1/3 | 2/9 |
| 3-2-2-1 | weak vote | inf | 16.0 | 11.0 | 2/4 | 1/12 |
| 3-2-1-1-1 | weak vote | 5.5 | 45.0 | 23.9 | 7/11 | 3/44 |
| 3-1-1-1-1-1 | weak vote | 29.0 | 7.0 | 17.2 | 4/9 | 2/45 |
| 2-2-2-1-1 | weak vote | n/a | 0.0 | 0.0 | 0/1 | 1/4 |
| 2-2-1-1-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/7 | 6/35 |
| 2-1-1-1-1-1-1 | weak vote | 3.4 | 9.3 | 5.8 | 3/11 | 4/66 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | inf | 0.0 | 0/4 | 1/28 |
| ragged | ragged | n/a | inf | inf | 3/4 | 0/6 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 93.2 | 140.4 | 128.2 |
| 2-vote over a 7-vote majority | 25.7 | 92.2 | 62.1 |
| 3-vote over a 7-vote majority | 9.3 | 19.3 | 15.7 |
| 4-vote over a 7-vote majority | 6.7 | 5.6 | 6.2 |
| 5-vote over a 7-vote majority | 2.3 | 1.7 | 2.1 |
| 6-vote over a 7-vote majority | 1.4 | 2.1 | 1.9 |
| 1-vote over a 6-vote majority | 66.0 | 66.0 | 66.6 |
| 2-vote over a 6-vote majority | 18.2 | 43.3 | 32.3 |
| 3-vote over a 6-vote majority | 6.6 | 9.1 | 8.1 |
| 4-vote over a 6-vote majority | 4.7 | 2.6 | 3.2 |
| 5-vote over a 6-vote majority | 1.7 | 0.8 | 1.1 |
| 1-vote over a 5-vote majority | 40.0 | 80.2 | 60.4 |
| 2-vote over a 5-vote majority | 11.0 | 52.7 | 29.3 |
| 3-vote over a 5-vote majority | 4.0 | 11.0 | 7.4 |
| 4-vote over a 5-vote majority | 2.9 | 3.2 | 2.9 |
| 1-vote over a 4-vote majority | 14.0 | 25.1 | 20.6 |
| 2-vote over a 4-vote majority | 3.9 | 16.5 | 10.0 |
| 3-vote over a 4-vote majority | 1.4 | 3.4 | 2.5 |
| 1-vote over a 3-vote majority | 10.0 | 7.3 | 8.2 |
| 2-vote over a 3-vote majority | 2.8 | 4.8 | 4.0 |
| 1-vote over a 2-vote majority | 3.6 | 1.5 | 2.1 |

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| gsm8k | dev | 91 | 270 | 26.7 | 28.5 | 19.8 |  | 12 |
| gsm8k | test | 229 | 485 | 21.8 | 22.2 | 15.5 |  | 27 |
| gsm8k | all | 320 | 755 | 23.4 | 24.1 | 16.8 | [11.4, 27.6] | 39 |
| jeebench | dev | 188 | 1212 | 8.4 | 9.0 | 38.3 |  | 19 |
| jeebench | test | 457 | 2551 | 16.2 | 16.7 | 46.6 |  | 34 |
| jeebench | all | 645 | 3763 | 12.8 | 13.6 | 43.7 | [32.2, 66.9] | 53 |
| math500 | dev | 121 | 700 | 12.0 | 23.7 | 83.5 |  | 7 |
| math500 | test | 445 | 2414 | 14.9 | 28.4 | 106.2 |  | 19 |
| math500 | all | 566 | 3114 | 14.1 | 27.3 | 100.1 | [66.2, 182.1] | 26 |
| pooled (diagnostic only) | dev | 400 | 2182 | 13.3 | 18.9 | 42.2 |  | 38 |
| pooled (diagnostic only) | test | 1131 | 5450 | 17.6 | 25.7 | 51.4 |  | 80 |
| pooled (diagnostic only) | all | 1531 | 7632 | 16.2 | 23.6 | 48.5 | [39.3, 63.4] | 118 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 34 | 29 | 3 | +26 | 0.000 |
| strong vote | NOT licensed | 24 | 10 | 12 | -2 | 0.832 |
| moderate vote | licensed | 125 | 100 | 8 | +92 | 0.000 |
| moderate vote | NOT licensed | 10 | 9 | 1 | +8 | 0.021 |
| weak vote | licensed | 201 | 176 | 7 | +169 | 0.000 |
| weak vote | NOT licensed | 4 | 3 | 0 | +3 | 0.250 |
| ragged | licensed | 36 | 35 | 0 | +35 | 0.000 |
| **all buckets** | **licensed** | 396 | 340 | 18 | **+322** | 0.000 |
| **all buckets** | **NOT licensed** | 38 | 22 | 13 | **+9** | 0.175 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 6 | 5 | 0 | +5 | 0.062 |
| strong vote | NOT licensed | 14 | 6 | 7 | -1 | 1.000 |
| moderate vote | licensed | 40 | 26 | 8 | +18 | 0.003 |
| moderate vote | NOT licensed | 8 | 4 | 3 | +1 | 1.000 |
| weak vote | licensed | 67 | 35 | 3 | +32 | 0.000 |
| ragged | licensed | 7 | 3 | 1 | +2 | 0.625 |
| **all buckets** | **licensed** | 120 | 69 | 12 | **+57** | 0.000 |
| **all buckets** | **NOT licensed** | 22 | 10 | 10 | **+0** | 1.000 |

### A4: CVS accuracy (3810 scored; 396/434 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2500/3810 (65.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2557/3810 (67.1%) | 79 | 22 | +57 | 0.000 |
| Judge-select | 2831/3810 (74.3%) | 362 | 31 | +331 | 0.000 |
| CVS (licensed selection) | 2822/3810 (74.1%) | 340 | 18 | +322 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 292 | 27 | 0.000 |
| CVS vs Judge-select | 13 | 22 | 0.175 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1085/1188 (91.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1079/1188 (90.8%) | 6 | 12 | -6 | 0.238 |
| ESV v3 (strict SOUND) | 1095/1188 (92.2%) | 18 | 8 | +10 | 0.076 |
| Judge-select | 1112/1188 (93.6%) | 46 | 19 | +27 | 0.001 |
| CVS (licensed selection) | 1104/1188 (92.9%) | 26 | 7 | +19 | 0.001 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 33 | 8 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 23 | 14 | 0.188 |
| CVS vs Judge-select | 12 | 20 | 0.215 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 409/1158 (35.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 425/1158 (36.7%) | 24 | 8 | +16 | 0.007 |
| Judge-select | 579/1158 (50.0%) | 179 | 9 | +170 | 0.000 |
| CVS (licensed selection) | 579/1158 (50.0%) | 179 | 9 | +170 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 163 | 9 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1006/1464 (68.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 996/1464 (68.0%) | 41 | 51 | -10 | 0.348 |
| ESV v3 (strict SOUND) | 1037/1464 (70.8%) | 37 | 6 | +31 | 0.000 |
| Judge-select | 1140/1464 (77.9%) | 137 | 3 | +134 | 0.000 |
| CVS (licensed selection) | 1139/1464 (77.8%) | 135 | 2 | +133 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 158 | 15 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 106 | 4 | 0.000 |
| CVS vs Judge-select | 1 | 2 | 1.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 30 | 26 | 2 | +24 | 0.000 |
| strong vote | NOT licensed | 28 | 13 | 13 | +0 | 1.000 |
| moderate vote | licensed | 118 | 93 | 8 | +85 | 0.000 |
| moderate vote | NOT licensed | 17 | 16 | 1 | +15 | 0.000 |
| weak vote | licensed | 198 | 173 | 7 | +166 | 0.000 |
| weak vote | NOT licensed | 7 | 6 | 0 | +6 | 0.031 |
| ragged | licensed | 36 | 35 | 0 | +35 | 0.000 |
| **all buckets** | **licensed** | 382 | 327 | 17 | **+310** | 0.000 |
| **all buckets** | **NOT licensed** | 52 | 35 | 14 | **+21** | 0.004 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 5 | 4 | 0 | +4 | 0.125 |
| strong vote | NOT licensed | 15 | 7 | 7 | +0 | 1.000 |
| moderate vote | licensed | 39 | 24 | 9 | +15 | 0.014 |
| moderate vote | NOT licensed | 9 | 6 | 2 | +4 | 0.289 |
| weak vote | licensed | 67 | 35 | 3 | +32 | 0.000 |
| ragged | licensed | 7 | 3 | 1 | +2 | 0.625 |
| **all buckets** | **licensed** | 118 | 66 | 13 | **+53** | 0.000 |
| **all buckets** | **NOT licensed** | 24 | 13 | 9 | **+4** | 0.523 |

### A4: CVS accuracy (3810 scored; 382/434 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2500/3810 (65.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2557/3810 (67.1%) | 79 | 22 | +57 | 0.000 |
| Judge-select | 2831/3810 (74.3%) | 362 | 31 | +331 | 0.000 |
| CVS (licensed selection) | 2810/3810 (73.8%) | 327 | 17 | +310 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 284 | 31 | 0.000 |
| CVS vs Judge-select | 14 | 35 | 0.004 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1085/1188 (91.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1079/1188 (90.8%) | 6 | 12 | -6 | 0.238 |
| ESV v3 (strict SOUND) | 1095/1188 (92.2%) | 18 | 8 | +10 | 0.076 |
| Judge-select | 1112/1188 (93.6%) | 46 | 19 | +27 | 0.001 |
| CVS (licensed selection) | 1094/1188 (92.1%) | 16 | 7 | +9 | 0.093 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 24 | 9 | 0.014 |
| CVS vs ESV v3 (strict SOUND) | 17 | 18 | 1.000 |
| CVS vs Judge-select | 12 | 30 | 0.008 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 409/1158 (35.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 425/1158 (36.7%) | 24 | 8 | +16 | 0.007 |
| Judge-select | 579/1158 (50.0%) | 179 | 9 | +170 | 0.000 |
| CVS (licensed selection) | 577/1158 (49.8%) | 176 | 8 | +168 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 161 | 9 | 0.000 |
| CVS vs Judge-select | 1 | 3 | 0.625 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1006/1464 (68.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 996/1464 (68.0%) | 41 | 51 | -10 | 0.348 |
| ESV v3 (strict SOUND) | 1037/1464 (70.8%) | 37 | 6 | +31 | 0.000 |
| Judge-select | 1140/1464 (77.9%) | 137 | 3 | +134 | 0.000 |
| CVS (licensed selection) | 1139/1464 (77.8%) | 135 | 2 | +133 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 158 | 15 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 106 | 4 | 0.000 |
| CVS vs Judge-select | 1 | 2 | 1.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 24 | 20 | 3 | +17 | 0.000 |
| strong vote | NOT licensed | 16 | 6 | 9 | -3 | 0.607 |
| moderate vote | licensed | 79 | 64 | 5 | +59 | 0.000 |
| moderate vote | NOT licensed | 13 | 10 | 2 | +8 | 0.039 |
| weak vote | licensed | 129 | 113 | 5 | +108 | 0.000 |
| weak vote | NOT licensed | 13 | 13 | 0 | +13 | 0.000 |
| ragged | licensed | 22 | 21 | 0 | +21 | 0.000 |
| ragged | NOT licensed | 5 | 5 | 0 | +5 | 0.062 |
| **all buckets** | **licensed** | 254 | 218 | 13 | **+205** | 0.000 |
| **all buckets** | **NOT licensed** | 47 | 34 | 11 | **+23** | 0.001 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 2 | 2 | 0 | +2 | 0.500 |
| strong vote | NOT licensed | 11 | 5 | 5 | +0 | 1.000 |
| moderate vote | licensed | 19 | 13 | 4 | +9 | 0.049 |
| moderate vote | NOT licensed | 12 | 7 | 4 | +3 | 0.549 |
| weak vote | licensed | 45 | 24 | 3 | +21 | 0.000 |
| weak vote | NOT licensed | 6 | 3 | 0 | +3 | 0.250 |
| ragged | licensed | 3 | 1 | 1 | +0 | 1.000 |
| ragged | NOT licensed | 1 | 1 | 0 | +1 | 1.000 |
| **all buckets** | **licensed** | 69 | 40 | 8 | **+32** | 0.000 |
| **all buckets** | **NOT licensed** | 30 | 16 | 9 | **+7** | 0.230 |

### A4: CVS accuracy (2730 scored; 254/301 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1810/2730 (66.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 1849/2730 (67.7%) | 56 | 17 | +39 | 0.000 |
| Judge-select | 2038/2730 (74.7%) | 252 | 24 | +228 | 0.000 |
| CVS (licensed selection) | 2015/2730 (73.8%) | 218 | 13 | +205 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 186 | 20 | 0.000 |
| CVS vs Judge-select | 11 | 34 | 0.001 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 766/828 (92.5%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 764/828 (92.3%) | 6 | 8 | -2 | 0.791 |
| ESV v3 (strict SOUND) | 769/828 (92.9%) | 10 | 7 | +3 | 0.629 |
| Judge-select | 774/828 (93.5%) | 23 | 15 | +8 | 0.256 |
| CVS (licensed selection) | 773/828 (93.4%) | 12 | 5 | +7 | 0.143 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 16 | 7 | 0.093 |
| CVS vs ESV v3 (strict SOUND) | 11 | 7 | 0.481 |
| CVS vs Judge-select | 10 | 11 | 1.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 304/798 (38.1%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 314/798 (39.3%) | 15 | 5 | +10 | 0.041 |
| Judge-select | 415/798 (52.0%) | 118 | 7 | +111 | 0.000 |
| CVS (licensed selection) | 415/798 (52.0%) | 118 | 7 | +111 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 108 | 7 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 740/1104 (67.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 737/1104 (66.8%) | 33 | 36 | -3 | 0.810 |
| ESV v3 (strict SOUND) | 766/1104 (69.4%) | 31 | 5 | +26 | 0.000 |
| Judge-select | 849/1104 (76.9%) | 111 | 2 | +109 | 0.000 |
| CVS (licensed selection) | 827/1104 (74.9%) | 88 | 1 | +87 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 106 | 16 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 67 | 6 | 0.000 |
| CVS vs Judge-select | 1 | 23 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 107 | 669 | 0/107 (0.0%) | 0/669 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 10 | 50 | 0/10 (0.0%) | 0/50 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 3 | 6 | 0/3 (0.0%) | 0/6 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 174 | 17 | 174/174 (100.0%) | 17/17 (100.0%) | 1.0 |
| gsm8k | SOUND, flagged | 24 | 3 | 0/24 (0.0%) | 0/3 (0.0%) | n/a |
| gsm8k | unreadable | 2 | 10 | 0/2 (0.0%) | 0/10 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 440 | 3037 | 0/440 (0.0%) | 0/3037 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 58 | 516 | 0/58 (0.0%) | 0/516 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 12 | 79 | 0/12 (0.0%) | 0/79 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 101 | 51 | 100/101 (99.0%) | 43/51 (84.3%) | 1.2 |
| jeebench | SOUND, flagged | 26 | 7 | 0/26 (0.0%) | 0/7 (0.0%) | n/a |
| jeebench | unreadable | 8 | 73 | 0/8 (0.0%) | 0/73 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 254 | 2587 | 0/254 (0.0%) | 0/2587 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 35 | 336 | 0/35 (0.0%) | 0/336 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 9 | 55 | 0/9 (0.0%) | 0/55 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 233 | 90 | 223/233 (95.7%) | 45/90 (50.0%) | 1.9 |
| math500 | SOUND, flagged | 34 | 14 | 0/34 (0.0%) | 0/14 (0.0%) | n/a |
| math500 | unreadable | 1 | 32 | 0/1 (0.0%) | 0/32 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 801 | 6293 | 0/801 (0.0%) | 0/6293 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 103 | 902 | 0/103 (0.0%) | 0/902 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 24 | 140 | 0/24 (0.0%) | 0/140 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 508 | 158 | 497/508 (97.8%) | 105/158 (66.5%) | 1.5 |
| pooled | SOUND, flagged | 84 | 24 | 0/84 (0.0%) | 0/24 (0.0%) | n/a |
| pooled | unreadable | 11 | 115 | 0/11 (0.0%) | 0/115 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 107 | 669 | 75/107 (70.1%) | 25/669 (3.7%) | 18.8 |
| gsm8k | FLAWED, step or fact | 10 | 50 | 7/10 (70.0%) | 3/50 (6.0%) | 11.7 |
| gsm8k | FLAWED, unlocalised | 3 | 6 | 3/3 (100.0%) | 0/6 (0.0%) | inf |
| gsm8k | SOUND, 0 flags | 174 | 17 | 168/174 (96.6%) | 8/17 (47.1%) | 2.1 |
| gsm8k | SOUND, flagged | 24 | 3 | 23/24 (95.8%) | 3/3 (100.0%) | 1.0 |
| gsm8k | unreadable | 2 | 10 | 1/2 (50.0%) | 0/10 (0.0%) | inf |
| jeebench | FLAWED, step + fact | 440 | 3037 | 227/440 (51.6%) | 41/3037 (1.4%) | 38.2 |
| jeebench | FLAWED, step or fact | 58 | 516 | 38/58 (65.5%) | 8/516 (1.6%) | 42.3 |
| jeebench | FLAWED, unlocalised | 12 | 79 | 8/12 (66.7%) | 1/79 (1.3%) | 52.7 |
| jeebench | SOUND, 0 flags | 101 | 51 | 95/101 (94.1%) | 3/51 (5.9%) | 16.0 |
| jeebench | SOUND, flagged | 26 | 7 | 25/26 (96.2%) | 0/7 (0.0%) | inf |
| jeebench | unreadable | 8 | 73 | 4/8 (50.0%) | 0/73 (0.0%) | inf |
| math500 | FLAWED, step + fact | 254 | 2587 | 181/254 (71.3%) | 10/2587 (0.4%) | 184.3 |
| math500 | FLAWED, step or fact | 35 | 336 | 28/35 (80.0%) | 1/336 (0.3%) | 268.8 |
| math500 | FLAWED, unlocalised | 9 | 55 | 8/9 (88.9%) | 0/55 (0.0%) | inf |
| math500 | SOUND, 0 flags | 233 | 90 | 222/233 (95.3%) | 11/90 (12.2%) | 7.8 |
| math500 | SOUND, flagged | 34 | 14 | 33/34 (97.1%) | 4/14 (28.6%) | 3.4 |
| math500 | unreadable | 1 | 32 | 1/1 (100.0%) | 0/32 (0.0%) | inf |
| pooled | FLAWED, step + fact | 801 | 6293 | 483/801 (60.3%) | 76/6293 (1.2%) | 49.9 |
| pooled | FLAWED, step or fact | 103 | 902 | 73/103 (70.9%) | 12/902 (1.3%) | 53.3 |
| pooled | FLAWED, unlocalised | 24 | 140 | 19/24 (79.2%) | 1/140 (0.7%) | 110.8 |
| pooled | SOUND, 0 flags | 508 | 158 | 485/508 (95.5%) | 22/158 (13.9%) | 6.9 |
| pooled | SOUND, flagged | 84 | 24 | 81/84 (96.4%) | 7/24 (29.2%) | 3.3 |
| pooled | unreadable | 11 | 115 | 6/11 (54.5%) | 0/115 (0.0%) | inf |
