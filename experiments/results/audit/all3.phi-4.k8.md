# Eq. (2) audit (checker `phi-4`, k = 8, bar conditioned on split)

Offline re-scoring of stored records; no model calls. Dev pairs are < 60, test pairs >= 60. Every fit is **per benchmark**.

## jeebench

Solvers: gemma-3-4b-it, granite-4.2-8b, mistral-nemo. Instances: 1154.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 27 | 52 | 79 |
| 6-2 | strong vote | 9 | 25 | 34 |
| 6-1-1 | strong vote | 17 | 23 | 40 |
| 5-3 | moderate vote | 3 | 12 | 15 |
| 5-2-1 | moderate vote | 13 | 29 | 42 |
| 5-1-1-1 | moderate vote | 7 | 17 | 24 |
| 4-3-1 | moderate vote | 11 | 30 | 41 |
| 4-2-2 | moderate vote | 8 | 13 | 21 |
| 4-2-1-1 | moderate vote | 15 | 21 | 36 |
| 4-1-1-1-1 | moderate vote | 13 | 18 | 31 |
| 4-4 | weak vote | 5 | 8 | 13 |
| 3-3-2 | weak vote | 6 | 6 | 12 |
| 3-3-1-1 | weak vote | 0 | 16 | 16 |
| 3-2-2-1 | weak vote | 6 | 28 | 34 |
| 3-2-1-1-1 | weak vote | 17 | 38 | 55 |
| 3-1-1-1-1-1 | weak vote | 10 | 25 | 35 |
| 2-2-2-2 | weak vote | 0 | 1 | 1 |
| 2-2-2-1-1 | weak vote | 6 | 9 | 15 |
| 2-2-1-1-1-1 | weak vote | 19 | 26 | 45 |
| 2-1-1-1-1-1-1 | weak vote | 20 | 45 | 65 |
| 1-1-1-1-1-1-1-1 | weak vote | 11 | 31 | 42 |
| ragged | ragged | 58 | 127 | 185 |

Gate closed (unanimous, no call): 273. Gate open: 881.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | inf | 78.0 | 117.6 | 65/79 | 3/79 |
| 6-2 | strong vote | 1.0 | 2.0 | 1.7 | 15/34 | 11/34 |
| 6-1-1 | strong vote | 11.2 | 5.3 | 7.0 | 16/40 | 7/80 |
| 5-3 | moderate vote | 1.0 | 3.6 | 2.7 | 6/15 | 3/15 |
| 5-2-1 | moderate vote | inf | 7.7 | 15.4 | 26/42 | 8/84 |
| 5-1-1-1 | moderate vote | 15.0 | 14.2 | 14.4 | 11/24 | 4/72 |
| 4-3-1 | moderate vote | 0.8 | 4.3 | 2.8 | 15/41 | 14/82 |
| 4-2-2 | moderate vote | 7.2 | 10.3 | 8.1 | 11/21 | 5/42 |
| 4-2-1-1 | moderate vote | 2.4 | 4.0 | 3.2 | 11/36 | 13/108 |
| 4-1-1-1-1 | moderate vote | 3.6 | 18.4 | 9.2 | 11/31 | 7/124 |
| 4-4 | weak vote | 0.0 | 0.6 | 0.3 | 3/13 | 7/13 |
| 3-3-2 | weak vote | 0.6 | 0.0 | 0.2 | 1/12 | 7/24 |
| 3-3-1-1 | weak vote | n/a | 5.4 | 5.4 | 7/16 | 6/48 |
| 3-2-2-1 | weak vote | 8.5 | 2.7 | 3.1 | 10/34 | 12/102 |
| 3-2-1-1-1 | weak vote | 2.1 | 2.4 | 2.3 | 8/55 | 15/220 |
| 3-1-1-1-1-1 | weak vote | 2.7 | 4.2 | 3.8 | 6/35 | 9/175 |
| 2-2-2-2 | weak vote | n/a | 0.0 | 0.0 | 0/1 | 1/3 |
| 2-2-2-1-1 | weak vote | 4.6 | 1.4 | 2.2 | 2/15 | 4/60 |
| 2-2-1-1-1-1 | weak vote | 1.5 | 0.9 | 1.1 | 4/45 | 18/225 |
| 2-1-1-1-1-1-1 | weak vote | 4.3 | 2.7 | 3.0 | 7/65 | 15/390 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | 2.4 | 2.0 | 2/42 | 7/294 |
| ragged | ragged | 2.0 | 4.0 | 3.2 | 59/185 | 61/480 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 62.1 | 68.1 | 66.0 |
| 2-vote over a 7-vote majority | 35.0 | 26.2 | 28.4 |
| 3-vote over a 7-vote majority | 14.6 | 16.7 | 16.0 |
| 4-vote over a 7-vote majority | 11.9 | 6.6 | 8.0 |
| 5-vote over a 7-vote majority | 2.8 | 5.1 | 4.3 |
| 6-vote over a 7-vote majority | 6.1 | 4.5 | 5.0 |
| 1-vote over a 6-vote majority | 10.2 | 15.3 | 13.3 |
| 2-vote over a 6-vote majority | 5.7 | 5.9 | 5.7 |
| 3-vote over a 6-vote majority | 2.4 | 3.8 | 3.2 |
| 4-vote over a 6-vote majority | 2.0 | 1.5 | 1.6 |
| 5-vote over a 6-vote majority | 0.5 | 1.1 | 0.9 |
| 1-vote over a 5-vote majority | 21.8 | 13.5 | 15.4 |
| 2-vote over a 5-vote majority | 12.3 | 5.2 | 6.6 |
| 3-vote over a 5-vote majority | 5.1 | 3.3 | 3.7 |
| 4-vote over a 5-vote majority | 4.2 | 1.3 | 1.9 |
| 1-vote over a 4-vote majority | 5.2 | 10.3 | 8.3 |
| 2-vote over a 4-vote majority | 2.9 | 4.0 | 3.6 |
| 3-vote over a 4-vote majority | 1.2 | 2.5 | 2.0 |
| 1-vote over a 3-vote majority | 4.3 | 4.1 | 4.1 |
| 2-vote over a 3-vote majority | 2.4 | 1.6 | 1.8 |
| 1-vote over a 2-vote majority | 1.8 | 2.6 | 2.3 |

## math500

Solvers: gemma-3-4b-it, granite-4.2-8b, mistral-nemo. Instances: 1462.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 29 | 88 | 117 |
| 6-2 | strong vote | 6 | 30 | 36 |
| 6-1-1 | strong vote | 14 | 42 | 56 |
| 5-3 | moderate vote | 4 | 11 | 15 |
| 5-2-1 | moderate vote | 4 | 16 | 20 |
| 5-1-1-1 | moderate vote | 4 | 18 | 22 |
| 4-3-1 | moderate vote | 6 | 21 | 27 |
| 4-2-2 | moderate vote | 1 | 4 | 5 |
| 4-2-1-1 | moderate vote | 4 | 26 | 30 |
| 4-1-1-1-1 | moderate vote | 4 | 36 | 40 |
| 4-4 | weak vote | 2 | 4 | 6 |
| 3-3-2 | weak vote | 1 | 4 | 5 |
| 3-3-1-1 | weak vote | 5 | 8 | 13 |
| 3-2-2-1 | weak vote | 1 | 12 | 13 |
| 3-2-1-1-1 | weak vote | 11 | 35 | 46 |
| 3-1-1-1-1-1 | weak vote | 10 | 25 | 35 |
| 2-2-2-2 | weak vote | 1 | 2 | 3 |
| 2-2-2-1-1 | weak vote | 3 | 6 | 9 |
| 2-2-1-1-1-1 | weak vote | 9 | 36 | 45 |
| 2-1-1-1-1-1-1 | weak vote | 17 | 48 | 65 |
| 1-1-1-1-1-1-1-1 | weak vote | 23 | 65 | 88 |
| ragged | ragged | 7 | 32 | 39 |

Gate closed (unanimous, no call): 727. Gate open: 735.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | inf | inf | inf | 105/117 | 0/117 |
| 6-2 | strong vote | 25.0 | 38.5 | 33.0 | 27/36 | 3/36 |
| 6-1-1 | strong vote | 351.0 | 303.4 | 302.8 | 50/56 | 3/112 |
| 5-3 | moderate vote | inf | 0.1 | 0.6 | 5/15 | 7/15 |
| 5-2-1 | moderate vote | 7.0 | 29.0 | 21.0 | 14/20 | 4/40 |
| 5-1-1-1 | moderate vote | inf | 40.9 | 56.0 | 14/22 | 2/66 |
| 4-3-1 | moderate vote | 5.0 | 1.5 | 2.0 | 9/27 | 11/54 |
| 4-2-2 | moderate vote | 0.0 | 21.0 | 6.0 | 3/5 | 2/10 |
| 4-2-1-1 | moderate vote | inf | 4.3 | 6.1 | 13/30 | 10/90 |
| 4-1-1-1-1 | moderate vote | 45.0 | 34.8 | 34.7 | 23/40 | 6/160 |
| 4-4 | weak vote | 1.0 | 9.0 | 4.0 | 4/6 | 2/6 |
| 3-3-2 | weak vote | 0.0 | 7.0 | 2.7 | 2/5 | 2/10 |
| 3-3-1-1 | weak vote | 56.0 | 1.3 | 4.7 | 6/13 | 6/39 |
| 3-2-2-1 | weak vote | n/a | 3.6 | 4.7 | 6/13 | 6/39 |
| 3-2-1-1-1 | weak vote | 4.5 | 2.9 | 3.2 | 13/46 | 20/184 |
| 3-1-1-1-1-1 | weak vote | inf | 14.2 | 22.3 | 12/35 | 4/175 |
| 2-2-2-2 | weak vote | 0.0 | 0.0 | 0.0 | 0/3 | 2/9 |
| 2-2-2-1-1 | weak vote | 0.0 | 3.5 | 1.8 | 2/9 | 5/36 |
| 2-2-1-1-1-1 | weak vote | 2.9 | 3.7 | 3.5 | 10/45 | 17/225 |
| 2-1-1-1-1-1-1 | weak vote | 4.4 | 2.3 | 2.6 | 9/65 | 23/390 |
| 1-1-1-1-1-1-1-1 | weak vote | 1.8 | 0.6 | 0.9 | 2/88 | 15/616 |
| ragged | ragged | inf | 7.0 | 10.0 | 17/39 | 8/112 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 307.4 | 202.9 | 220.6 |
| 2-vote over a 7-vote majority | 38.1 | 41.5 | 40.7 |
| 3-vote over a 7-vote majority | 15.2 | 16.3 | 16.0 |
| 4-vote over a 7-vote majority | 5.8 | 9.9 | 9.0 |
| 5-vote over a 7-vote majority | 3.5 | 7.2 | 6.1 |
| 6-vote over a 7-vote majority | 0.9 | 1.8 | 1.6 |
| 1-vote over a 6-vote majority | 336.9 | 110.2 | 136.2 |
| 2-vote over a 6-vote majority | 41.8 | 22.5 | 25.1 |
| 3-vote over a 6-vote majority | 16.6 | 8.8 | 9.9 |
| 4-vote over a 6-vote majority | 6.3 | 5.4 | 5.6 |
| 5-vote over a 6-vote majority | 3.8 | 3.9 | 3.8 |
| 1-vote over a 5-vote majority | 88.7 | 28.4 | 35.9 |
| 2-vote over a 5-vote majority | 11.0 | 5.8 | 6.6 |
| 3-vote over a 5-vote majority | 4.4 | 2.3 | 2.6 |
| 4-vote over a 5-vote majority | 1.7 | 1.4 | 1.5 |
| 1-vote over a 4-vote majority | 53.2 | 20.5 | 24.4 |
| 2-vote over a 4-vote majority | 6.6 | 4.2 | 4.5 |
| 3-vote over a 4-vote majority | 2.6 | 1.6 | 1.8 |
| 1-vote over a 3-vote majority | 20.3 | 12.5 | 13.8 |
| 2-vote over a 3-vote majority | 2.5 | 2.5 | 2.5 |
| 1-vote over a 2-vote majority | 8.1 | 4.9 | 5.4 |

## gsm8k

Solvers: gemma-3-4b-it, granite-4.2-8b, mistral-nemo. Instances: 1188.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 7-1 | strong vote | 22 | 82 | 104 |
| 6-2 | strong vote | 6 | 30 | 36 |
| 6-1-1 | strong vote | 11 | 27 | 38 |
| 5-3 | moderate vote | 3 | 15 | 18 |
| 5-2-1 | moderate vote | 6 | 20 | 26 |
| 5-1-1-1 | moderate vote | 11 | 10 | 21 |
| 4-3-1 | moderate vote | 4 | 10 | 14 |
| 4-2-2 | moderate vote | 0 | 2 | 2 |
| 4-2-1-1 | moderate vote | 5 | 6 | 11 |
| 4-1-1-1-1 | moderate vote | 2 | 11 | 13 |
| 4-4 | weak vote | 4 | 7 | 11 |
| 3-3-1-1 | weak vote | 1 | 2 | 3 |
| 3-2-2-1 | weak vote | 1 | 2 | 3 |
| 3-2-1-1-1 | weak vote | 3 | 8 | 11 |
| 3-1-1-1-1-1 | weak vote | 7 | 3 | 10 |
| 2-2-2-1-1 | weak vote | 1 | 1 | 2 |
| 2-2-1-1-1-1 | weak vote | 3 | 4 | 7 |
| 2-1-1-1-1-1-1 | weak vote | 5 | 5 | 10 |
| 1-1-1-1-1-1-1-1 | weak vote | 2 | 2 | 4 |
| ragged | ragged | 0 | 7 | 7 |

Gate closed (unanimous, no call): 837. Gate open: 351.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 7-1 | strong vote | 210.0 | 99.1 | 112.8 | 94/104 | 8/104 |
| 6-2 | strong vote | n/a | 16.4 | 25.7 | 29/36 | 5/36 |
| 6-1-1 | strong vote | 56.0 | 424.0 | 197.3 | 32/38 | 2/76 |
| 5-3 | moderate vote | inf | 16.0 | 17.5 | 14/18 | 3/18 |
| 5-2-1 | moderate vote | n/a | 171.0 | 300.0 | 24/26 | 2/52 |
| 5-1-1-1 | moderate vote | 26.7 | 116.0 | 47.2 | 16/21 | 4/63 |
| 4-3-1 | moderate vote | 3.0 | 36.0 | 15.0 | 10/14 | 4/28 |
| 4-2-2 | moderate vote | n/a | 3.0 | 3.0 | 1/2 | 1/4 |
| 4-2-1-1 | moderate vote | 9.8 | 16.0 | 12.7 | 7/11 | 4/33 |
| 4-1-1-1-1 | moderate vote | 0.0 | 36.4 | 15.0 | 8/13 | 5/52 |
| 4-4 | weak vote | 0.3 | 8.0 | 2.2 | 5/11 | 3/11 |
| 3-3-1-1 | weak vote | 0.0 | 5.0 | 1.8 | 1/3 | 2/9 |
| 3-2-2-1 | weak vote | inf | 5.0 | 4.0 | 1/3 | 1/9 |
| 3-2-1-1-1 | weak vote | 5.5 | 45.0 | 23.9 | 7/11 | 3/44 |
| 3-1-1-1-1-1 | weak vote | 45.3 | 7.0 | 24.0 | 5/10 | 2/50 |
| 2-2-2-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/2 | 2/8 |
| 2-2-1-1-1-1 | weak vote | 0.0 | 0.0 | 0.0 | 0/7 | 6/35 |
| 2-1-1-1-1-1-1 | weak vote | 7.2 | 9.3 | 8.1 | 3/10 | 3/60 |
| 1-1-1-1-1-1-1-1 | weak vote | 0.0 | inf | 0.0 | 0/4 | 1/28 |
| ragged | ragged | n/a | inf | inf | 4/7 | 0/11 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 7-vote majority | 182.7 | 122.0 | 138.2 |
| 2-vote over a 7-vote majority | 41.4 | 74.0 | 60.3 |
| 3-vote over a 7-vote majority | 15.0 | 22.1 | 19.2 |
| 4-vote over a 7-vote majority | 13.7 | 6.2 | 7.8 |
| 5-vote over a 7-vote majority | 2.5 | 1.7 | 1.9 |
| 6-vote over a 7-vote majority | 2.1 | 2.1 | 2.1 |
| 1-vote over a 6-vote majority | 85.3 | 58.8 | 66.2 |
| 2-vote over a 6-vote majority | 19.3 | 35.6 | 28.9 |
| 3-vote over a 6-vote majority | 7.0 | 10.6 | 9.2 |
| 4-vote over a 6-vote majority | 6.4 | 3.0 | 3.7 |
| 5-vote over a 6-vote majority | 1.2 | 0.8 | 0.9 |
| 1-vote over a 5-vote majority | 73.1 | 73.5 | 73.5 |
| 2-vote over a 5-vote majority | 16.6 | 44.6 | 32.1 |
| 3-vote over a 5-vote majority | 6.0 | 13.3 | 10.2 |
| 4-vote over a 5-vote majority | 5.5 | 3.7 | 4.1 |
| 1-vote over a 4-vote majority | 13.3 | 19.8 | 17.7 |
| 2-vote over a 4-vote majority | 3.0 | 12.0 | 7.7 |
| 3-vote over a 4-vote majority | 1.1 | 3.6 | 2.5 |
| 1-vote over a 3-vote majority | 12.2 | 5.5 | 7.2 |
| 2-vote over a 3-vote majority | 2.8 | 3.4 | 3.1 |
| 1-vote over a 2-vote majority | 4.4 | 1.6 | 2.3 |

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| gsm8k | dev | 84 | 262 | 2.7 | 5.4 | 7.0 |  | 29 |
| gsm8k | test | 238 | 498 | 2.8 | 4.9 | 6.5 |  | 61 |
| gsm8k | all | 322 | 760 | 2.8 | 5.1 | 6.7 | [5.3, 8.7] | 90 |
| jeebench | dev | 159 | 1004 | 1.2 | 1.4 | 2.0 |  | 207 |
| jeebench | test | 374 | 2098 | 1.5 | 2.2 | 2.5 |  | 405 |
| jeebench | all | 533 | 3102 | 1.4 | 2.0 | 2.3 | [2.0, 2.7] | 612 |
| math500 | dev | 113 | 643 | 2.1 | 4.0 | 5.1 |  | 81 |
| math500 | test | 391 | 2129 | 2.2 | 3.9 | 5.1 |  | 269 |
| math500 | all | 504 | 2772 | 2.2 | 3.9 | 5.1 | [4.5, 6.0] | 350 |
| pooled (diagnostic only) | dev | 356 | 1909 | 1.8 | 2.8 | 3.5 |  | 317 |
| pooled (diagnostic only) | test | 1003 | 4725 | 2.1 | 3.4 | 4.0 |  | 735 |
| pooled (diagnostic only) | all | 1359 | 6634 | 2.0 | 3.2 | 3.8 | [3.5, 4.2] | 1052 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 12 | 4 | 5 | -1 | 1.000 |
| strong vote | NOT licensed | 132 | 21 | 83 | -62 | 0.000 |
| moderate vote | licensed | 24 | 11 | 5 | +6 | 0.210 |
| moderate vote | NOT licensed | 202 | 43 | 77 | -34 | 0.002 |
| weak vote | licensed | 338 | 71 | 33 | +38 | 0.000 |
| weak vote | NOT licensed | 141 | 20 | 24 | -4 | 0.652 |
| ragged | NOT licensed | 149 | 28 | 34 | -6 | 0.526 |
| **all buckets** | **licensed** | 374 | 86 | 43 | **+43** | 0.000 |
| **all buckets** | **NOT licensed** | 624 | 112 | 218 | **-106** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 12 | 5 | 5 | +0 | 1.000 |
| strong vote | NOT licensed | 130 | 12 | 96 | -84 | 0.000 |
| moderate vote | licensed | 22 | 11 | 7 | +4 | 0.481 |
| moderate vote | NOT licensed | 180 | 32 | 74 | -42 | 0.000 |
| weak vote | licensed | 203 | 30 | 23 | +7 | 0.410 |
| weak vote | NOT licensed | 169 | 18 | 29 | -11 | 0.144 |
| ragged | NOT licensed | 125 | 25 | 37 | -12 | 0.162 |
| **all buckets** | **licensed** | 237 | 46 | 35 | **+11** | 0.266 |
| **all buckets** | **NOT licensed** | 604 | 87 | 236 | **-149** | 0.000 |

### A4: CVS accuracy (3804 scored; 374/998 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2710/3804 (71.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 2668/3804 (70.1%) | 87 | 129 | -42 | 0.005 |
| ESV v3 (strict SOUND) | 2572/3804 (67.6%) | 133 | 271 | -138 | 0.000 |
| Judge-select | 2647/3804 (69.6%) | 198 | 261 | -63 | 0.004 |
| CVS (licensed selection) | 2753/3804 (72.4%) | 86 | 43 | +43 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 174 | 89 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 299 | 118 | 0.000 |
| CVS vs Judge-select | 218 | 112 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1083/1188 (91.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1075/1188 (90.5%) | 5 | 13 | -8 | 0.096 |
| ESV v3 (strict SOUND) | 1060/1188 (89.2%) | 18 | 41 | -23 | 0.004 |
| Judge-select | 1078/1188 (90.7%) | 31 | 36 | -5 | 0.625 |
| CVS (licensed selection) | 1091/1188 (91.8%) | 11 | 3 | +8 | 0.057 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 22 | 6 | 0.004 |
| CVS vs ESV v3 (strict SOUND) | 48 | 17 | 0.000 |
| CVS vs Judge-select | 33 | 20 | 0.098 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 561/1154 (48.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 538/1154 (46.6%) | 47 | 70 | -23 | 0.042 |
| ESV v3 (strict SOUND) | 494/1154 (42.8%) | 66 | 133 | -67 | 0.000 |
| Judge-select | 514/1154 (44.5%) | 95 | 142 | -47 | 0.003 |
| CVS (licensed selection) | 571/1154 (49.5%) | 25 | 15 | +10 | 0.154 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 81 | 48 | 0.005 |
| CVS vs ESV v3 (strict SOUND) | 139 | 62 | 0.000 |
| CVS vs Judge-select | 127 | 70 | 0.000 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1066/1462 (72.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1055/1462 (72.2%) | 35 | 46 | -11 | 0.266 |
| ESV v3 (strict SOUND) | 1018/1462 (69.6%) | 49 | 97 | -48 | 0.000 |
| Judge-select | 1055/1462 (72.2%) | 72 | 83 | -11 | 0.422 |
| CVS (licensed selection) | 1091/1462 (74.6%) | 50 | 25 | +25 | 0.005 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 71 | 35 | 0.001 |
| CVS vs ESV v3 (strict SOUND) | 112 | 39 | 0.000 |
| CVS vs Judge-select | 58 | 22 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 12 | 4 | 5 | -1 | 1.000 |
| strong vote | NOT licensed | 132 | 21 | 83 | -62 | 0.000 |
| moderate vote | licensed | 24 | 10 | 6 | +4 | 0.454 |
| moderate vote | NOT licensed | 202 | 44 | 76 | -32 | 0.004 |
| weak vote | licensed | 304 | 58 | 35 | +23 | 0.022 |
| weak vote | NOT licensed | 175 | 33 | 22 | +11 | 0.177 |
| ragged | NOT licensed | 149 | 28 | 34 | -6 | 0.526 |
| **all buckets** | **licensed** | 340 | 72 | 46 | **+26** | 0.021 |
| **all buckets** | **NOT licensed** | 658 | 126 | 215 | **-89** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 12 | 5 | 5 | +0 | 1.000 |
| strong vote | NOT licensed | 130 | 12 | 96 | -84 | 0.000 |
| moderate vote | licensed | 24 | 11 | 9 | +2 | 0.824 |
| moderate vote | NOT licensed | 178 | 32 | 72 | -40 | 0.000 |
| weak vote | licensed | 209 | 29 | 33 | -4 | 0.704 |
| weak vote | NOT licensed | 163 | 19 | 19 | +0 | 1.000 |
| ragged | NOT licensed | 125 | 25 | 37 | -12 | 0.162 |
| **all buckets** | **licensed** | 245 | 45 | 47 | **-2** | 0.917 |
| **all buckets** | **NOT licensed** | 596 | 88 | 224 | **-136** | 0.000 |

### A4: CVS accuracy (3804 scored; 340/998 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 2710/3804 (71.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 2668/3804 (70.1%) | 87 | 129 | -42 | 0.005 |
| ESV v3 (strict SOUND) | 2572/3804 (67.6%) | 133 | 271 | -138 | 0.000 |
| Judge-select | 2647/3804 (69.6%) | 198 | 261 | -63 | 0.004 |
| CVS (licensed selection) | 2736/3804 (71.9%) | 72 | 46 | +26 | 0.021 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 161 | 93 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 288 | 124 | 0.000 |
| CVS vs Judge-select | 215 | 126 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1083/1188 (91.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1075/1188 (90.5%) | 5 | 13 | -8 | 0.096 |
| ESV v3 (strict SOUND) | 1060/1188 (89.2%) | 18 | 41 | -23 | 0.004 |
| Judge-select | 1078/1188 (90.7%) | 31 | 36 | -5 | 0.625 |
| CVS (licensed selection) | 1087/1188 (91.5%) | 8 | 4 | +4 | 0.388 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 18 | 6 | 0.023 |
| CVS vs ESV v3 (strict SOUND) | 45 | 18 | 0.001 |
| CVS vs Judge-select | 32 | 23 | 0.281 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 561/1154 (48.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 538/1154 (46.6%) | 47 | 70 | -23 | 0.042 |
| ESV v3 (strict SOUND) | 494/1154 (42.8%) | 66 | 133 | -67 | 0.000 |
| Judge-select | 514/1154 (44.5%) | 95 | 142 | -47 | 0.003 |
| CVS (licensed selection) | 562/1154 (48.7%) | 18 | 17 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 75 | 51 | 0.040 |
| CVS vs ESV v3 (strict SOUND) | 133 | 65 | 0.000 |
| CVS vs Judge-select | 125 | 77 | 0.001 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1066/1462 (72.9%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1055/1462 (72.2%) | 35 | 46 | -11 | 0.266 |
| ESV v3 (strict SOUND) | 1018/1462 (69.6%) | 49 | 97 | -48 | 0.000 |
| Judge-select | 1055/1462 (72.2%) | 72 | 83 | -11 | 0.422 |
| CVS (licensed selection) | 1087/1462 (74.4%) | 46 | 25 | +21 | 0.017 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 68 | 36 | 0.002 |
| CVS vs ESV v3 (strict SOUND) | 110 | 41 | 0.000 |
| CVS vs Judge-select | 58 | 26 | 0.001 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 9 | 4 | 2 | +2 | 0.688 |
| strong vote | NOT licensed | 96 | 17 | 62 | -45 | 0.000 |
| moderate vote | licensed | 38 | 9 | 10 | -1 | 1.000 |
| moderate vote | NOT licensed | 115 | 27 | 43 | -16 | 0.072 |
| weak vote | licensed | 189 | 42 | 16 | +26 | 0.001 |
| weak vote | NOT licensed | 149 | 24 | 25 | -1 | 1.000 |
| ragged | licensed | 85 | 16 | 17 | -1 | 1.000 |
| ragged | NOT licensed | 20 | 5 | 5 | +0 | 1.000 |
| **all buckets** | **licensed** | 321 | 71 | 45 | **+26** | 0.020 |
| **all buckets** | **NOT licensed** | 380 | 73 | 135 | **-62** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 8 | 4 | 2 | +2 | 0.688 |
| strong vote | NOT licensed | 90 | 11 | 65 | -54 | 0.000 |
| moderate vote | licensed | 26 | 5 | 10 | -5 | 0.302 |
| moderate vote | NOT licensed | 119 | 26 | 49 | -23 | 0.011 |
| weak vote | licensed | 97 | 10 | 12 | -2 | 0.832 |
| weak vote | NOT licensed | 162 | 27 | 28 | -1 | 1.000 |
| ragged | NOT licensed | 90 | 19 | 25 | -6 | 0.451 |
| **all buckets** | **licensed** | 131 | 19 | 24 | **-5** | 0.542 |
| **all buckets** | **NOT licensed** | 461 | 83 | 167 | **-84** | 0.000 |

### A4: CVS accuracy (2726 scored; 321/701 attempted overturns licensed)

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 1950/2726 (71.5%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1926/2726 (70.7%) | 63 | 87 | -24 | 0.060 |
| ESV v3 (strict SOUND) | 1861/2726 (68.3%) | 102 | 191 | -89 | 0.000 |
| Judge-select | 1914/2726 (70.2%) | 144 | 180 | -36 | 0.052 |
| CVS (licensed selection) | 1976/2726 (72.5%) | 71 | 45 | +26 | 0.020 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 120 | 70 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 207 | 92 | 0.000 |
| CVS vs Judge-select | 135 | 73 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 760/828 (91.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 755/828 (91.2%) | 4 | 9 | -5 | 0.267 |
| ESV v3 (strict SOUND) | 741/828 (89.5%) | 11 | 30 | -19 | 0.004 |
| Judge-select | 752/828 (90.8%) | 18 | 26 | -8 | 0.291 |
| CVS (licensed selection) | 759/828 (91.7%) | 4 | 5 | -1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 12 | 8 | 0.503 |
| CVS vs ESV v3 (strict SOUND) | 32 | 14 | 0.011 |
| CVS vs Judge-select | 21 | 14 | 0.311 |

**jeebench**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 400/795 (50.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 382/795 (48.1%) | 32 | 50 | -18 | 0.060 |
| ESV v3 (strict SOUND) | 363/795 (45.7%) | 51 | 88 | -37 | 0.002 |
| Judge-select | 372/795 (46.8%) | 68 | 96 | -28 | 0.035 |
| CVS (licensed selection) | 406/795 (51.1%) | 34 | 28 | +6 | 0.526 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 59 | 35 | 0.017 |
| CVS vs ESV v3 (strict SOUND) | 90 | 47 | 0.000 |
| CVS vs Judge-select | 68 | 34 | 0.001 |

**math500**

| arm | accuracy | fixes vs maj@8 | breaks vs maj@8 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@8 | 790/1103 (71.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 789/1103 (71.5%) | 27 | 28 | -1 | 1.000 |
| ESV v3 (strict SOUND) | 757/1103 (68.6%) | 40 | 73 | -33 | 0.002 |
| Judge-select | 790/1103 (71.6%) | 58 | 58 | +0 | 1.000 |
| CVS (licensed selection) | 811/1103 (73.5%) | 33 | 12 | +21 | 0.002 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 49 | 27 | 0.015 |
| CVS vs ESV v3 (strict SOUND) | 85 | 31 | 0.000 |
| CVS vs Judge-select | 46 | 25 | 0.017 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 81 | 549 | 0/81 (0.0%) | 0/549 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 236 | 200 | 227/236 (96.2%) | 105/200 (52.5%) | 1.8 |
| gsm8k | SOUND, flagged | 4 | 4 | 0/4 (0.0%) | 0/4 (0.0%) | n/a |
| gsm8k | unreadable | 1 | 7 | 0/1 (0.0%) | 0/7 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 314 | 2197 | 0/314 (0.0%) | 0/2197 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 212 | 858 | 179/212 (84.4%) | 531/858 (61.9%) | 1.4 |
| jeebench | SOUND, flagged | 7 | 44 | 0/7 (0.0%) | 0/44 (0.0%) | n/a |
| jeebench | unreadable | 0 | 3 | - | 0/3 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 179 | 1964 | 0/179 (0.0%) | 0/1964 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 320 | 788 | 277/320 (86.6%) | 390/788 (49.5%) | 1.7 |
| math500 | SOUND, flagged | 5 | 20 | 0/5 (0.0%) | 0/20 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 574 | 4710 | 0/574 (0.0%) | 0/4710 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 768 | 1846 | 683/768 (88.9%) | 1026/1846 (55.6%) | 1.6 |
| pooled | SOUND, flagged | 16 | 68 | 0/16 (0.0%) | 0/68 (0.0%) | n/a |
| pooled | unreadable | 1 | 10 | 0/1 (0.0%) | 0/10 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 81 | 549 | 44/81 (54.3%) | 35/549 (6.4%) | 8.5 |
| gsm8k | SOUND, 0 flags | 236 | 200 | 206/236 (87.3%) | 53/200 (26.5%) | 3.3 |
| gsm8k | SOUND, flagged | 4 | 4 | 3/4 (75.0%) | 2/4 (50.0%) | 1.5 |
| gsm8k | unreadable | 1 | 7 | 1/1 (100.0%) | 0/7 (0.0%) | inf |
| jeebench | FLAWED, step + fact | 314 | 2197 | 108/314 (34.4%) | 286/2197 (13.0%) | 2.6 |
| jeebench | SOUND, 0 flags | 212 | 858 | 133/212 (62.7%) | 306/858 (35.7%) | 1.8 |
| jeebench | SOUND, flagged | 7 | 44 | 5/7 (71.4%) | 19/44 (43.2%) | 1.7 |
| jeebench | unreadable | 0 | 3 | - | 1/3 (33.3%) | n/a |
| math500 | FLAWED, step + fact | 179 | 1964 | 78/179 (43.6%) | 102/1964 (5.2%) | 8.4 |
| math500 | SOUND, 0 flags | 320 | 788 | 246/320 (76.9%) | 242/788 (30.7%) | 2.5 |
| math500 | SOUND, flagged | 5 | 20 | 3/5 (60.0%) | 6/20 (30.0%) | 2.0 |
| pooled | FLAWED, step + fact | 574 | 4710 | 230/574 (40.1%) | 423/4710 (9.0%) | 4.5 |
| pooled | SOUND, 0 flags | 768 | 1846 | 585/768 (76.2%) | 601/1846 (32.6%) | 2.3 |
| pooled | SOUND, flagged | 16 | 68 | 11/16 (68.8%) | 27/68 (39.7%) | 1.7 |
| pooled | unreadable | 1 | 10 | 1/1 (100.0%) | 1/10 (10.0%) | 10.0 |
