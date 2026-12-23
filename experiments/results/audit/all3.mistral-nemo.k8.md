# Eq. (2) audit (checker `mistral-nemo`, k = 8, bar conditioned on split)

Offline re-scoring of stored records; no model calls. Dev pairs are < 60, test pairs >= 60. Every fit is **per benchmark**.

## jeebench

Solvers: gemma-3-4b-it, granite-4.2-8b, phi-4. Instances: 1157.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 39 | 87 | 126 |
| 6-2 | strong vote | 14 | 44 | 58 |
| 6-1-1 | strong vote | 20 | 39 | 59 |
| 5-3 | moderate vote | 6 | 13 | 19 |
| 5-2-1 | moderate vote | 18 | 31 | 49 |
| 5-1-1-1 | moderate vote | 9 | 23 | 32 |
| 4-3-1 | moderate vote | 13 | 38 | 51 |
| 4-2-2 | moderate vote | 6 | 11 | 17 |
| 4-2-1-1 | moderate vote | 20 | 28 | 48 |
| 4-1-1-1-1 | moderate vote | 10 | 19 | 29 |
| 4-4 | weak vote | 9 | 12 | 21 |
| 3-3-2 | weak vote | 2 | 12 | 14 |
| 3-3-1-1 | weak vote | 3 | 11 | 14 |
| 3-2-2-1 | weak vote | 10 | 21 | 31 |
| 3-2-1-1-1 | weak vote | 14 | 31 | 45 |
| 3-1-1-1-1-1 | weak vote | 7 | 8 | 15 |
| 2-2-2-2 | weak vote | 1 | 2 | 3 |
| 2-2-2-1-1 | weak vote | 4 | 8 | 12 |
| 2-2-1-1-1-1 | weak vote | 11 | 22 | 33 |
| 2-1-1-1-1-1-1 | weak vote | 9 | 24 | 33 |
| 1-1-1-1-1-1-1-1 | weak vote | 4 | 9 | 13 |
| ragged | ragged | 30 | 63 | 93 |

Gate closed (unanimous, no call): 342. Gate open: 815.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 173.7 | 74.3 | 93.1 | 100/126 | 5/126 |
| 6-2 | strong vote | 0.7 | 2.7 | 2.0 | 26/58 | 17/58 |
| 6-1-1 | strong vote | 9.0 | 10.2 | 9.8 | 31/59 | 12/118 |
| 5-3 | moderate vote | 10.0 | 5.3 | 6.4 | 12/19 | 4/19 |
| 5-2-1 | moderate vote | 22.0 | 7.2 | 10.4 | 29/49 | 12/98 |
| 5-1-1-1 | moderate vote | 6.4 | 25.3 | 16.3 | 18/32 | 7/96 |
| 4-3-1 | moderate vote | 1.5 | 1.8 | 1.7 | 17/51 | 23/102 |
| 4-2-2 | moderate vote | 10.0 | 5.3 | 6.5 | 9/17 | 5/34 |
| 4-2-1-1 | moderate vote | 2.1 | 8.3 | 4.7 | 20/48 | 19/144 |
| 4-1-1-1-1 | moderate vote | 5.3 | 33.5 | 17.1 | 14/29 | 6/116 |
| 4-4 | weak vote | 0.1 | 2.8 | 0.7 | 8/21 | 10/21 |
| 3-3-2 | weak vote | 0.0 | 1.0 | 0.8 | 3/14 | 7/28 |
| 3-3-1-1 | weak vote | 16.0 | 12.7 | 13.3 | 9/14 | 5/42 |
| 3-2-2-1 | weak vote | 6.0 | 3.4 | 4.1 | 11/31 | 11/93 |
| 3-2-1-1-1 | weak vote | 0.6 | 4.7 | 2.9 | 10/45 | 16/180 |
| 3-1-1-1-1-1 | weak vote | inf | 4.1 | 12.0 | 5/15 | 3/75 |
| 2-2-2-2 | weak vote | 0.0 | 0.0 | 0.0 | 0/3 | 3/9 |
| 2-2-2-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/12 | 6/48 |
| 2-2-1-1-1-1 | weak vote | 1.3 | 2.9 | 2.4 | 6/33 | 14/165 |
| 2-1-1-1-1-1-1 | weak vote | 2.1 | 3.9 | 3.4 | 5/33 | 10/198 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | 1.2 | 0.9 | 1/13 | 8/91 |
| ragged | ragged | 3.4 | 6.4 | 5.3 | 43/93 | 28/200 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 53.6 | 46.3 | 48.1 |
| 2-vote over a 7-vote majority | 22.9 | 13.7 | 15.9 |
| 3-vote over a 7-vote majority | 11.0 | 8.2 | 9.0 |
| 4-vote over a 7-vote majority | 9.1 | 4.3 | 5.5 |
| 5-vote over a 7-vote majority | 2.9 | 2.6 | 2.7 |
| 6-vote over a 7-vote majority | 5.9 | 2.9 | 3.6 |
| 1-vote over a 6-vote majority | 9.1 | 16.1 | 13.5 |
| 2-vote over a 6-vote majority | 3.9 | 4.8 | 4.5 |
| 3-vote over a 6-vote majority | 1.9 | 2.9 | 2.5 |
| 4-vote over a 6-vote majority | 1.5 | 1.5 | 1.5 |
| 5-vote over a 6-vote majority | 0.5 | 0.9 | 0.8 |
| 1-vote over a 5-vote majority | 18.8 | 17.7 | 18.0 |
| 2-vote over a 5-vote majority | 8.0 | 5.2 | 6.0 |
| 3-vote over a 5-vote majority | 3.8 | 3.1 | 3.3 |
| 4-vote over a 5-vote majority | 3.2 | 1.6 | 2.1 |
| 1-vote over a 4-vote majority | 5.9 | 10.8 | 8.8 |
| 2-vote over a 4-vote majority | 2.5 | 3.2 | 2.9 |
| 3-vote over a 4-vote majority | 1.2 | 1.9 | 1.6 |
| 1-vote over a 3-vote majority | 4.9 | 5.6 | 5.4 |
| 2-vote over a 3-vote majority | 2.1 | 1.7 | 1.8 |
| 1-vote over a 2-vote majority | 2.3 | 3.4 | 3.0 |

## math500

Solvers: gemma-3-4b-it, granite-4.2-8b, phi-4. Instances: 1464.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 28 | 89 | 117 |
| 6-2 | strong vote | 5 | 32 | 37 |
| 6-1-1 | strong vote | 8 | 29 | 37 |
| 5-3 | moderate vote | 5 | 15 | 20 |
| 5-2-1 | moderate vote | 4 | 18 | 22 |
| 5-1-1-1 | moderate vote | 5 | 13 | 18 |
| 4-3-1 | moderate vote | 5 | 15 | 20 |
| 4-2-2 | moderate vote | 1 | 3 | 4 |
| 4-2-1-1 | moderate vote | 2 | 19 | 21 |
| 4-1-1-1-1 | moderate vote | 3 | 14 | 17 |
| 4-4 | weak vote | 2 | 3 | 5 |
| 3-3-2 | weak vote | 1 | 4 | 5 |
| 3-3-1-1 | weak vote | 0 | 3 | 3 |
| 3-2-2-1 | weak vote | 1 | 9 | 10 |
| 3-2-1-1-1 | weak vote | 2 | 18 | 20 |
| 3-1-1-1-1-1 | weak vote | 1 | 16 | 17 |
| 2-2-2-2 | weak vote | 0 | 2 | 2 |
| 2-2-2-1-1 | weak vote | 3 | 7 | 10 |
| 2-2-1-1-1-1 | weak vote | 5 | 15 | 20 |
| 2-1-1-1-1-1-1 | weak vote | 5 | 16 | 21 |
| 1-1-1-1-1-1-1-1 | weak vote | 5 | 9 | 14 |
| ragged | ragged | 6 | 20 | 26 |

Gate closed (unanimous, no call): 998. Gate open: 466.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | inf | 514.5 | 682.4 | 100/117 | 1/117 |
| 6-2 | strong vote | n/a | 29.0 | 41.1 | 29/37 | 3/37 |
| 6-1-1 | strong vote | 105.0 | 134.4 | 122.3 | 31/37 | 3/74 |
| 5-3 | moderate vote | 6.0 | 0.2 | 0.4 | 7/20 | 11/20 |
| 5-2-1 | moderate vote | inf | 12.6 | 12.0 | 12/22 | 4/44 |
| 5-1-1-1 | moderate vote | 4.3 | 41.6 | 19.6 | 11/18 | 4/54 |
| 4-3-1 | moderate vote | 2.7 | 2.5 | 2.5 | 7/20 | 7/40 |
| 4-2-2 | moderate vote | 0.0 | 10.0 | 3.0 | 2/4 | 2/8 |
| 4-2-1-1 | moderate vote | inf | 1.6 | 1.6 | 4/21 | 8/63 |
| 4-1-1-1-1 | moderate vote | inf | 4.1 | 6.9 | 6/17 | 5/68 |
| 4-4 | weak vote | 1.0 | inf | 6.0 | 3/5 | 1/5 |
| 3-3-2 | weak vote | 0.0 | 2.3 | 1.0 | 1/5 | 2/10 |
| 3-3-1-1 | weak vote | n/a | 4.0 | 4.0 | 1/3 | 1/9 |
| 3-2-2-1 | weak vote | n/a | 4.6 | 6.5 | 5/10 | 4/30 |
| 3-2-1-1-1 | weak vote | 0.0 | 8.5 | 5.6 | 7/20 | 7/80 |
| 3-1-1-1-1-1 | weak vote | n/a | 8.6 | 11.4 | 5/17 | 3/85 |
| 2-2-2-2 | weak vote | n/a | 0.0 | 0.0 | 0/2 | 1/6 |
| 2-2-2-1-1 | weak vote | 0.0 | 0.8 | 0.5 | 1/10 | 7/40 |
| 2-2-1-1-1-1 | weak vote | 2.9 | 3.5 | 3.3 | 4/20 | 7/100 |
| 2-1-1-1-1-1-1 | weak vote | 19.3 | 28.2 | 25.2 | 8/21 | 3/126 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/14 | 5/98 |
| ragged | ragged | inf | 9.0 | 15.2 | 13/26 | 4/65 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 133.3 | 112.0 | 116.2 |
| 2-vote over a 7-vote majority | 27.0 | 29.6 | 29.1 |
| 3-vote over a 7-vote majority | 13.2 | 10.1 | 10.6 |
| 4-vote over a 7-vote majority | 7.7 | 12.0 | 10.9 |
| 5-vote over a 7-vote majority | 6.0 | 5.6 | 5.7 |
| 6-vote over a 7-vote majority | 0.5 | 1.5 | 1.3 |
| 1-vote over a 6-vote majority | 288.9 | 75.2 | 90.3 |
| 2-vote over a 6-vote majority | 58.5 | 19.9 | 22.6 |
| 3-vote over a 6-vote majority | 28.6 | 6.8 | 8.2 |
| 4-vote over a 6-vote majority | 16.7 | 8.0 | 8.5 |
| 5-vote over a 6-vote majority | 13.0 | 3.8 | 4.4 |
| 1-vote over a 5-vote majority | 22.2 | 20.0 | 20.4 |
| 2-vote over a 5-vote majority | 4.5 | 5.3 | 5.1 |
| 3-vote over a 5-vote majority | 2.2 | 1.8 | 1.9 |
| 4-vote over a 5-vote majority | 1.3 | 2.1 | 1.9 |
| 1-vote over a 4-vote majority | 17.3 | 9.3 | 10.7 |
| 2-vote over a 4-vote majority | 3.5 | 2.5 | 2.7 |
| 3-vote over a 4-vote majority | 1.7 | 0.8 | 1.0 |
| 1-vote over a 3-vote majority | 10.1 | 11.0 | 11.0 |
| 2-vote over a 3-vote majority | 2.0 | 2.9 | 2.8 |
| 1-vote over a 2-vote majority | 4.9 | 3.8 | 4.0 |

## gsm8k

Solvers: gemma-3-4b-it, granite-4.2-8b, phi-4. Instances: 1188.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 11 | 48 | 59 |
| 6-2 | strong vote | 7 | 27 | 34 |
| 6-1-1 | strong vote | 5 | 6 | 11 |
| 5-3 | moderate vote | 7 | 14 | 21 |
| 5-2-1 | moderate vote | 1 | 9 | 10 |
| 5-1-1-1 | moderate vote | 2 | 0 | 2 |
| 4-3-1 | moderate vote | 4 | 4 | 8 |
| 4-2-2 | moderate vote | 0 | 2 | 2 |
| 4-2-1-1 | moderate vote | 2 | 1 | 3 |
| 4-1-1-1-1 | moderate vote | 1 | 1 | 2 |
| 4-4 | weak vote | 5 | 5 | 10 |
| 3-2-2-1 | weak vote | 0 | 2 | 2 |
| 3-2-1-1-1 | weak vote | 2 | 3 | 5 |
| 3-1-1-1-1-1 | weak vote | 2 | 0 | 2 |
| 2-2-2-1-1 | weak vote | 1 | 0 | 1 |
| 2-2-1-1-1-1 | weak vote | 1 | 0 | 1 |
| 2-1-1-1-1-1-1 | weak vote | 3 | 1 | 4 |
| 1-1-1-1-1-1-1-1 | weak vote | 1 | 0 | 1 |
| ragged | ragged | 0 | 4 | 4 |

Gate closed (unanimous, no call): 1006. Gate open: 182.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 20.3 | 21.7 | 21.4 | 48/59 | 10/59 |
| 6-2 | strong vote | 36.0 | 25.3 | 27.1 | 28/34 | 5/34 |
| 6-1-1 | strong vote | 13.5 | inf | 56.0 | 8/11 | 1/22 |
| 5-3 | moderate vote | 1.9 | 36.0 | 10.6 | 15/21 | 4/21 |
| 5-2-1 | moderate vote | n/a | 28.0 | 36.0 | 8/10 | 2/20 |
| 5-1-1-1 | moderate vote | n/a | n/a | n/a | 2/2 | 0/6 |
| 4-3-1 | moderate vote | 3.0 | 21.0 | 7.2 | 5/8 | 3/16 |
| 4-2-2 | moderate vote | n/a | 3.0 | 3.0 | 1/2 | 1/4 |
| 4-2-1-1 | moderate vote | n/a | 0.0 | 16.0 | 2/3 | 1/9 |
| 4-1-1-1-1 | moderate vote | 0.0 | 0.0 | 0.0 | 0/2 | 2/8 |
| 4-4 | weak vote | 0.2 | 6.0 | 1.0 | 4/10 | 4/10 |
| 3-2-2-1 | weak vote | n/a | 5.0 | 5.0 | 1/2 | 1/6 |
| 3-2-1-1-1 | weak vote | inf | 22.0 | 28.5 | 3/5 | 1/20 |
| 3-1-1-1-1-1 | weak vote | 9.0 | n/a | 9.0 | 1/2 | 1/10 |
| 2-2-2-1-1 | weak vote | 0.0 | n/a | 0.0 | 0/1 | 1/4 |
| 2-2-1-1-1-1 | weak vote | 0.0 | n/a | 0.0 | 0/1 | 1/5 |
| 2-1-1-1-1-1-1 | weak vote | 0.0 | inf | 0.0 | 0/4 | 2/24 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | n/a | 0.0 | 0/1 | 1/7 |
| ragged | ragged | n/a | inf | inf | 1/4 | 0/6 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 45.0 | 29.0 | 34.7 |
| 2-vote over a 7-vote majority | 25.5 | 31.8 | 29.6 |
| 3-vote over a 7-vote majority | 6.8 | 13.7 | 10.2 |
| 4-vote over a 7-vote majority | 5.1 | 6.0 | 5.5 |
| 5-vote over a 7-vote majority | 3.0 | 0.9 | 1.4 |
| 6-vote over a 7-vote majority | 1.5 | 1.1 | 1.2 |
| 1-vote over a 6-vote majority | 30.0 | 26.8 | 29.4 |
| 2-vote over a 6-vote majority | 17.0 | 29.3 | 25.1 |
| 3-vote over a 6-vote majority | 4.5 | 12.7 | 8.6 |
| 4-vote over a 6-vote majority | 3.4 | 5.5 | 4.6 |
| 5-vote over a 6-vote majority | 2.0 | 0.8 | 1.2 |
| 1-vote over a 5-vote majority | 15.0 | 31.8 | 24.9 |
| 2-vote over a 5-vote majority | 8.5 | 34.8 | 21.2 |
| 3-vote over a 5-vote majority | 2.2 | 15.0 | 7.3 |
| 4-vote over a 5-vote majority | 1.7 | 6.5 | 3.9 |
| 1-vote over a 4-vote majority | 8.9 | 4.9 | 6.4 |
| 2-vote over a 4-vote majority | 5.0 | 5.3 | 5.4 |
| 3-vote over a 4-vote majority | 1.3 | 2.3 | 1.9 |
| 1-vote over a 3-vote majority | 6.7 | 2.1 | 3.4 |
| 2-vote over a 3-vote majority | 3.8 | 2.3 | 2.9 |
| 1-vote over a 2-vote majority | 1.8 | 0.9 | 1.2 |

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| gsm8k | dev | 49 | 124 | 1.4 | 2.1 | 2.3 |  | 28 |
| gsm8k | test | 119 | 181 | 1.2 | 1.6 | 2.1 |  | 49 |
| gsm8k | all | 168 | 305 | 1.3 | 1.8 | 2.2 | [1.6, 3.2] | 77 |
| jeebench | dev | 184 | 744 | 1.3 | 1.8 | 1.7 |  | 159 |
| jeebench | test | 424 | 1524 | 1.2 | 1.8 | 2.1 |  | 309 |
| jeebench | all | 608 | 2268 | 1.2 | 1.8 | 2.0 | [1.7, 2.3] | 468 |
| math500 | dev | 74 | 269 | 1.2 | 1.6 | 3.7 |  | 40 |
| math500 | test | 276 | 1026 | 1.4 | 2.3 | 2.4 |  | 206 |
| math500 | all | 350 | 1295 | 1.4 | 2.1 | 2.6 | [2.1, 3.2] | 246 |
| pooled (diagnostic only) | dev | 307 | 1137 | 1.3 | 1.8 | 2.2 |  | 227 |
| pooled (diagnostic only) | test | 819 | 2731 | 1.3 | 2.0 | 2.3 |  | 564 |
| pooled (diagnostic only) | all | 1126 | 3868 | 1.3 | 1.9 | 2.3 | [2.0, 2.5] | 791 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 21 | 2 | 11 | -9 | 0.022 |
| strong vote | NOT licensed | 169 | 15 | 120 | -105 | 0.000 |
| moderate vote | licensed | 65 | 22 | 16 | +6 | 0.418 |
| moderate vote | NOT licensed | 143 | 25 | 71 | -46 | 0.000 |
| weak vote | licensed | 46 | 14 | 1 | +13 | 0.001 |
| weak vote | NOT licensed | 157 | 15 | 43 | -28 | 0.000 |
| ragged | NOT licensed | 72 | 13 | 30 | -17 | 0.014 |
| **all buckets** | **licensed** | 132 | 38 | 28 | **+10** | 0.268 |
| **all buckets** | **NOT licensed** | 541 | 68 | 264 | **-196** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 194 | 17 | 146 | -129 | 0.000 |
| moderate vote | licensed | 31 | 8 | 9 | -1 | 1.000 |
| moderate vote | NOT licensed | 126 | 18 | 76 | -58 | 0.000 |
| weak vote | licensed | 30 | 11 | 3 | +8 | 0.057 |
| weak vote | NOT licensed | 114 | 10 | 37 | -27 | 0.000 |
| ragged | NOT licensed | 48 | 7 | 22 | -15 | 0.008 |
| **all buckets** | **licensed** | 61 | 19 | 12 | **+7** | 0.281 |
| **all buckets** | **NOT licensed** | 482 | 52 | 281 | **-229** | 0.000 |

### A4: CVS accuracy (3809 scored; 132/673 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3059/3809 (80.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2837/3809 (74.5%) | 71 | 293 | -222 | 0.000 |
| Judge-select | 2873/3809 (75.4%) | 106 | 292 | -186 | 0.000 |
| CVS (licensed selection) | 3069/3809 (80.6%) | 38 | 28 | +10 | 0.268 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 304 | 72 | 0.000 |
| CVS vs Judge-select | 264 | 68 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1112/1188 (93.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1110/1188 (93.4%) | 6 | 8 | -2 | 0.791 |
| ESV v3 (strict SOUND) | 1077/1188 (90.7%) | 7 | 42 | -35 | 0.000 |
| Judge-select | 1085/1188 (91.3%) | 11 | 38 | -27 | 0.000 |
| CVS (licensed selection) | 1115/1188 (93.9%) | 3 | 0 | +3 | 0.250 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 11 | 6 | 0.332 |
| CVS vs ESV v3 (strict SOUND) | 45 | 7 | 0.000 |
| CVS vs Judge-select | 38 | 8 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 704/1157 (60.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 599/1157 (51.8%) | 48 | 153 | -105 | 0.000 |
| Judge-select | 607/1157 (52.5%) | 66 | 163 | -97 | 0.000 |
| CVS (licensed selection) | 703/1157 (60.8%) | 21 | 22 | -1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 158 | 54 | 0.000 |
| CVS vs Judge-select | 141 | 45 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1243/1464 (84.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1234/1464 (84.3%) | 21 | 30 | -9 | 0.262 |
| ESV v3 (strict SOUND) | 1161/1464 (79.3%) | 16 | 98 | -82 | 0.000 |
| Judge-select | 1181/1464 (80.7%) | 29 | 91 | -62 | 0.000 |
| CVS (licensed selection) | 1251/1464 (85.5%) | 14 | 6 | +8 | 0.115 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 36 | 19 | 0.030 |
| CVS vs ESV v3 (strict SOUND) | 101 | 11 | 0.000 |
| CVS vs Judge-select | 85 | 15 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 19 | 0 | 11 | -11 | 0.001 |
| strong vote | NOT licensed | 171 | 17 | 120 | -103 | 0.000 |
| moderate vote | licensed | 60 | 19 | 17 | +2 | 0.868 |
| moderate vote | NOT licensed | 148 | 28 | 70 | -42 | 0.000 |
| weak vote | licensed | 50 | 14 | 7 | +7 | 0.189 |
| weak vote | NOT licensed | 153 | 15 | 37 | -22 | 0.003 |
| ragged | NOT licensed | 72 | 13 | 30 | -17 | 0.014 |
| **all buckets** | **licensed** | 129 | 33 | 35 | **-2** | 0.904 |
| **all buckets** | **NOT licensed** | 544 | 73 | 257 | **-184** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 194 | 17 | 146 | -129 | 0.000 |
| moderate vote | licensed | 33 | 7 | 14 | -7 | 0.189 |
| moderate vote | NOT licensed | 124 | 19 | 71 | -52 | 0.000 |
| weak vote | licensed | 31 | 11 | 5 | +6 | 0.210 |
| weak vote | NOT licensed | 113 | 10 | 35 | -25 | 0.000 |
| ragged | NOT licensed | 48 | 7 | 22 | -15 | 0.008 |
| **all buckets** | **licensed** | 64 | 18 | 19 | **-1** | 1.000 |
| **all buckets** | **NOT licensed** | 479 | 53 | 274 | **-221** | 0.000 |

### A4: CVS accuracy (3809 scored; 129/673 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 3059/3809 (80.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2837/3809 (74.5%) | 71 | 293 | -222 | 0.000 |
| Judge-select | 2873/3809 (75.4%) | 106 | 292 | -186 | 0.000 |
| CVS (licensed selection) | 3057/3809 (80.3%) | 33 | 35 | -2 | 0.904 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 298 | 78 | 0.000 |
| CVS vs Judge-select | 257 | 73 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1112/1188 (93.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1110/1188 (93.4%) | 6 | 8 | -2 | 0.791 |
| ESV v3 (strict SOUND) | 1077/1188 (90.7%) | 7 | 42 | -35 | 0.000 |
| Judge-select | 1085/1188 (91.3%) | 11 | 38 | -27 | 0.000 |
| CVS (licensed selection) | 1113/1188 (93.7%) | 3 | 2 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 10 | 7 | 0.629 |
| CVS vs ESV v3 (strict SOUND) | 43 | 7 | 0.000 |
| CVS vs Judge-select | 36 | 8 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 704/1157 (60.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (8 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 599/1157 (51.8%) | 48 | 153 | -105 | 0.000 |
| Judge-select | 607/1157 (52.5%) | 66 | 163 | -97 | 0.000 |
| CVS (licensed selection) | 697/1157 (60.2%) | 19 | 26 | -7 | 0.371 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 156 | 58 | 0.000 |
| CVS vs Judge-select | 137 | 47 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1243/1464 (84.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1234/1464 (84.3%) | 21 | 30 | -9 | 0.262 |
| ESV v3 (strict SOUND) | 1161/1464 (79.3%) | 16 | 98 | -82 | 0.000 |
| Judge-select | 1181/1464 (80.7%) | 29 | 91 | -62 | 0.000 |
| CVS (licensed selection) | 1247/1464 (85.2%) | 11 | 7 | +4 | 0.481 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 35 | 22 | 0.111 |
| CVS vs ESV v3 (strict SOUND) | 99 | 13 | 0.000 |
| CVS vs Judge-select | 84 | 18 | 0.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 19 | 2 | 10 | -8 | 0.039 |
| strong vote | NOT licensed | 127 | 12 | 90 | -78 | 0.000 |
| moderate vote | licensed | 38 | 14 | 13 | +1 | 1.000 |
| moderate vote | NOT licensed | 106 | 20 | 49 | -29 | 0.001 |
| weak vote | licensed | 79 | 12 | 17 | -5 | 0.458 |
| weak vote | NOT licensed | 75 | 7 | 19 | -12 | 0.029 |
| ragged | NOT licensed | 53 | 12 | 22 | -10 | 0.121 |
| **all buckets** | **licensed** | 136 | 28 | 40 | **-12** | 0.182 |
| **all buckets** | **NOT licensed** | 361 | 51 | 180 | **-129** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 22 | 5 | 8 | -3 | 0.581 |
| strong vote | NOT licensed | 118 | 6 | 97 | -91 | 0.000 |
| moderate vote | licensed | 22 | 4 | 12 | -8 | 0.077 |
| moderate vote | NOT licensed | 84 | 13 | 47 | -34 | 0.000 |
| weak vote | licensed | 46 | 10 | 15 | -5 | 0.424 |
| weak vote | NOT licensed | 54 | 1 | 18 | -17 | 0.000 |
| ragged | NOT licensed | 36 | 6 | 16 | -10 | 0.052 |
| **all buckets** | **licensed** | 90 | 19 | 35 | **-16** | 0.040 |
| **all buckets** | **NOT licensed** | 292 | 26 | 178 | **-152** | 0.000 |

### A4: CVS accuracy (2730 scored; 136/497 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2207/2730 (80.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 2039/2730 (74.7%) | 45 | 213 | -168 | 0.000 |
| Judge-select | 2066/2730 (75.7%) | 79 | 220 | -141 | 0.000 |
| CVS (licensed selection) | 2195/2730 (80.4%) | 28 | 40 | -12 | 0.182 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 211 | 55 | 0.000 |
| CVS vs Judge-select | 180 | 51 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 778/828 (94.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 777/828 (93.8%) | 5 | 6 | -1 | 1.000 |
| ESV v3 (strict SOUND) | 751/828 (90.7%) | 5 | 32 | -27 | 0.000 |
| Judge-select | 755/828 (91.2%) | 6 | 29 | -23 | 0.000 |
| CVS (licensed selection) | 777/828 (93.8%) | 2 | 3 | -1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 6 | 6 | 1.000 |
| CVS vs ESV v3 (strict SOUND) | 32 | 6 | 0.000 |
| CVS vs Judge-select | 26 | 4 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 504/798 (63.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | n/a (3 not run) | - | - | - | - |
| ESV v3 (strict SOUND) | 422/798 (52.9%) | 30 | 112 | -82 | 0.000 |
| Judge-select | 440/798 (55.1%) | 51 | 115 | -64 | 0.000 |
| CVS (licensed selection) | 495/798 (62.0%) | 20 | 29 | -9 | 0.253 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs ESV v3 (strict SOUND) | 109 | 36 | 0.000 |
| CVS vs Judge-select | 86 | 31 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 925/1104 (83.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 922/1104 (83.5%) | 18 | 21 | -3 | 0.749 |
| ESV v3 (strict SOUND) | 866/1104 (78.4%) | 10 | 69 | -59 | 0.000 |
| Judge-select | 871/1104 (78.9%) | 22 | 76 | -54 | 0.000 |
| CVS (licensed selection) | 923/1104 (83.6%) | 6 | 8 | -2 | 0.791 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 22 | 21 | 1.000 |
| CVS vs ESV v3 (strict SOUND) | 70 | 13 | 0.000 |
| CVS vs Judge-select | 68 | 16 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 81 | 182 | 0/81 (0.0%) | 0/182 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 84 | 116 | 81/84 (96.4%) | 82/116 (70.7%) | 1.4 |
| gsm8k | SOUND, flagged | 3 | 7 | 0/3 (0.0%) | 0/7 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 317 | 1350 | 0/317 (0.0%) | 0/1350 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 4 | - | 0/4 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 287 | 895 | 232/287 (80.8%) | 477/895 (53.3%) | 1.5 |
| jeebench | SOUND, flagged | 4 | 19 | 0/4 (0.0%) | 0/19 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 171 | 794 | 0/171 (0.0%) | 0/794 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 1 | 11 | 0/1 (0.0%) | 0/11 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 1 | 7 | 0/1 (0.0%) | 0/7 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 176 | 478 | 147/176 (83.5%) | 253/478 (52.9%) | 1.6 |
| math500 | SOUND, flagged | 1 | 5 | 0/1 (0.0%) | 0/5 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 569 | 2326 | 0/569 (0.0%) | 0/2326 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 1 | 15 | 0/1 (0.0%) | 0/15 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 7 | 0/1 (0.0%) | 0/7 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 547 | 1489 | 460/547 (84.1%) | 812/1489 (54.5%) | 1.5 |
| pooled | SOUND, flagged | 8 | 31 | 0/8 (0.0%) | 0/31 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 81 | 182 | 29/81 (35.8%) | 38/182 (20.9%) | 1.7 |
| gsm8k | SOUND, 0 flags | 84 | 116 | 62/84 (73.8%) | 36/116 (31.0%) | 2.4 |
| gsm8k | SOUND, flagged | 3 | 7 | 3/3 (100.0%) | 3/7 (42.9%) | 2.3 |
| jeebench | FLAWED, step + fact | 317 | 1350 | 108/317 (34.1%) | 212/1350 (15.7%) | 2.2 |
| jeebench | FLAWED, step or fact | 0 | 4 | - | 0/4 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 287 | 895 | 142/287 (49.5%) | 251/895 (28.0%) | 1.8 |
| jeebench | SOUND, flagged | 4 | 19 | 2/4 (50.0%) | 5/19 (26.3%) | 1.9 |
| math500 | FLAWED, step + fact | 171 | 794 | 63/171 (36.8%) | 105/794 (13.2%) | 2.8 |
| math500 | FLAWED, step or fact | 1 | 11 | 0/1 (0.0%) | 1/11 (9.1%) | 0.0 |
| math500 | FLAWED, unlocalised | 1 | 7 | 0/1 (0.0%) | 0/7 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 176 | 478 | 111/176 (63.1%) | 139/478 (29.1%) | 2.2 |
| math500 | SOUND, flagged | 1 | 5 | 1/1 (100.0%) | 1/5 (20.0%) | 5.0 |
| pooled | FLAWED, step + fact | 569 | 2326 | 200/569 (35.1%) | 355/2326 (15.3%) | 2.3 |
| pooled | FLAWED, step or fact | 1 | 15 | 0/1 (0.0%) | 1/15 (6.7%) | 0.0 |
| pooled | FLAWED, unlocalised | 1 | 7 | 0/1 (0.0%) | 0/7 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 547 | 1489 | 315/547 (57.6%) | 426/1489 (28.6%) | 2.0 |
| pooled | SOUND, flagged | 8 | 31 | 6/8 (75.0%) | 9/31 (29.0%) | 2.6 |
