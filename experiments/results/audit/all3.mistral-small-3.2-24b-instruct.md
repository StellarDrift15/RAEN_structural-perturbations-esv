# Eq. (2) audit (checker `mistral-small-3.2-24b-instruct`, k = 4, bar conditioned on split)

Offline re-scoring of stored records; no model calls. Dev pairs are < 60, test pairs >= 60. Every fit is **per benchmark**.

## jeebench

Solvers: gemma-3-4b-it, mistral-nemo. Instances: 772.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 3-1 | strong vote | 49 | 93 | 142 |
| 2-1-1 | moderate vote | 73 | 156 | 229 |
| 2-2 | weak vote | 8 | 39 | 47 |
| 1-1-1-1 | weak vote | 59 | 132 | 191 |
| ragged | ragged | 30 | 55 | 85 |

Gate closed (unanimous, no call): 78. Gate open: 694.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 3-1 | strong vote | 3.2 | 3.9 | 3.6 | 53/142 | 20/142 |
| 2-1-1 | moderate vote | 1.5 | 3.0 | 2.5 | 52/229 | 48/458 |
| 2-2 | weak vote | 1.0 | 0.5 | 0.6 | 11/47 | 16/47 |
| 1-1-1-1 | weak vote | 1.5 | 0.8 | 1.0 | 13/191 | 38/573 |
| ragged | ragged | 1.1 | 1.8 | 1.5 | 14/85 | 15/126 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 3-vote majority | 5.0 | 6.3 | 5.8 |
| 2-vote over a 3-vote majority | 2.4 | 1.9 | 2.0 |
| 1-vote over a 2-vote majority | 2.0 | 3.4 | 3.0 |

## math500

Solvers: gemma-3-4b-it, mistral-nemo. Instances: 976.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 3-1 | strong vote | 32 | 90 | 122 |
| 2-1-1 | moderate vote | 44 | 141 | 185 |
| 2-2 | weak vote | 6 | 39 | 45 |
| 1-1-1-1 | weak vote | 54 | 178 | 232 |
| ragged | ragged | 2 | 7 | 9 |

Gate closed (unanimous, no call): 383. Gate open: 593.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 3-1 | strong vote | 65.0 | 23.7 | 30.0 | 86/122 | 9/122 |
| 2-1-1 | moderate vote | 2.2 | 3.6 | 3.2 | 60/185 | 48/370 |
| 2-2 | weak vote | 0.5 | 3.7 | 2.7 | 21/45 | 11/45 |
| 1-1-1-1 | weak vote | 1.2 | 1.1 | 1.2 | 19/232 | 50/696 |
| ragged | ragged | inf | 0.0 | 0.0 | 0/9 | 3/16 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 3-vote majority | 45.1 | 20.5 | 24.5 |
| 2-vote over a 3-vote majority | 9.1 | 3.9 | 4.7 |
| 1-vote over a 2-vote majority | 4.9 | 5.3 | 5.2 |

## gsm8k

Solvers: gemma-3-4b-it, mistral-nemo. Instances: 792.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 3-1 | strong vote | 28 | 95 | 123 |
| 2-1-1 | moderate vote | 23 | 40 | 63 |
| 2-2 | weak vote | 7 | 17 | 24 |
| 1-1-1-1 | weak vote | 12 | 16 | 28 |

Gate closed (unanimous, no call): 554. Gate open: 238.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 3-1 | strong vote | 99.0 | 67.0 | 69.8 | 102/123 | 8/123 |
| 2-1-1 | moderate vote | 5.2 | 4.8 | 4.9 | 33/63 | 23/126 |
| 2-2 | weak vote | 0.2 | 0.4 | 0.3 | 7/24 | 14/24 |
| 1-1-1-1 | weak vote | 1.5 | 0.6 | 0.8 | 3/28 | 11/84 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 3-vote majority | 33.6 | 33.3 | 34.1 |
| 2-vote over a 3-vote majority | 3.5 | 5.9 | 5.1 |
| 1-vote over a 2-vote majority | 9.7 | 5.6 | 6.7 |

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| gsm8k | dev | 53 | 134 | 2.3 | 2.7 | 5.3 |  | 21 |
| gsm8k | test | 148 | 260 | 3.0 | 3.7 | 4.8 |  | 42 |
| gsm8k | all | 201 | 394 | 2.8 | 3.3 | 4.9 | [3.9, 6.4] | 63 |
| jeebench | dev | 83 | 562 | 1.2 | 1.8 | 1.8 |  | 136 |
| jeebench | test | 197 | 1198 | 1.6 | 1.7 | 2.0 |  | 283 |
| jeebench | all | 280 | 1760 | 1.5 | 1.7 | 1.9 | [1.6, 2.3] | 419 |
| math500 | dev | 74 | 356 | 2.0 | 2.5 | 3.4 |  | 72 |
| math500 | test | 233 | 1179 | 2.2 | 2.8 | 3.8 |  | 210 |
| math500 | all | 307 | 1535 | 2.2 | 2.7 | 3.7 | [3.2, 4.2] | 282 |
| pooled (diagnostic only) | dev | 210 | 1052 | 1.7 | 2.3 | 2.9 |  | 229 |
| pooled (diagnostic only) | test | 578 | 2637 | 2.1 | 2.5 | 3.1 |  | 535 |
| pooled (diagnostic only) | all | 788 | 3689 | 2.0 | 2.4 | 3.0 | [2.7, 3.3] | 764 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 84 | 19 | 33 | -14 | 0.070 |
| moderate vote | licensed | 105 | 45 | 22 | +23 | 0.007 |
| moderate vote | NOT licensed | 124 | 24 | 27 | -3 | 0.780 |
| weak vote | licensed | 282 | 63 | 20 | +43 | 0.000 |
| ragged | licensed | 40 | 8 | 3 | +5 | 0.227 |
| **all buckets** | **licensed** | 427 | 116 | 45 | **+71** | 0.000 |
| **all buckets** | **NOT licensed** | 208 | 43 | 60 | **-17** | 0.114 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 87 | 17 | 41 | -24 | 0.002 |
| moderate vote | NOT licensed | 178 | 39 | 39 | +0 | 1.000 |
| weak vote | licensed | 170 | 37 | 11 | +26 | 0.000 |
| ragged | licensed | 24 | 5 | 4 | +1 | 1.000 |
| **all buckets** | **licensed** | 194 | 42 | 15 | **+27** | 0.000 |
| **all buckets** | **NOT licensed** | 265 | 56 | 80 | **-24** | 0.048 |

### A4: CVS accuracy (2540 scored; 427/635 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1425/2540 (56.1%) | 98 | 95 | +3 | 0.886 |
| Judge-select | 1476/2540 (58.1%) | 159 | 105 | +54 | 0.001 |
| CVS (licensed selection) | 1493/2540 (58.8%) | 116 | 45 | +71 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 133 | 69 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 144 | 76 | 0.000 |
| CVS vs Judge-select | 60 | 43 | 0.114 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 682/792 (86.1%) | 19 | 20 | -1 | 1.000 |
| Judge-select | 699/792 (88.3%) | 33 | 17 | +16 | 0.033 |
| CVS (licensed selection) | 704/792 (88.9%) | 30 | 9 | +21 | 0.001 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 20 | 10 | 0.099 |
| CVS vs ESV v3 (strict SOUND) | 36 | 14 | 0.003 |
| CVS vs Judge-select | 8 | 3 | 0.227 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 184/772 (23.8%) | 37 | 38 | -1 | 1.000 |
| Judge-select | 191/772 (24.7%) | 58 | 52 | +6 | 0.634 |
| CVS (licensed selection) | 197/772 (25.5%) | 25 | 13 | +12 | 0.073 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 53 | 26 | 0.003 |
| CVS vs ESV v3 (strict SOUND) | 51 | 38 | 0.203 |
| CVS vs Judge-select | 39 | 33 | 0.556 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 559/976 (57.3%) | 42 | 37 | +5 | 0.653 |
| Judge-select | 586/976 (60.0%) | 68 | 36 | +32 | 0.002 |
| CVS (licensed selection) | 592/976 (60.7%) | 61 | 23 | +38 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 60 | 33 | 0.007 |
| CVS vs ESV v3 (strict SOUND) | 57 | 24 | 0.000 |
| CVS vs Judge-select | 13 | 7 | 0.263 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 84 | 19 | 33 | -14 | 0.070 |
| moderate vote | licensed | 86 | 31 | 21 | +10 | 0.212 |
| moderate vote | NOT licensed | 143 | 38 | 28 | +10 | 0.268 |
| weak vote | licensed | 282 | 63 | 20 | +43 | 0.000 |
| ragged | licensed | 40 | 8 | 3 | +5 | 0.227 |
| **all buckets** | **licensed** | 408 | 102 | 44 | **+58** | 0.000 |
| **all buckets** | **NOT licensed** | 227 | 57 | 61 | **-4** | 0.783 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 87 | 17 | 41 | -24 | 0.002 |
| moderate vote | NOT licensed | 178 | 39 | 39 | +0 | 1.000 |
| weak vote | licensed | 164 | 33 | 11 | +22 | 0.001 |
| weak vote | NOT licensed | 6 | 4 | 0 | +4 | 0.125 |
| ragged | licensed | 24 | 5 | 4 | +1 | 1.000 |
| **all buckets** | **licensed** | 188 | 38 | 15 | **+23** | 0.002 |
| **all buckets** | **NOT licensed** | 271 | 60 | 80 | **-20** | 0.108 |

### A4: CVS accuracy (2540 scored; 408/635 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1425/2540 (56.1%) | 98 | 95 | +3 | 0.886 |
| Judge-select | 1476/2540 (58.1%) | 159 | 105 | +54 | 0.001 |
| CVS (licensed selection) | 1480/2540 (58.3%) | 102 | 44 | +58 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 123 | 72 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 133 | 78 | 0.000 |
| CVS vs Judge-select | 61 | 57 | 0.783 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 682/792 (86.1%) | 19 | 20 | -1 | 1.000 |
| Judge-select | 699/792 (88.3%) | 33 | 17 | +16 | 0.033 |
| CVS (licensed selection) | 691/792 (87.2%) | 16 | 8 | +8 | 0.152 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 10 | 13 | 0.678 |
| CVS vs ESV v3 (strict SOUND) | 25 | 16 | 0.211 |
| CVS vs Judge-select | 9 | 17 | 0.169 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 184/772 (23.8%) | 37 | 38 | -1 | 1.000 |
| Judge-select | 191/772 (24.7%) | 58 | 52 | +6 | 0.634 |
| CVS (licensed selection) | 197/772 (25.5%) | 25 | 13 | +12 | 0.073 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 53 | 26 | 0.003 |
| CVS vs ESV v3 (strict SOUND) | 51 | 38 | 0.203 |
| CVS vs Judge-select | 39 | 33 | 0.556 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 559/976 (57.3%) | 42 | 37 | +5 | 0.653 |
| Judge-select | 586/976 (60.0%) | 68 | 36 | +32 | 0.002 |
| CVS (licensed selection) | 592/976 (60.7%) | 61 | 23 | +38 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 60 | 33 | 0.007 |
| CVS vs ESV v3 (strict SOUND) | 57 | 24 | 0.000 |
| CVS vs Judge-select | 13 | 7 | 0.263 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 55 | 13 | 24 | -11 | 0.099 |
| moderate vote | licensed | 155 | 46 | 39 | +7 | 0.515 |
| weak vote | licensed | 207 | 50 | 17 | +33 | 0.000 |
| ragged | licensed | 25 | 5 | 3 | +2 | 0.727 |
| ragged | NOT licensed | 3 | 2 | 0 | +2 | 0.500 |
| **all buckets** | **licensed** | 387 | 101 | 59 | **+42** | 0.001 |
| **all buckets** | **NOT licensed** | 58 | 15 | 24 | **-9** | 0.200 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 65 | 13 | 28 | -15 | 0.028 |
| moderate vote | licensed | 115 | 25 | 26 | -1 | 1.000 |
| moderate vote | NOT licensed | 12 | 3 | 6 | -3 | 0.508 |
| weak vote | licensed | 122 | 29 | 8 | +21 | 0.001 |
| ragged | licensed | 17 | 4 | 3 | +1 | 1.000 |
| ragged | NOT licensed | 1 | 1 | 0 | +1 | 1.000 |
| **all buckets** | **licensed** | 254 | 58 | 37 | **+21** | 0.040 |
| **all buckets** | **NOT licensed** | 78 | 17 | 34 | **-17** | 0.024 |

### A4: CVS accuracy (1820 scored; 387/445 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1025/1820 (56.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1033/1820 (56.8%) | 65 | 57 | +8 | 0.526 |
| ESV v3 (strict SOUND) | 1029/1820 (56.5%) | 75 | 71 | +4 | 0.804 |
| Judge-select | 1058/1820 (58.1%) | 116 | 83 | +33 | 0.023 |
| CVS (licensed selection) | 1067/1820 (58.6%) | 101 | 59 | +42 | 0.001 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 98 | 64 | 0.009 |
| CVS vs ESV v3 (strict SOUND) | 105 | 67 | 0.005 |
| CVS vs Judge-select | 24 | 15 | 0.200 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 480/552 (87.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 489/552 (88.6%) | 13 | 4 | +9 | 0.049 |
| ESV v3 (strict SOUND) | 480/552 (87.0%) | 15 | 15 | +0 | 1.000 |
| Judge-select | 489/552 (88.6%) | 23 | 14 | +9 | 0.188 |
| CVS (licensed selection) | 494/552 (89.5%) | 21 | 7 | +14 | 0.013 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 13 | 8 | 0.383 |
| CVS vs ESV v3 (strict SOUND) | 26 | 12 | 0.034 |
| CVS vs Judge-select | 7 | 2 | 0.180 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 135/532 (25.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 123/532 (23.1%) | 23 | 35 | -12 | 0.148 |
| ESV v3 (strict SOUND) | 133/532 (25.0%) | 26 | 28 | -2 | 0.892 |
| Judge-select | 134/532 (25.2%) | 41 | 42 | -1 | 1.000 |
| CVS (licensed selection) | 137/532 (25.8%) | 36 | 34 | +2 | 0.905 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 43 | 29 | 0.125 |
| CVS vs ESV v3 (strict SOUND) | 39 | 35 | 0.728 |
| CVS vs Judge-select | 8 | 5 | 0.581 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 410/736 (55.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 421/736 (57.2%) | 29 | 18 | +11 | 0.144 |
| ESV v3 (strict SOUND) | 416/736 (56.5%) | 34 | 28 | +6 | 0.526 |
| Judge-select | 435/736 (59.1%) | 52 | 27 | +25 | 0.007 |
| CVS (licensed selection) | 436/736 (59.2%) | 44 | 18 | +26 | 0.001 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 42 | 27 | 0.091 |
| CVS vs ESV v3 (strict SOUND) | 40 | 20 | 0.013 |
| CVS vs Judge-select | 9 | 8 | 1.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 55 | 290 | 0/55 (0.0%) | 0/290 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 141 | 97 | 131/141 (92.9%) | 77/97 (79.4%) | 1.2 |
| gsm8k | SOUND, flagged | 5 | 7 | 0/5 (0.0%) | 0/7 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 142 | 1172 | 0/142 (0.0%) | 0/1172 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 129 | 552 | 117/129 (90.7%) | 422/552 (76.4%) | 1.2 |
| jeebench | SOUND, flagged | 9 | 35 | 0/9 (0.0%) | 0/35 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 107 | 1070 | 0/107 (0.0%) | 0/1070 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 195 | 450 | 175/195 (89.7%) | 323/450 (71.8%) | 1.3 |
| math500 | SOUND, flagged | 5 | 13 | 0/5 (0.0%) | 0/13 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 304 | 2532 | 0/304 (0.0%) | 0/2532 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 465 | 1099 | 423/465 (91.0%) | 822/1099 (74.8%) | 1.2 |
| pooled | SOUND, flagged | 19 | 55 | 0/19 (0.0%) | 0/55 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 55 | 290 | 34/55 (61.8%) | 26/290 (9.0%) | 6.9 |
| gsm8k | SOUND, 0 flags | 141 | 97 | 121/141 (85.8%) | 35/97 (36.1%) | 2.4 |
| gsm8k | SOUND, flagged | 5 | 7 | 4/5 (80.0%) | 2/7 (28.6%) | 2.8 |
| jeebench | FLAWED, step + fact | 142 | 1172 | 35/142 (24.6%) | 152/1172 (13.0%) | 1.9 |
| jeebench | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 129 | 552 | 85/129 (65.9%) | 245/552 (44.4%) | 1.5 |
| jeebench | SOUND, flagged | 9 | 35 | 7/9 (77.8%) | 22/35 (62.9%) | 1.2 |
| math500 | FLAWED, step + fact | 107 | 1070 | 41/107 (38.3%) | 119/1070 (11.1%) | 3.4 |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 195 | 450 | 161/195 (82.6%) | 159/450 (35.3%) | 2.3 |
| math500 | SOUND, flagged | 5 | 13 | 5/5 (100.0%) | 4/13 (30.8%) | 3.2 |
| pooled | FLAWED, step + fact | 304 | 2532 | 110/304 (36.2%) | 297/2532 (11.7%) | 3.1 |
| pooled | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 465 | 1099 | 367/465 (78.9%) | 439/1099 (39.9%) | 2.0 |
| pooled | SOUND, flagged | 19 | 55 | 16/19 (84.2%) | 28/55 (50.9%) | 1.7 |
