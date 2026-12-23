# Eq. (2) audit (checker `llama-3.1-8b-instruct`, k = 4, bar conditioned on split)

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
| gsm8k | dev | 53 | 134 | 0.9 | 1.1 | 1.2 |  | 44 |
| gsm8k | test | 148 | 260 | 1.6 | 2.5 | 1.7 |  | 83 |
| gsm8k | all | 201 | 394 | 1.4 | 2.0 | 1.5 | [1.2, 2.0] | 127 |
| jeebench | dev | 83 | 562 | 1.8 | 1.6 | 1.7 |  | 139 |
| jeebench | test | 197 | 1198 | 0.9 | 0.9 | 1.4 |  | 281 |
| jeebench | all | 280 | 1760 | 1.1 | 1.1 | 1.5 | [1.2, 1.8] | 420 |
| math500 | dev | 74 | 356 | 1.2 | 1.2 | 2.0 |  | 91 |
| math500 | test | 233 | 1179 | 1.6 | 1.4 | 1.6 |  | 306 |
| math500 | all | 307 | 1535 | 1.5 | 1.3 | 1.7 | [1.4, 2.0] | 397 |
| pooled (diagnostic only) | dev | 210 | 1052 | 1.4 | 1.3 | 1.7 |  | 274 |
| pooled (diagnostic only) | test | 578 | 2637 | 1.2 | 1.2 | 1.6 |  | 670 |
| pooled (diagnostic only) | all | 788 | 3689 | 1.2 | 1.3 | 1.6 | [1.5, 1.8] | 944 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 105 | 10 | 67 | -57 | 0.000 |
| moderate vote | NOT licensed | 226 | 35 | 69 | -34 | 0.001 |
| weak vote | licensed | 156 | 19 | 15 | +4 | 0.608 |
| weak vote | NOT licensed | 12 | 1 | 4 | -3 | 0.375 |
| ragged | licensed | 18 | 5 | 2 | +3 | 0.453 |
| **all buckets** | **licensed** | 174 | 24 | 17 | **+7** | 0.349 |
| **all buckets** | **NOT licensed** | 343 | 46 | 140 | **-94** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 23 | 5 | 11 | -6 | 0.210 |
| moderate vote | NOT licensed | 70 | 11 | 26 | -15 | 0.020 |
| weak vote | licensed | 58 | 8 | 4 | +4 | 0.388 |
| ragged | licensed | 2 | 0 | 0 | +0 | n/a |
| ragged | NOT licensed | 9 | 0 | 1 | -1 | 1.000 |
| **all buckets** | **licensed** | 60 | 8 | 4 | **+4** | 0.388 |
| **all buckets** | **NOT licensed** | 102 | 16 | 38 | **-22** | 0.004 |

### A4: CVS accuracy (2540 scored; 174/517 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1404/2540 (55.3%) | 24 | 42 | -18 | 0.036 |
| Judge-select | 1335/2540 (52.6%) | 70 | 157 | -87 | 0.000 |
| CVS (licensed selection) | 1429/2540 (56.3%) | 24 | 17 | +7 | 0.349 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 80 | 80 | 1.000 |
| CVS vs ESV v3 (strict SOUND) | 59 | 34 | 0.012 |
| CVS vs Judge-select | 140 | 46 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 681/792 (86.0%) | 5 | 7 | -2 | 0.774 |
| Judge-select | 643/792 (81.2%) | 15 | 55 | -40 | 0.000 |
| CVS (licensed selection) | 687/792 (86.7%) | 7 | 3 | +4 | 0.344 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 8 | 15 | 0.210 |
| CVS vs ESV v3 (strict SOUND) | 12 | 6 | 0.238 |
| CVS vs Judge-select | 52 | 8 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 172/772 (22.3%) | 9 | 22 | -13 | 0.029 |
| Judge-select | 174/772 (22.5%) | 27 | 38 | -11 | 0.215 |
| CVS (licensed selection) | 187/772 (24.2%) | 8 | 6 | +2 | 0.791 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 46 | 29 | 0.064 |
| CVS vs ESV v3 (strict SOUND) | 29 | 14 | 0.032 |
| CVS vs Judge-select | 32 | 19 | 0.092 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 551/976 (56.5%) | 10 | 13 | -3 | 0.678 |
| Judge-select | 518/976 (53.1%) | 28 | 64 | -36 | 0.000 |
| CVS (licensed selection) | 555/976 (56.9%) | 9 | 8 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 26 | 36 | 0.253 |
| CVS vs ESV v3 (strict SOUND) | 18 | 14 | 0.597 |
| CVS vs Judge-select | 56 | 19 | 0.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 105 | 10 | 67 | -57 | 0.000 |
| moderate vote | NOT licensed | 226 | 35 | 69 | -34 | 0.001 |
| weak vote | licensed | 156 | 19 | 15 | +4 | 0.608 |
| weak vote | NOT licensed | 12 | 1 | 4 | -3 | 0.375 |
| ragged | licensed | 12 | 1 | 2 | -1 | 1.000 |
| ragged | NOT licensed | 6 | 4 | 0 | +4 | 0.125 |
| **all buckets** | **licensed** | 168 | 20 | 17 | **+3** | 0.743 |
| **all buckets** | **NOT licensed** | 349 | 50 | 140 | **-90** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 23 | 5 | 11 | -6 | 0.210 |
| moderate vote | NOT licensed | 70 | 11 | 26 | -15 | 0.020 |
| weak vote | licensed | 58 | 8 | 4 | +4 | 0.388 |
| ragged | licensed | 2 | 0 | 0 | +0 | n/a |
| ragged | NOT licensed | 9 | 0 | 1 | -1 | 1.000 |
| **all buckets** | **licensed** | 60 | 8 | 4 | **+4** | 0.388 |
| **all buckets** | **NOT licensed** | 102 | 16 | 38 | **-22** | 0.004 |

### A4: CVS accuracy (2540 scored; 168/517 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1404/2540 (55.3%) | 24 | 42 | -18 | 0.036 |
| Judge-select | 1335/2540 (52.6%) | 70 | 157 | -87 | 0.000 |
| CVS (licensed selection) | 1425/2540 (56.1%) | 20 | 17 | +3 | 0.743 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 79 | 83 | 0.814 |
| CVS vs ESV v3 (strict SOUND) | 55 | 34 | 0.033 |
| CVS vs Judge-select | 140 | 50 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 681/792 (86.0%) | 5 | 7 | -2 | 0.774 |
| Judge-select | 643/792 (81.2%) | 15 | 55 | -40 | 0.000 |
| CVS (licensed selection) | 687/792 (86.7%) | 7 | 3 | +4 | 0.344 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 8 | 15 | 0.210 |
| CVS vs ESV v3 (strict SOUND) | 12 | 6 | 0.238 |
| CVS vs Judge-select | 52 | 8 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 172/772 (22.3%) | 9 | 22 | -13 | 0.029 |
| Judge-select | 174/772 (22.5%) | 27 | 38 | -11 | 0.215 |
| CVS (licensed selection) | 183/772 (23.7%) | 4 | 6 | -2 | 0.754 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 45 | 32 | 0.171 |
| CVS vs ESV v3 (strict SOUND) | 25 | 14 | 0.108 |
| CVS vs Judge-select | 32 | 23 | 0.281 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 551/976 (56.5%) | 10 | 13 | -3 | 0.678 |
| Judge-select | 518/976 (53.1%) | 28 | 64 | -36 | 0.000 |
| CVS (licensed selection) | 555/976 (56.9%) | 9 | 8 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 26 | 36 | 0.253 |
| CVS vs ESV v3 (strict SOUND) | 18 | 14 | 0.597 |
| CVS vs Judge-select | 56 | 19 | 0.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 72 | 8 | 44 | -36 | 0.000 |
| moderate vote | licensed | 70 | 8 | 20 | -12 | 0.036 |
| moderate vote | NOT licensed | 86 | 13 | 33 | -20 | 0.005 |
| weak vote | licensed | 111 | 12 | 15 | -3 | 0.701 |
| weak vote | NOT licensed | 6 | 2 | 0 | +2 | 0.500 |
| ragged | licensed | 13 | 4 | 1 | +3 | 0.375 |
| ragged | NOT licensed | 1 | 1 | 0 | +1 | 1.000 |
| **all buckets** | **licensed** | 194 | 24 | 36 | **-12** | 0.155 |
| **all buckets** | **NOT licensed** | 165 | 24 | 77 | **-53** | 0.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 15 | 3 | 7 | -4 | 0.344 |
| moderate vote | licensed | 23 | 1 | 11 | -10 | 0.006 |
| moderate vote | NOT licensed | 28 | 7 | 10 | -3 | 0.629 |
| weak vote | licensed | 19 | 3 | 2 | +1 | 1.000 |
| weak vote | NOT licensed | 20 | 2 | 1 | +1 | 1.000 |
| ragged | licensed | 7 | 0 | 1 | -1 | 1.000 |
| ragged | NOT licensed | 1 | 0 | 0 | +0 | n/a |
| **all buckets** | **licensed** | 49 | 4 | 14 | **-10** | 0.031 |
| **all buckets** | **NOT licensed** | 64 | 12 | 18 | **-6** | 0.362 |

### A4: CVS accuracy (1820 scored; 194/359 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1025/1820 (56.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1033/1820 (56.8%) | 65 | 57 | +8 | 0.526 |
| ESV v3 (strict SOUND) | 1009/1820 (55.4%) | 16 | 32 | -16 | 0.029 |
| Judge-select | 960/1820 (52.7%) | 48 | 113 | -65 | 0.000 |
| CVS (licensed selection) | 1013/1820 (55.7%) | 24 | 36 | -12 | 0.155 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 54 | 74 | 0.093 |
| CVS vs ESV v3 (strict SOUND) | 43 | 39 | 0.741 |
| CVS vs Judge-select | 77 | 24 | 0.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 480/552 (87.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 489/552 (88.6%) | 13 | 4 | +9 | 0.049 |
| ESV v3 (strict SOUND) | 480/552 (87.0%) | 4 | 4 | +0 | 1.000 |
| Judge-select | 455/552 (82.4%) | 12 | 37 | -25 | 0.000 |
| CVS (licensed selection) | 481/552 (87.1%) | 3 | 2 | +1 | 1.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 4 | 12 | 0.077 |
| CVS vs ESV v3 (strict SOUND) | 6 | 5 | 1.000 |
| CVS vs Judge-select | 35 | 9 | 0.000 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 135/532 (25.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 123/532 (23.1%) | 23 | 35 | -12 | 0.148 |
| ESV v3 (strict SOUND) | 121/532 (22.7%) | 4 | 18 | -14 | 0.004 |
| Judge-select | 124/532 (23.3%) | 19 | 30 | -11 | 0.152 |
| CVS (licensed selection) | 126/532 (23.7%) | 15 | 24 | -9 | 0.200 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 34 | 31 | 0.804 |
| CVS vs ESV v3 (strict SOUND) | 24 | 19 | 0.542 |
| CVS vs Judge-select | 6 | 4 | 0.754 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 410/736 (55.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 421/736 (57.2%) | 29 | 18 | +11 | 0.144 |
| ESV v3 (strict SOUND) | 408/736 (55.4%) | 8 | 10 | -2 | 0.815 |
| Judge-select | 381/736 (51.8%) | 17 | 46 | -29 | 0.000 |
| CVS (licensed selection) | 406/736 (55.2%) | 6 | 10 | -4 | 0.454 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 16 | 31 | 0.040 |
| CVS vs ESV v3 (strict SOUND) | 13 | 15 | 0.851 |
| CVS vs Judge-select | 36 | 11 | 0.000 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 166 | 345 | 0/166 (0.0%) | 0/345 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 4 | 8 | 0/4 (0.0%) | 0/8 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 2 | 0 | 0/2 (0.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 21 | 21 | 21/21 (100.0%) | 21/21 (100.0%) | 1.0 |
| gsm8k | SOUND, flagged | 7 | 19 | 0/7 (0.0%) | 0/19 (0.0%) | n/a |
| gsm8k | unreadable | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 216 | 1388 | 0/216 (0.0%) | 0/1388 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 4 | 25 | 0/4 (0.0%) | 0/25 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 8 | - | 0/8 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 31 | 179 | 30/31 (96.8%) | 169/179 (94.4%) | 1.0 |
| jeebench | SOUND, flagged | 19 | 101 | 0/19 (0.0%) | 0/101 (0.0%) | n/a |
| jeebench | unreadable | 10 | 59 | 0/10 (0.0%) | 0/59 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 245 | 1299 | 0/245 (0.0%) | 0/1299 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 5 | 35 | 0/5 (0.0%) | 0/35 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 1 | 3 | 0/1 (0.0%) | 0/3 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 30 | 123 | 30/30 (100.0%) | 112/123 (91.1%) | 1.1 |
| math500 | SOUND, flagged | 19 | 44 | 0/19 (0.0%) | 0/44 (0.0%) | n/a |
| math500 | unreadable | 7 | 31 | 0/7 (0.0%) | 0/31 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 627 | 3032 | 0/627 (0.0%) | 0/3032 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 13 | 68 | 0/13 (0.0%) | 0/68 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 3 | 11 | 0/3 (0.0%) | 0/11 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 82 | 323 | 81/82 (98.8%) | 302/323 (93.5%) | 1.1 |
| pooled | SOUND, flagged | 45 | 164 | 0/45 (0.0%) | 0/164 (0.0%) | n/a |
| pooled | unreadable | 18 | 91 | 0/18 (0.0%) | 0/91 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 166 | 345 | 75/166 (45.2%) | 102/345 (29.6%) | 1.5 |
| gsm8k | FLAWED, step or fact | 4 | 8 | 4/4 (100.0%) | 1/8 (12.5%) | 8.0 |
| gsm8k | FLAWED, unlocalised | 2 | 0 | 1/2 (50.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 21 | 21 | 16/21 (76.2%) | 11/21 (52.4%) | 1.5 |
| gsm8k | SOUND, flagged | 7 | 19 | 3/7 (42.9%) | 12/19 (63.2%) | 0.7 |
| gsm8k | unreadable | 1 | 1 | 0/1 (0.0%) | 1/1 (100.0%) | 0.0 |
| jeebench | FLAWED, step + fact | 216 | 1388 | 63/216 (29.2%) | 277/1388 (20.0%) | 1.5 |
| jeebench | FLAWED, step or fact | 4 | 25 | 1/4 (25.0%) | 5/25 (20.0%) | 1.2 |
| jeebench | FLAWED, unlocalised | 0 | 8 | - | 3/8 (37.5%) | n/a |
| jeebench | SOUND, 0 flags | 31 | 179 | 18/31 (58.1%) | 81/179 (45.3%) | 1.3 |
| jeebench | SOUND, flagged | 19 | 101 | 13/19 (68.4%) | 38/101 (37.6%) | 1.8 |
| jeebench | unreadable | 10 | 59 | 4/10 (40.0%) | 16/59 (27.1%) | 1.5 |
| math500 | FLAWED, step + fact | 245 | 1299 | 93/245 (38.0%) | 296/1299 (22.8%) | 1.7 |
| math500 | FLAWED, step or fact | 5 | 35 | 2/5 (40.0%) | 7/35 (20.0%) | 2.0 |
| math500 | FLAWED, unlocalised | 1 | 3 | 1/1 (100.0%) | 1/3 (33.3%) | 3.0 |
| math500 | SOUND, 0 flags | 30 | 123 | 17/30 (56.7%) | 64/123 (52.0%) | 1.1 |
| math500 | SOUND, flagged | 19 | 44 | 13/19 (68.4%) | 24/44 (54.5%) | 1.3 |
| math500 | unreadable | 7 | 31 | 6/7 (85.7%) | 5/31 (16.1%) | 5.3 |
| pooled | FLAWED, step + fact | 627 | 3032 | 231/627 (36.8%) | 675/3032 (22.3%) | 1.7 |
| pooled | FLAWED, step or fact | 13 | 68 | 7/13 (53.8%) | 13/68 (19.1%) | 2.8 |
| pooled | FLAWED, unlocalised | 3 | 11 | 2/3 (66.7%) | 4/11 (36.4%) | 1.8 |
| pooled | SOUND, 0 flags | 82 | 323 | 51/82 (62.2%) | 156/323 (48.3%) | 1.3 |
| pooled | SOUND, flagged | 45 | 164 | 29/45 (64.4%) | 74/164 (45.1%) | 1.4 |
| pooled | unreadable | 18 | 91 | 10/18 (55.6%) | 22/91 (24.2%) | 2.3 |
