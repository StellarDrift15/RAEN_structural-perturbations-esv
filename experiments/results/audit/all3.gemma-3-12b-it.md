# Eq. (2) audit (checker `gemma-3-12b-it`, k = 4, bar conditioned on split)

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
| gsm8k | dev | 53 | 134 | 2.1 | 2.4 | 3.8 |  | 24 |
| gsm8k | test | 148 | 260 | 4.1 | 5.1 | 6.0 |  | 36 |
| gsm8k | all | 201 | 394 | 3.2 | 4.0 | 5.2 | [4.0, 7.0] | 60 |
| jeebench | dev | 83 | 562 | 1.3 | 1.6 | 1.7 |  | 123 |
| jeebench | test | 197 | 1198 | 1.7 | 1.7 | 2.2 |  | 246 |
| jeebench | all | 280 | 1760 | 1.5 | 1.7 | 2.0 | [1.7, 2.4] | 369 |
| math500 | dev | 74 | 356 | 2.4 | 2.6 | 5.2 |  | 47 |
| math500 | test | 233 | 1179 | 2.8 | 3.8 | 5.4 |  | 166 |
| math500 | all | 307 | 1535 | 2.7 | 3.5 | 5.3 | [4.5, 6.3] | 213 |
| pooled (diagnostic only) | dev | 210 | 1052 | 2.1 | 2.3 | 3.0 |  | 194 |
| pooled (diagnostic only) | test | 578 | 2637 | 2.9 | 3.5 | 4.0 |  | 448 |
| pooled (diagnostic only) | all | 788 | 3689 | 2.7 | 3.1 | 3.7 | [3.3, 4.1] | 642 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 73 | 21 | 28 | -7 | 0.392 |
| moderate vote | licensed | 91 | 43 | 16 | +27 | 0.001 |
| moderate vote | NOT licensed | 113 | 17 | 21 | -4 | 0.627 |
| weak vote | licensed | 226 | 67 | 13 | +54 | 0.000 |
| ragged | licensed | 38 | 10 | 5 | +5 | 0.302 |
| **all buckets** | **licensed** | 355 | 120 | 34 | **+86** | 0.000 |
| **all buckets** | **NOT licensed** | 186 | 38 | 49 | **-11** | 0.284 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 41 | 9 | 23 | -14 | 0.020 |
| moderate vote | licensed | 37 | 13 | 12 | +1 | 1.000 |
| moderate vote | NOT licensed | 76 | 14 | 23 | -9 | 0.188 |
| weak vote | licensed | 121 | 31 | 10 | +21 | 0.001 |
| ragged | licensed | 11 | 1 | 3 | -2 | 0.625 |
| **all buckets** | **licensed** | 169 | 45 | 25 | **+20** | 0.022 |
| **all buckets** | **NOT licensed** | 117 | 23 | 46 | **-23** | 0.008 |

### A4: CVS accuracy (2540 scored; 355/541 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1419/2540 (55.9%) | 68 | 71 | -3 | 0.865 |
| Judge-select | 1497/2540 (58.9%) | 158 | 83 | +75 | 0.000 |
| CVS (licensed selection) | 1508/2540 (59.4%) | 120 | 34 | +86 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 144 | 65 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 141 | 52 | 0.000 |
| CVS vs Judge-select | 49 | 38 | 0.284 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 685/792 (86.5%) | 19 | 17 | +2 | 0.868 |
| Judge-select | 702/792 (88.6%) | 39 | 20 | +19 | 0.018 |
| CVS (licensed selection) | 707/792 (89.3%) | 34 | 10 | +24 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 26 | 13 | 0.053 |
| CVS vs ESV v3 (strict SOUND) | 33 | 11 | 0.001 |
| CVS vs Judge-select | 10 | 5 | 0.302 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 176/772 (22.8%) | 21 | 30 | -9 | 0.262 |
| Judge-select | 192/772 (24.9%) | 46 | 39 | +7 | 0.515 |
| CVS (licensed selection) | 196/772 (25.4%) | 20 | 9 | +11 | 0.061 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 52 | 26 | 0.004 |
| CVS vs ESV v3 (strict SOUND) | 43 | 23 | 0.019 |
| CVS vs Judge-select | 30 | 26 | 0.689 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 558/976 (57.2%) | 28 | 24 | +4 | 0.678 |
| Judge-select | 603/976 (61.8%) | 73 | 24 | +49 | 0.000 |
| CVS (licensed selection) | 605/976 (62.0%) | 66 | 15 | +51 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 66 | 26 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 65 | 18 | 0.000 |
| CVS vs Judge-select | 9 | 7 | 0.804 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 73 | 21 | 28 | -7 | 0.392 |
| moderate vote | licensed | 77 | 31 | 16 | +15 | 0.040 |
| moderate vote | NOT licensed | 127 | 29 | 21 | +8 | 0.322 |
| weak vote | licensed | 226 | 67 | 13 | +54 | 0.000 |
| ragged | licensed | 38 | 10 | 5 | +5 | 0.302 |
| **all buckets** | **licensed** | 341 | 108 | 34 | **+74** | 0.000 |
| **all buckets** | **NOT licensed** | 200 | 50 | 49 | **+1** | 1.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 41 | 9 | 23 | -14 | 0.020 |
| moderate vote | licensed | 37 | 13 | 12 | +1 | 1.000 |
| moderate vote | NOT licensed | 76 | 14 | 23 | -9 | 0.188 |
| weak vote | licensed | 121 | 31 | 10 | +21 | 0.001 |
| ragged | licensed | 11 | 1 | 3 | -2 | 0.625 |
| **all buckets** | **licensed** | 169 | 45 | 25 | **+20** | 0.022 |
| **all buckets** | **NOT licensed** | 117 | 23 | 46 | **-23** | 0.008 |

### A4: CVS accuracy (2540 scored; 341/541 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1419/2540 (55.9%) | 68 | 71 | -3 | 0.865 |
| Judge-select | 1497/2540 (58.9%) | 158 | 83 | +75 | 0.000 |
| CVS (licensed selection) | 1496/2540 (58.9%) | 108 | 34 | +74 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 136 | 69 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 136 | 59 | 0.000 |
| CVS vs Judge-select | 49 | 50 | 1.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 685/792 (86.5%) | 19 | 17 | +2 | 0.868 |
| Judge-select | 702/792 (88.6%) | 39 | 20 | +19 | 0.018 |
| CVS (licensed selection) | 695/792 (87.8%) | 22 | 10 | +12 | 0.050 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 18 | 17 | 1.000 |
| CVS vs ESV v3 (strict SOUND) | 28 | 18 | 0.184 |
| CVS vs Judge-select | 10 | 17 | 0.248 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 176/772 (22.8%) | 21 | 30 | -9 | 0.262 |
| Judge-select | 192/772 (24.9%) | 46 | 39 | +7 | 0.515 |
| CVS (licensed selection) | 196/772 (25.4%) | 20 | 9 | +11 | 0.061 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 52 | 26 | 0.004 |
| CVS vs ESV v3 (strict SOUND) | 43 | 23 | 0.019 |
| CVS vs Judge-select | 30 | 26 | 0.689 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 558/976 (57.2%) | 28 | 24 | +4 | 0.678 |
| Judge-select | 603/976 (61.8%) | 73 | 24 | +49 | 0.000 |
| CVS (licensed selection) | 605/976 (62.0%) | 66 | 15 | +51 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 66 | 26 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 65 | 18 | 0.000 |
| CVS vs Judge-select | 9 | 7 | 0.804 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 50 | 18 | 18 | +0 | 1.000 |
| moderate vote | licensed | 129 | 34 | 25 | +9 | 0.298 |
| moderate vote | NOT licensed | 17 | 11 | 2 | +9 | 0.022 |
| weak vote | licensed | 165 | 55 | 11 | +44 | 0.000 |
| ragged | licensed | 22 | 4 | 4 | +0 | 1.000 |
| ragged | NOT licensed | 4 | 3 | 0 | +3 | 0.250 |
| **all buckets** | **licensed** | 316 | 93 | 40 | **+53** | 0.000 |
| **all buckets** | **NOT licensed** | 71 | 32 | 20 | **+12** | 0.126 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 25 | 7 | 14 | -7 | 0.189 |
| moderate vote | licensed | 66 | 15 | 21 | -6 | 0.405 |
| moderate vote | NOT licensed | 11 | 6 | 4 | +2 | 0.754 |
| weak vote | licensed | 86 | 27 | 6 | +21 | 0.000 |
| ragged | licensed | 7 | 1 | 3 | -2 | 0.625 |
| **all buckets** | **licensed** | 159 | 43 | 30 | **+13** | 0.160 |
| **all buckets** | **NOT licensed** | 36 | 13 | 18 | **-5** | 0.473 |

### A4: CVS accuracy (1820 scored; 316/387 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1025/1820 (56.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1033/1820 (56.8%) | 65 | 57 | +8 | 0.526 |
| ESV v3 (strict SOUND) | 1033/1820 (56.8%) | 56 | 48 | +8 | 0.493 |
| Judge-select | 1090/1820 (59.9%) | 125 | 60 | +65 | 0.000 |
| CVS (licensed selection) | 1078/1820 (59.2%) | 93 | 40 | +53 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 103 | 58 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 100 | 55 | 0.000 |
| CVS vs Judge-select | 20 | 32 | 0.126 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 480/552 (87.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 489/552 (88.6%) | 13 | 4 | +9 | 0.049 |
| ESV v3 (strict SOUND) | 485/552 (87.9%) | 16 | 11 | +5 | 0.442 |
| Judge-select | 497/552 (90.0%) | 30 | 13 | +17 | 0.014 |
| CVS (licensed selection) | 492/552 (89.1%) | 15 | 3 | +12 | 0.008 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 12 | 9 | 0.664 |
| CVS vs ESV v3 (strict SOUND) | 20 | 13 | 0.296 |
| CVS vs Judge-select | 10 | 15 | 0.424 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 135/532 (25.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 123/532 (23.1%) | 23 | 35 | -12 | 0.148 |
| ESV v3 (strict SOUND) | 128/532 (24.1%) | 14 | 21 | -7 | 0.311 |
| Judge-select | 143/532 (26.9%) | 38 | 30 | +8 | 0.396 |
| CVS (licensed selection) | 140/532 (26.3%) | 30 | 25 | +5 | 0.590 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 44 | 27 | 0.057 |
| CVS vs ESV v3 (strict SOUND) | 37 | 25 | 0.162 |
| CVS vs Judge-select | 5 | 8 | 0.581 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 410/736 (55.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 421/736 (57.2%) | 29 | 18 | +11 | 0.144 |
| ESV v3 (strict SOUND) | 420/736 (57.1%) | 26 | 16 | +10 | 0.164 |
| Judge-select | 450/736 (61.1%) | 57 | 17 | +40 | 0.000 |
| CVS (licensed selection) | 446/736 (60.6%) | 48 | 12 | +36 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 47 | 22 | 0.004 |
| CVS vs ESV v3 (strict SOUND) | 43 | 17 | 0.001 |
| CVS vs Judge-select | 5 | 9 | 0.424 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 88 | 326 | 0/88 (0.0%) | 0/326 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 1 | 0 | 0/1 (0.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 105 | 65 | 99/105 (94.3%) | 49/65 (75.4%) | 1.3 |
| gsm8k | SOUND, flagged | 7 | 3 | 0/7 (0.0%) | 0/3 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 228 | 1549 | 0/228 (0.0%) | 0/1549 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 50 | 202 | 47/50 (94.0%) | 178/202 (88.1%) | 1.1 |
| jeebench | SOUND, flagged | 2 | 9 | 0/2 (0.0%) | 0/9 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 181 | 1295 | 0/181 (0.0%) | 0/1295 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 0 | 9 | - | 0/9 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 123 | 222 | 113/123 (91.9%) | 163/222 (73.4%) | 1.3 |
| math500 | SOUND, flagged | 3 | 8 | 0/3 (0.0%) | 0/8 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 497 | 3170 | 0/497 (0.0%) | 0/3170 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 1 | 9 | 0/1 (0.0%) | 0/9 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 278 | 489 | 259/278 (93.2%) | 390/489 (79.8%) | 1.2 |
| pooled | SOUND, flagged | 12 | 20 | 0/12 (0.0%) | 0/20 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 88 | 326 | 53/88 (60.2%) | 40/326 (12.3%) | 4.9 |
| gsm8k | FLAWED, step or fact | 1 | 0 | 1/1 (100.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 105 | 65 | 99/105 (94.3%) | 19/65 (29.2%) | 3.2 |
| gsm8k | SOUND, flagged | 7 | 3 | 6/7 (85.7%) | 1/3 (33.3%) | 2.6 |
| jeebench | FLAWED, step + fact | 228 | 1549 | 88/228 (38.6%) | 273/1549 (17.6%) | 2.2 |
| jeebench | SOUND, 0 flags | 50 | 202 | 31/50 (62.0%) | 92/202 (45.5%) | 1.4 |
| jeebench | SOUND, flagged | 2 | 9 | 1/2 (50.0%) | 4/9 (44.4%) | 1.1 |
| math500 | FLAWED, step + fact | 181 | 1295 | 119/181 (65.7%) | 137/1295 (10.6%) | 6.2 |
| math500 | FLAWED, step or fact | 0 | 9 | - | 0/9 (0.0%) | n/a |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 123 | 222 | 105/123 (85.4%) | 72/222 (32.4%) | 2.6 |
| math500 | SOUND, flagged | 3 | 8 | 3/3 (100.0%) | 4/8 (50.0%) | 2.0 |
| pooled | FLAWED, step + fact | 497 | 3170 | 260/497 (52.3%) | 450/3170 (14.2%) | 3.7 |
| pooled | FLAWED, step or fact | 1 | 9 | 1/1 (100.0%) | 0/9 (0.0%) | inf |
| pooled | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 278 | 489 | 235/278 (84.5%) | 183/489 (37.4%) | 2.3 |
| pooled | SOUND, flagged | 12 | 20 | 10/12 (83.3%) | 9/20 (45.0%) | 1.9 |
