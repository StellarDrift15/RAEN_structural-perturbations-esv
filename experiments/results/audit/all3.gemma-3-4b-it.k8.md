# Eq. (2) audit (checker `gemma-3-4b-it`, k = 8, bar conditioned on split)

Offline re-scoring of stored records; no model calls. Dev pairs are < 60, test pairs >= 60. Every fit is **per benchmark**.

## jeebench

Solvers: granite-4.2-8b, mistral-nemo, phi-4. Instances: 1157.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 31 | 71 | 102 |
| 6-2 | strong vote | 8 | 36 | 44 |
| 6-1-1 | strong vote | 14 | 26 | 40 |
| 5-3 | moderate vote | 4 | 10 | 14 |
| 5-2-1 | moderate vote | 15 | 25 | 40 |
| 5-1-1-1 | moderate vote | 6 | 16 | 22 |
| 4-3-1 | moderate vote | 8 | 26 | 34 |
| 4-2-2 | moderate vote | 5 | 13 | 18 |
| 4-2-1-1 | moderate vote | 23 | 21 | 44 |
| 4-1-1-1-1 | moderate vote | 9 | 11 | 20 |
| 4-4 | weak vote | 7 | 9 | 16 |
| 3-3-2 | weak vote | 4 | 10 | 14 |
| 3-3-1-1 | weak vote | 3 | 10 | 13 |
| 3-2-2-1 | weak vote | 6 | 22 | 28 |
| 3-2-1-1-1 | weak vote | 20 | 33 | 53 |
| 3-1-1-1-1-1 | weak vote | 13 | 21 | 34 |
| 2-2-2-2 | weak vote | 1 | 3 | 4 |
| 2-2-2-1-1 | weak vote | 4 | 9 | 13 |
| 2-2-1-1-1-1 | weak vote | 14 | 22 | 36 |
| 2-1-1-1-1-1-1 | weak vote | 17 | 49 | 66 |
| 1-1-1-1-1-1-1-1 | weak vote | 13 | 29 | 42 |
| ragged | ragged | 44 | 104 | 148 |

Gate closed (unanimous, no call): 312. Gate open: 845.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 435.0 | 169.6 | 207.4 | 88/102 | 3/102 |
| 6-2 | strong vote | 3.0 | 3.9 | 3.7 | 23/44 | 10/44 |
| 6-1-1 | strong vote | 8.0 | 36.8 | 19.4 | 26/40 | 7/80 |
| 5-3 | moderate vote | n/a | 6.0 | 17.3 | 8/14 | 1/14 |
| 5-2-1 | moderate vote | 18.0 | 10.9 | 13.0 | 26/40 | 10/80 |
| 5-1-1-1 | moderate vote | 8.0 | 103.4 | 36.8 | 14/22 | 3/66 |
| 4-3-1 | moderate vote | 0.7 | 1.6 | 1.3 | 11/34 | 18/68 |
| 4-2-2 | moderate vote | 1.6 | 3.6 | 2.8 | 8/18 | 8/36 |
| 4-2-1-1 | moderate vote | 1.7 | 7.1 | 3.3 | 15/44 | 18/132 |
| 4-1-1-1-1 | moderate vote | 28.0 | 17.5 | 21.0 | 9/20 | 3/80 |
| 4-4 | weak vote | 0.0 | 1.6 | 0.4 | 6/16 | 10/16 |
| 3-3-2 | weak vote | 1.0 | 1.0 | 1.0 | 4/14 | 8/28 |
| 3-3-1-1 | weak vote | 16.0 | 2.8 | 4.3 | 5/13 | 5/39 |
| 3-2-2-1 | weak vote | 4.0 | 2.9 | 3.0 | 10/28 | 13/84 |
| 3-2-1-1-1 | weak vote | 1.4 | 3.4 | 2.7 | 11/53 | 19/212 |
| 3-1-1-1-1-1 | weak vote | 5.7 | 2.0 | 2.8 | 5/34 | 10/170 |
| 2-2-2-2 | weak vote | 0.0 | 0.0 | 0.0 | 0/4 | 4/12 |
| 2-2-2-1-1 | weak vote | 5.0 | 1.4 | 2.2 | 2/13 | 4/52 |
| 2-2-1-1-1-1 | weak vote | 1.0 | 4.3 | 2.8 | 6/36 | 12/180 |
| 2-1-1-1-1-1-1 | weak vote | 3.1 | 2.9 | 2.9 | 6/66 | 13/396 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | 4.9 | 2.4 | 2/42 | 6/294 |
| ragged | ragged | 2.8 | 4.7 | 4.0 | 53/148 | 47/385 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 217.2 | 85.7 | 104.0 |
| 2-vote over a 7-vote majority | 78.8 | 23.1 | 30.9 |
| 3-vote over a 7-vote majority | 38.5 | 12.1 | 15.8 |
| 4-vote over a 7-vote majority | 27.6 | 6.3 | 9.3 |
| 5-vote over a 7-vote majority | 5.8 | 3.3 | 3.6 |
| 6-vote over a 7-vote majority | 10.4 | 2.7 | 3.7 |
| 1-vote over a 6-vote majority | 21.0 | 32.1 | 28.4 |
| 2-vote over a 6-vote majority | 7.6 | 8.6 | 8.4 |
| 3-vote over a 6-vote majority | 3.7 | 4.5 | 4.3 |
| 4-vote over a 6-vote majority | 2.7 | 2.4 | 2.5 |
| 5-vote over a 6-vote majority | 0.6 | 1.2 | 1.0 |
| 1-vote over a 5-vote majority | 37.4 | 26.1 | 28.9 |
| 2-vote over a 5-vote majority | 13.6 | 7.0 | 8.6 |
| 3-vote over a 5-vote majority | 6.6 | 3.7 | 4.4 |
| 4-vote over a 5-vote majority | 4.8 | 1.9 | 2.6 |
| 1-vote over a 4-vote majority | 7.9 | 13.6 | 11.2 |
| 2-vote over a 4-vote majority | 2.9 | 3.7 | 3.3 |
| 3-vote over a 4-vote majority | 1.4 | 1.9 | 1.7 |
| 1-vote over a 3-vote majority | 5.6 | 7.1 | 6.6 |
| 2-vote over a 3-vote majority | 2.0 | 1.9 | 2.0 |
| 1-vote over a 2-vote majority | 2.8 | 3.7 | 3.4 |

## math500

Solvers: granite-4.2-8b, mistral-nemo, phi-4. Instances: 1464.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 26 | 97 | 123 |
| 6-2 | strong vote | 7 | 26 | 33 |
| 6-1-1 | strong vote | 12 | 38 | 50 |
| 5-3 | moderate vote | 4 | 15 | 19 |
| 5-2-1 | moderate vote | 4 | 18 | 22 |
| 5-1-1-1 | moderate vote | 4 | 21 | 25 |
| 4-3-1 | moderate vote | 1 | 12 | 13 |
| 4-2-2 | moderate vote | 0 | 5 | 5 |
| 4-2-1-1 | moderate vote | 4 | 13 | 17 |
| 4-1-1-1-1 | moderate vote | 5 | 30 | 35 |
| 4-4 | weak vote | 0 | 3 | 3 |
| 3-3-2 | weak vote | 0 | 5 | 5 |
| 3-3-1-1 | weak vote | 5 | 7 | 12 |
| 3-2-2-1 | weak vote | 0 | 7 | 7 |
| 3-2-1-1-1 | weak vote | 9 | 31 | 40 |
| 3-1-1-1-1-1 | weak vote | 11 | 23 | 34 |
| 2-2-2-2 | weak vote | 1 | 0 | 1 |
| 2-2-2-1-1 | weak vote | 0 | 7 | 7 |
| 2-2-1-1-1-1 | weak vote | 6 | 29 | 35 |
| 2-1-1-1-1-1-1 | weak vote | 14 | 48 | 62 |
| 1-1-1-1-1-1-1-1 | weak vote | 23 | 63 | 86 |
| ragged | ragged | 5 | 18 | 23 |

Gate closed (unanimous, no call): 807. Gate open: 657.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | inf | 1234.3 | 1753.7 | 115/123 | 1/123 |
| 6-2 | strong vote | 36.0 | 25.6 | 26.9 | 26/33 | 4/33 |
| 6-1-1 | strong vote | n/a | inf | inf | 48/50 | 0/100 |
| 5-3 | moderate vote | 9.0 | 1.0 | 1.5 | 9/19 | 7/19 |
| 5-2-1 | moderate vote | 2.3 | 17.3 | 12.0 | 12/22 | 4/44 |
| 5-1-1-1 | moderate vote | 5.0 | 29.5 | 20.4 | 16/25 | 6/75 |
| 4-3-1 | moderate vote | n/a | 7.0 | 8.8 | 8/13 | 4/26 |
| 4-2-2 | moderate vote | n/a | n/a | n/a | 5/5 | 0/10 |
| 4-2-1-1 | moderate vote | inf | 14.0 | 21.5 | 11/17 | 4/51 |
| 4-1-1-1-1 | moderate vote | 28.5 | 58.0 | 51.8 | 23/35 | 5/140 |
| 4-4 | weak vote | n/a | 1.0 | 1.0 | 1/3 | 1/3 |
| 3-3-2 | weak vote | n/a | 2.7 | 2.7 | 2/5 | 2/10 |
| 3-3-1-1 | weak vote | 56.0 | 0.7 | 4.4 | 5/12 | 5/36 |
| 3-2-2-1 | weak vote | n/a | 23.8 | 23.8 | 5/7 | 2/21 |
| 3-2-1-1-1 | weak vote | 8.8 | 5.9 | 6.4 | 16/40 | 15/160 |
| 3-1-1-1-1-1 | weak vote | inf | 19.9 | 34.5 | 13/34 | 3/170 |
| 2-2-2-2 | weak vote | 0.0 | n/a | 0.0 | 0/1 | 1/3 |
| 2-2-2-1-1 | weak vote | n/a | 1.0 | 1.0 | 1/7 | 4/28 |
| 2-2-1-1-1-1 | weak vote | 2.8 | 4.3 | 4.0 | 8/35 | 12/175 |
| 2-1-1-1-1-1-1 | weak vote | 6.8 | 3.9 | 4.2 | 12/62 | 20/372 |
| 1-1-1-1-1-1-1-1 | weak vote | 1.4 | 0.6 | 0.9 | 2/86 | 16/602 |
| ragged | ragged | inf | 14.7 | 20.1 | 13/23 | 4/66 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 925.0 | 362.6 | 429.6 |
| 2-vote over a 7-vote majority | 130.6 | 54.6 | 63.2 |
| 3-vote over a 7-vote majority | 33.3 | 20.6 | 22.0 |
| 4-vote over a 7-vote majority | 10.7 | 6.8 | 7.5 |
| 5-vote over a 7-vote majority | 18.8 | 9.2 | 10.4 |
| 6-vote over a 7-vote majority | 1.3 | 1.8 | 1.7 |
| 1-vote over a 6-vote majority | 703.0 | 200.9 | 252.3 |
| 2-vote over a 6-vote majority | 99.2 | 30.2 | 37.1 |
| 3-vote over a 6-vote majority | 25.3 | 11.4 | 12.9 |
| 4-vote over a 6-vote majority | 8.1 | 3.8 | 4.4 |
| 5-vote over a 6-vote majority | 14.2 | 5.1 | 6.1 |
| 1-vote over a 5-vote majority | 49.3 | 39.2 | 41.2 |
| 2-vote over a 5-vote majority | 7.0 | 5.9 | 6.1 |
| 3-vote over a 5-vote majority | 1.8 | 2.2 | 2.1 |
| 4-vote over a 5-vote majority | 0.6 | 0.7 | 0.7 |
| 1-vote over a 4-vote majority | 86.3 | 53.0 | 57.6 |
| 2-vote over a 4-vote majority | 12.2 | 8.0 | 8.5 |
| 3-vote over a 4-vote majority | 3.1 | 3.0 | 3.0 |
| 1-vote over a 3-vote majority | 27.8 | 17.6 | 19.5 |
| 2-vote over a 3-vote majority | 3.9 | 2.7 | 2.9 |
| 1-vote over a 2-vote majority | 7.1 | 6.6 | 6.8 |

## gsm8k

Solvers: granite-4.2-8b, mistral-nemo, phi-4. Instances: 1188.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 24 | 66 | 90 |
| 6-2 | strong vote | 8 | 24 | 32 |
| 6-1-1 | strong vote | 8 | 23 | 31 |
| 5-3 | moderate vote | 4 | 14 | 18 |
| 5-2-1 | moderate vote | 5 | 15 | 20 |
| 5-1-1-1 | moderate vote | 11 | 10 | 21 |
| 4-3-1 | moderate vote | 3 | 7 | 10 |
| 4-2-2 | moderate vote | 0 | 2 | 2 |
| 4-2-1-1 | moderate vote | 3 | 5 | 8 |
| 4-1-1-1-1 | moderate vote | 1 | 11 | 12 |
| 4-4 | weak vote | 2 | 4 | 6 |
| 3-3-1-1 | weak vote | 1 | 2 | 3 |
| 3-2-2-1 | weak vote | 1 | 2 | 3 |
| 3-2-1-1-1 | weak vote | 1 | 5 | 6 |
| 3-1-1-1-1-1 | weak vote | 6 | 3 | 9 |
| 2-2-2-1-1 | weak vote | 1 | 1 | 2 |
| 2-2-1-1-1-1 | weak vote | 2 | 4 | 6 |
| 2-1-1-1-1-1-1 | weak vote | 4 | 4 | 8 |
| 1-1-1-1-1-1-1-1 | weak vote | 1 | 2 | 3 |
| ragged | ragged | 0 | 6 | 6 |

Gate closed (unanimous, no call): 892. Gate open: 296.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 253.0 | 441.0 | 365.5 | 85/90 | 4/90 |
| 6-2 | strong vote | 49.0 | 35.0 | 37.8 | 27/32 | 4/32 |
| 6-1-1 | strong vote | inf | 213.8 | 317.2 | 26/31 | 1/62 |
| 5-3 | moderate vote | 0.3 | 6.3 | 3.1 | 11/18 | 6/18 |
| 5-2-1 | moderate vote | n/a | n/a | n/a | 20/20 | 0/40 |
| 5-1-1-1 | moderate vote | 26.7 | 116.0 | 47.2 | 16/21 | 4/63 |
| 4-3-1 | moderate vote | 0.0 | 78.0 | 6.0 | 6/10 | 4/20 |
| 4-2-2 | moderate vote | n/a | 0.0 | 0.0 | 0/2 | 2/4 |
| 4-2-1-1 | moderate vote | 1.8 | 56.0 | 11.7 | 5/8 | 3/24 |
| 4-1-1-1-1 | moderate vote | 0.0 | 36.4 | 22.0 | 8/12 | 4/48 |
| 4-4 | weak vote | 0.0 | inf | 2.5 | 2/6 | 1/6 |
| 3-3-1-1 | weak vote | 0.0 | 5.0 | 1.8 | 1/3 | 2/9 |
| 3-2-2-1 | weak vote | inf | n/a | inf | 2/3 | 0/9 |
| 3-2-1-1-1 | weak vote | 0.0 | 76.0 | 22.0 | 4/6 | 2/24 |
| 3-1-1-1-1-1 | weak vote | inf | 7.0 | 55.0 | 5/9 | 1/45 |
| 2-2-2-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/2 | 2/8 |
| 2-2-1-1-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/6 | 5/30 |
| 2-1-1-1-1-1-1 | weak vote | 7.7 | 11.0 | 9.0 | 3/8 | 3/48 |
| 1-1-1-1-1-1-1-1 | weak vote | inf | inf | inf | 0/3 | 0/21 |
| ragged | ragged | n/a | inf | inf | 4/6 | 0/10 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 254.6 | 351.2 | 314.8 |
| 2-vote over a 7-vote majority | 36.1 | 173.3 | 100.9 |
| 3-vote over a 7-vote majority | 7.7 | 43.8 | 24.7 |
| 4-vote over a 7-vote majority | 49.5 | 14.0 | 17.0 |
| 5-vote over a 7-vote majority | 4.7 | 3.7 | 4.2 |
| 6-vote over a 7-vote majority | 1.6 | 4.1 | 3.1 |
| 1-vote over a 6-vote majority | 162.0 | 85.7 | 101.9 |
| 2-vote over a 6-vote majority | 23.0 | 42.3 | 32.6 |
| 3-vote over a 6-vote majority | 4.9 | 10.7 | 8.0 |
| 4-vote over a 6-vote majority | 31.5 | 3.4 | 5.5 |
| 5-vote over a 6-vote majority | 3.0 | 0.9 | 1.4 |
| 1-vote over a 5-vote majority | 54.0 | 94.8 | 74.1 |
| 2-vote over a 5-vote majority | 7.7 | 46.7 | 23.7 |
| 3-vote over a 5-vote majority | 1.6 | 11.8 | 5.8 |
| 4-vote over a 5-vote majority | 10.5 | 3.8 | 4.0 |
| 1-vote over a 4-vote majority | 5.1 | 25.1 | 18.5 |
| 2-vote over a 4-vote majority | 0.7 | 12.4 | 5.9 |
| 3-vote over a 4-vote majority | 0.2 | 3.1 | 1.5 |
| 1-vote over a 3-vote majority | 33.1 | 8.0 | 12.7 |
| 2-vote over a 3-vote majority | 4.7 | 4.0 | 4.1 |
| 1-vote over a 2-vote majority | 7.0 | 2.0 | 3.1 |

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| gsm8k | dev | 76 | 211 | 1.8 | 3.8 | 2.4 |  | 40 |
| gsm8k | test | 197 | 423 | 1.9 | 3.1 | 2.7 |  | 78 |
| gsm8k | all | 273 | 634 | 1.9 | 3.3 | 2.6 | [2.0, 3.2] | 118 |
| jeebench | dev | 180 | 928 | 1.1 | 1.9 | 1.4 |  | 186 |
| jeebench | test | 390 | 1917 | 1.2 | 2.2 | 1.6 |  | 395 |
| jeebench | all | 570 | 2845 | 1.2 | 2.1 | 1.5 | [1.3, 1.8] | 581 |
| math500 | dev | 96 | 559 | 1.4 | 3.9 | 3.0 |  | 85 |
| math500 | test | 375 | 1894 | 1.6 | 4.0 | 2.9 |  | 299 |
| math500 | all | 471 | 2453 | 1.5 | 4.0 | 2.9 | [2.5, 3.4] | 384 |
| pooled (diagnostic only) | dev | 352 | 1698 | 1.3 | 2.8 | 2.0 |  | 311 |
| pooled (diagnostic only) | test | 962 | 4234 | 1.4 | 3.0 | 2.2 |  | 772 |
| pooled (diagnostic only) | all | 1314 | 5932 | 1.4 | 3.0 | 2.2 | [2.0, 2.4] | 1083 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 192 | 13 | 152 | -139 | 0.000 |
| moderate vote | licensed | 24 | 9 | 10 | -1 | 1.000 |
| moderate vote | NOT licensed | 201 | 29 | 118 | -89 | 0.000 |
| weak vote | licensed | 104 | 24 | 10 | +14 | 0.024 |
| weak vote | NOT licensed | 336 | 33 | 72 | -39 | 0.000 |
| ragged | NOT licensed | 120 | 16 | 42 | -26 | 0.001 |
| **all buckets** | **licensed** | 128 | 33 | 20 | **+13** | 0.098 |
| **all buckets** | **NOT licensed** | 849 | 91 | 384 | **-293** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 126 | 12 | 102 | -90 | 0.000 |
| moderate vote | licensed | 15 | 3 | 5 | -2 | 0.727 |
| moderate vote | NOT licensed | 117 | 15 | 74 | -59 | 0.000 |
| weak vote | licensed | 45 | 8 | 7 | +1 | 1.000 |
| weak vote | NOT licensed | 164 | 13 | 35 | -22 | 0.002 |
| ragged | NOT licensed | 66 | 11 | 28 | -17 | 0.009 |
| **all buckets** | **licensed** | 60 | 11 | 12 | **-1** | 1.000 |
| **all buckets** | **NOT licensed** | 473 | 51 | 239 | **-188** | 0.000 |

### A4: CVS accuracy (3809 scored; 128/977 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2893/3809 (76.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2704/3809 (71.0%) | 62 | 251 | -189 | 0.000 |
| Judge-select | 2613/3809 (68.6%) | 124 | 404 | -280 | 0.000 |
| CVS (licensed selection) | 2906/3809 (76.3%) | 33 | 20 | +13 | 0.098 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 275 | 73 | 0.000 |
| CVS vs Judge-select | 384 | 91 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1188 (92.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1101/1188 (92.7%) | 4 | 6 | -2 | 0.754 |
| ESV v3 (strict SOUND) | 1062/1188 (89.4%) | 9 | 50 | -41 | 0.000 |
| Judge-select | 1048/1188 (88.2%) | 20 | 75 | -55 | 0.000 |
| CVS (licensed selection) | 1106/1188 (93.1%) | 5 | 2 | +3 | 0.453 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 10 | 5 | 0.302 |
| CVS vs ESV v3 (strict SOUND) | 55 | 11 | 0.000 |
| CVS vs Judge-select | 73 | 15 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 641/1157 (55.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 555/1157 (48.0%) | 34 | 120 | -86 | 0.000 |
| Judge-select | 520/1157 (44.9%) | 65 | 186 | -121 | 0.000 |
| CVS (licensed selection) | 648/1157 (56.0%) | 19 | 12 | +7 | 0.281 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 133 | 40 | 0.000 |
| CVS vs Judge-select | 174 | 46 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1149/1464 (78.5%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1134/1464 (77.5%) | 26 | 41 | -15 | 0.086 |
| ESV v3 (strict SOUND) | 1087/1464 (74.2%) | 19 | 81 | -62 | 0.000 |
| Judge-select | 1045/1464 (71.4%) | 39 | 143 | -104 | 0.000 |
| CVS (licensed selection) | 1152/1464 (78.7%) | 9 | 6 | +3 | 0.607 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 47 | 29 | 0.050 |
| CVS vs ESV v3 (strict SOUND) | 87 | 22 | 0.000 |
| CVS vs Judge-select | 137 | 30 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 192 | 13 | 152 | -139 | 0.000 |
| moderate vote | licensed | 25 | 8 | 12 | -4 | 0.503 |
| moderate vote | NOT licensed | 200 | 30 | 116 | -86 | 0.000 |
| weak vote | licensed | 104 | 21 | 13 | +8 | 0.229 |
| weak vote | NOT licensed | 336 | 36 | 69 | -33 | 0.002 |
| ragged | NOT licensed | 120 | 16 | 42 | -26 | 0.001 |
| **all buckets** | **licensed** | 129 | 29 | 25 | **+4** | 0.683 |
| **all buckets** | **NOT licensed** | 848 | 95 | 379 | **-284** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 126 | 12 | 102 | -90 | 0.000 |
| moderate vote | licensed | 14 | 3 | 4 | -1 | 1.000 |
| moderate vote | NOT licensed | 118 | 15 | 75 | -60 | 0.000 |
| weak vote | licensed | 53 | 7 | 16 | -9 | 0.093 |
| weak vote | NOT licensed | 156 | 14 | 26 | -12 | 0.081 |
| ragged | NOT licensed | 66 | 11 | 28 | -17 | 0.009 |
| **all buckets** | **licensed** | 67 | 10 | 20 | **-10** | 0.099 |
| **all buckets** | **NOT licensed** | 466 | 52 | 231 | **-179** | 0.000 |

### A4: CVS accuracy (3809 scored; 129/977 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2893/3809 (76.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2704/3809 (71.0%) | 62 | 251 | -189 | 0.000 |
| Judge-select | 2613/3809 (68.6%) | 124 | 404 | -280 | 0.000 |
| CVS (licensed selection) | 2897/3809 (76.1%) | 29 | 25 | +4 | 0.683 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 271 | 78 | 0.000 |
| CVS vs Judge-select | 379 | 95 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1103/1188 (92.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1101/1188 (92.7%) | 4 | 6 | -2 | 0.754 |
| ESV v3 (strict SOUND) | 1062/1188 (89.4%) | 9 | 50 | -41 | 0.000 |
| Judge-select | 1048/1188 (88.2%) | 20 | 75 | -55 | 0.000 |
| CVS (licensed selection) | 1102/1188 (92.8%) | 3 | 4 | -1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 8 | 7 | 1.000 |
| CVS vs ESV v3 (strict SOUND) | 53 | 13 | 0.000 |
| CVS vs Judge-select | 71 | 17 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 641/1157 (55.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 555/1157 (48.0%) | 34 | 120 | -86 | 0.000 |
| Judge-select | 520/1157 (44.9%) | 65 | 186 | -121 | 0.000 |
| CVS (licensed selection) | 645/1157 (55.7%) | 18 | 14 | +4 | 0.597 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 132 | 42 | 0.000 |
| CVS vs Judge-select | 172 | 47 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1149/1464 (78.5%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1134/1464 (77.5%) | 26 | 41 | -15 | 0.086 |
| ESV v3 (strict SOUND) | 1087/1464 (74.2%) | 19 | 81 | -62 | 0.000 |
| Judge-select | 1045/1464 (71.4%) | 39 | 143 | -104 | 0.000 |
| CVS (licensed selection) | 1150/1464 (78.6%) | 8 | 7 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 46 | 30 | 0.085 |
| CVS vs ESV v3 (strict SOUND) | 86 | 23 | 0.000 |
| CVS vs Judge-select | 136 | 31 | 0.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 138 | 9 | 106 | -97 | 0.000 |
| moderate vote | licensed | 44 | 8 | 29 | -21 | 0.001 |
| moderate vote | NOT licensed | 115 | 18 | 66 | -48 | 0.000 |
| weak vote | licensed | 145 | 22 | 25 | -3 | 0.771 |
| weak vote | NOT licensed | 175 | 22 | 40 | -18 | 0.030 |
| ragged | NOT licensed | 89 | 11 | 33 | -22 | 0.001 |
| **all buckets** | **licensed** | 189 | 30 | 54 | **-24** | 0.012 |
| **all buckets** | **NOT licensed** | 517 | 60 | 245 | **-185** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 91 | 7 | 73 | -66 | 0.000 |
| moderate vote | licensed | 39 | 7 | 22 | -15 | 0.008 |
| moderate vote | NOT licensed | 57 | 7 | 34 | -27 | 0.000 |
| weak vote | licensed | 62 | 4 | 15 | -11 | 0.019 |
| weak vote | NOT licensed | 82 | 10 | 19 | -9 | 0.136 |
| ragged | NOT licensed | 46 | 6 | 20 | -14 | 0.009 |
| **all buckets** | **licensed** | 101 | 11 | 37 | **-26** | 0.000 |
| **all buckets** | **NOT licensed** | 276 | 30 | 146 | **-116** | 0.000 |

### A4: CVS accuracy (2730 scored; 189/706 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2084/2730 (76.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 1942/2730 (71.1%) | 41 | 183 | -142 | 0.000 |
| Judge-select | 1875/2730 (68.7%) | 90 | 299 | -209 | 0.000 |
| CVS (licensed selection) | 2060/2730 (75.5%) | 30 | 54 | -24 | 0.012 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 189 | 71 | 0.000 |
| CVS vs Judge-select | 245 | 60 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 774/828 (93.5%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 773/828 (93.4%) | 3 | 4 | -1 | 1.000 |
| ESV v3 (strict SOUND) | 738/828 (89.1%) | 4 | 40 | -36 | 0.000 |
| Judge-select | 731/828 (88.3%) | 13 | 56 | -43 | 0.000 |
| CVS (licensed selection) | 760/828 (91.8%) | 6 | 20 | -14 | 0.009 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 9 | 22 | 0.029 |
| CVS vs ESV v3 (strict SOUND) | 39 | 17 | 0.005 |
| CVS vs Judge-select | 36 | 7 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 456/798 (57.1%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 395/798 (49.5%) | 19 | 80 | -61 | 0.000 |
| Judge-select | 371/798 (46.5%) | 47 | 132 | -85 | 0.000 |
| CVS (licensed selection) | 451/798 (56.5%) | 18 | 23 | -5 | 0.533 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 89 | 33 | 0.000 |
| CVS vs Judge-select | 109 | 29 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 854/1104 (77.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 846/1104 (76.6%) | 21 | 29 | -8 | 0.322 |
| ESV v3 (strict SOUND) | 809/1104 (73.3%) | 18 | 63 | -45 | 0.000 |
| Judge-select | 773/1104 (70.0%) | 30 | 111 | -81 | 0.000 |
| CVS (licensed selection) | 849/1104 (76.9%) | 6 | 11 | -5 | 0.332 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 29 | 26 | 0.788 |
| CVS vs ESV v3 (strict SOUND) | 61 | 21 | 0.000 |
| CVS vs Judge-select | 100 | 24 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 99 | 412 | 0/99 (0.0%) | 0/412 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 2 | 1 | 0/2 (0.0%) | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 2 | 10 | 0/2 (0.0%) | 0/10 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 161 | 196 | 154/161 (95.7%) | 108/196 (55.1%) | 1.7 |
| gsm8k | SOUND, flagged | 9 | 15 | 0/9 (0.0%) | 0/15 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 238 | 1395 | 0/238 (0.0%) | 0/1395 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 9 | - | 0/9 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 17 | 93 | 0/17 (0.0%) | 0/93 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 285 | 1194 | 200/285 (70.2%) | 477/1194 (39.9%) | 1.8 |
| jeebench | SOUND, flagged | 26 | 146 | 0/26 (0.0%) | 0/146 (0.0%) | n/a |
| jeebench | unreadable | 4 | 8 | 0/4 (0.0%) | 0/8 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 177 | 1365 | 0/177 (0.0%) | 0/1365 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 1 | 13 | 0/1 (0.0%) | 0/13 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 11 | 113 | 0/11 (0.0%) | 0/113 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 271 | 867 | 240/271 (88.6%) | 315/867 (36.3%) | 2.4 |
| math500 | SOUND, flagged | 11 | 92 | 0/11 (0.0%) | 0/92 (0.0%) | n/a |
| math500 | unreadable | 0 | 3 | - | 0/3 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 514 | 3172 | 0/514 (0.0%) | 0/3172 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 3 | 23 | 0/3 (0.0%) | 0/23 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 30 | 216 | 0/30 (0.0%) | 0/216 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 717 | 2257 | 594/717 (82.8%) | 900/2257 (39.9%) | 2.1 |
| pooled | SOUND, flagged | 46 | 253 | 0/46 (0.0%) | 0/253 (0.0%) | n/a |
| pooled | unreadable | 4 | 11 | 0/4 (0.0%) | 0/11 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 99 | 412 | 38/99 (38.4%) | 55/412 (13.3%) | 2.9 |
| gsm8k | FLAWED, step or fact | 2 | 1 | 1/2 (50.0%) | 0/1 (0.0%) | inf |
| gsm8k | FLAWED, unlocalised | 2 | 10 | 0/2 (0.0%) | 2/10 (20.0%) | 0.0 |
| gsm8k | SOUND, 0 flags | 161 | 196 | 88/161 (54.7%) | 59/196 (30.1%) | 1.8 |
| gsm8k | SOUND, flagged | 9 | 15 | 4/9 (44.4%) | 2/15 (13.3%) | 3.3 |
| jeebench | FLAWED, step + fact | 238 | 1395 | 61/238 (25.6%) | 238/1395 (17.1%) | 1.5 |
| jeebench | FLAWED, step or fact | 0 | 9 | - | 1/9 (11.1%) | n/a |
| jeebench | FLAWED, unlocalised | 17 | 93 | 9/17 (52.9%) | 13/93 (14.0%) | 3.8 |
| jeebench | SOUND, 0 flags | 285 | 1194 | 97/285 (34.0%) | 300/1194 (25.1%) | 1.4 |
| jeebench | SOUND, flagged | 26 | 146 | 7/26 (26.9%) | 28/146 (19.2%) | 1.4 |
| jeebench | unreadable | 4 | 8 | 2/4 (50.0%) | 1/8 (12.5%) | 4.0 |
| math500 | FLAWED, step + fact | 177 | 1365 | 56/177 (31.6%) | 165/1365 (12.1%) | 2.6 |
| math500 | FLAWED, step or fact | 1 | 13 | 0/1 (0.0%) | 2/13 (15.4%) | 0.0 |
| math500 | FLAWED, unlocalised | 11 | 113 | 3/11 (27.3%) | 9/113 (8.0%) | 3.4 |
| math500 | SOUND, 0 flags | 271 | 867 | 152/271 (56.1%) | 187/867 (21.6%) | 2.6 |
| math500 | SOUND, flagged | 11 | 92 | 3/11 (27.3%) | 20/92 (21.7%) | 1.3 |
| math500 | unreadable | 0 | 3 | - | 1/3 (33.3%) | n/a |
| pooled | FLAWED, step + fact | 514 | 3172 | 155/514 (30.2%) | 458/3172 (14.4%) | 2.1 |
| pooled | FLAWED, step or fact | 3 | 23 | 1/3 (33.3%) | 3/23 (13.0%) | 2.6 |
| pooled | FLAWED, unlocalised | 30 | 216 | 12/30 (40.0%) | 24/216 (11.1%) | 3.6 |
| pooled | SOUND, 0 flags | 717 | 2257 | 337/717 (47.0%) | 546/2257 (24.2%) | 1.9 |
| pooled | SOUND, flagged | 46 | 253 | 14/46 (30.4%) | 50/253 (19.8%) | 1.5 |
| pooled | unreadable | 4 | 11 | 2/4 (50.0%) | 2/11 (18.2%) | 2.8 |
