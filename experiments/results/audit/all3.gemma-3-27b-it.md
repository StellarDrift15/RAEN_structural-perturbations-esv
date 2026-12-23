# Eq. (2) audit (checker `gemma-3-27b-it`, k = 4, bar conditioned on split)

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
| gsm8k | dev | 53 | 134 | 2.8 | 2.7 | 6.2 |  | 18 |
| gsm8k | test | 148 | 260 | 3.3 | 3.4 | 9.7 |  | 24 |
| gsm8k | all | 201 | 394 | 3.2 | 3.2 | 8.2 | [6.2, 11.9] | 42 |
| jeebench | dev | 83 | 562 | 1.2 | 1.4 | 1.4 |  | 138 |
| jeebench | test | 197 | 1198 | 1.8 | 2.0 | 2.0 |  | 271 |
| jeebench | all | 280 | 1760 | 1.6 | 1.8 | 1.8 | [1.5, 2.1] | 409 |
| math500 | dev | 74 | 356 | 2.8 | 3.3 | 5.7 |  | 48 |
| math500 | test | 233 | 1179 | 2.7 | 3.3 | 6.1 |  | 151 |
| math500 | all | 307 | 1535 | 2.8 | 3.3 | 6.0 | [5.2, 7.1] | 199 |
| pooled (diagnostic only) | dev | 210 | 1052 | 2.4 | 2.6 | 3.2 |  | 204 |
| pooled (diagnostic only) | test | 578 | 2637 | 2.8 | 3.2 | 4.1 |  | 446 |
| pooled (diagnostic only) | all | 788 | 3689 | 2.6 | 3.0 | 3.8 | [3.5, 4.2] | 650 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 76 | 21 | 29 | -8 | 0.322 |
| moderate vote | licensed | 86 | 51 | 10 | +41 | 0.000 |
| moderate vote | NOT licensed | 114 | 16 | 24 | -8 | 0.268 |
| weak vote | licensed | 274 | 83 | 15 | +68 | 0.000 |
| ragged | licensed | 37 | 9 | 4 | +5 | 0.267 |
| **all buckets** | **licensed** | 397 | 143 | 29 | **+114** | 0.000 |
| **all buckets** | **NOT licensed** | 190 | 37 | 53 | **-16** | 0.113 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 57 | 12 | 35 | -23 | 0.001 |
| moderate vote | licensed | 48 | 12 | 14 | -2 | 0.845 |
| moderate vote | NOT licensed | 89 | 20 | 26 | -6 | 0.461 |
| weak vote | licensed | 189 | 39 | 13 | +26 | 0.000 |
| ragged | licensed | 25 | 4 | 6 | -2 | 0.754 |
| **all buckets** | **licensed** | 262 | 55 | 33 | **+22** | 0.025 |
| **all buckets** | **NOT licensed** | 146 | 32 | 61 | **-29** | 0.003 |

### A4: CVS accuracy (2540 scored; 397/587 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1415/2540 (55.7%) | 87 | 94 | -7 | 0.656 |
| Judge-select | 1520/2540 (59.8%) | 180 | 82 | +98 | 0.000 |
| CVS (licensed selection) | 1536/2540 (60.5%) | 143 | 29 | +114 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 158 | 51 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 170 | 49 | 0.000 |
| CVS vs Judge-select | 53 | 37 | 0.113 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 680/792 (85.9%) | 21 | 24 | -3 | 0.766 |
| Judge-select | 716/792 (90.4%) | 43 | 10 | +33 | 0.000 |
| CVS (licensed selection) | 720/792 (90.9%) | 40 | 3 | +37 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 31 | 5 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 48 | 8 | 0.000 |
| CVS vs Judge-select | 7 | 3 | 0.344 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 178/772 (23.1%) | 28 | 35 | -7 | 0.450 |
| Judge-select | 185/772 (24.0%) | 52 | 52 | +0 | 1.000 |
| CVS (licensed selection) | 197/772 (25.5%) | 26 | 14 | +12 | 0.081 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 56 | 29 | 0.005 |
| CVS vs ESV v3 (strict SOUND) | 46 | 27 | 0.034 |
| CVS vs Judge-select | 38 | 26 | 0.169 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 557/976 (57.1%) | 38 | 35 | +3 | 0.815 |
| Judge-select | 619/976 (63.4%) | 85 | 20 | +65 | 0.000 |
| CVS (licensed selection) | 619/976 (63.4%) | 77 | 12 | +65 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 71 | 17 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 76 | 14 | 0.000 |
| CVS vs Judge-select | 8 | 8 | 1.000 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 76 | 21 | 29 | -8 | 0.322 |
| moderate vote | licensed | 86 | 51 | 10 | +41 | 0.000 |
| moderate vote | NOT licensed | 114 | 16 | 24 | -8 | 0.268 |
| weak vote | licensed | 274 | 83 | 15 | +68 | 0.000 |
| ragged | licensed | 37 | 9 | 4 | +5 | 0.267 |
| **all buckets** | **licensed** | 397 | 143 | 29 | **+114** | 0.000 |
| **all buckets** | **NOT licensed** | 190 | 37 | 53 | **-16** | 0.113 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 57 | 12 | 35 | -23 | 0.001 |
| moderate vote | licensed | 38 | 2 | 14 | -12 | 0.004 |
| moderate vote | NOT licensed | 99 | 30 | 26 | +4 | 0.689 |
| weak vote | licensed | 189 | 39 | 13 | +26 | 0.000 |
| ragged | licensed | 25 | 4 | 6 | -2 | 0.754 |
| **all buckets** | **licensed** | 252 | 45 | 33 | **+12** | 0.213 |
| **all buckets** | **NOT licensed** | 156 | 42 | 61 | **-19** | 0.076 |

### A4: CVS accuracy (2540 scored; 397/587 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1415/2540 (55.7%) | 87 | 94 | -7 | 0.656 |
| Judge-select | 1520/2540 (59.8%) | 180 | 82 | +98 | 0.000 |
| CVS (licensed selection) | 1536/2540 (60.5%) | 143 | 29 | +114 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 158 | 51 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 170 | 49 | 0.000 |
| CVS vs Judge-select | 53 | 37 | 0.113 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 680/792 (85.9%) | 21 | 24 | -3 | 0.766 |
| Judge-select | 716/792 (90.4%) | 43 | 10 | +33 | 0.000 |
| CVS (licensed selection) | 720/792 (90.9%) | 40 | 3 | +37 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 31 | 5 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 48 | 8 | 0.000 |
| CVS vs Judge-select | 7 | 3 | 0.344 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 178/772 (23.1%) | 28 | 35 | -7 | 0.450 |
| Judge-select | 185/772 (24.0%) | 52 | 52 | +0 | 1.000 |
| CVS (licensed selection) | 197/772 (25.5%) | 26 | 14 | +12 | 0.081 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 56 | 29 | 0.005 |
| CVS vs ESV v3 (strict SOUND) | 46 | 27 | 0.034 |
| CVS vs Judge-select | 38 | 26 | 0.169 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 557/976 (57.1%) | 38 | 35 | +3 | 0.815 |
| Judge-select | 619/976 (63.4%) | 85 | 20 | +65 | 0.000 |
| CVS (licensed selection) | 619/976 (63.4%) | 77 | 12 | +65 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 71 | 17 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 76 | 14 | 0.000 |
| CVS vs Judge-select | 8 | 8 | 1.000 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 46 | 13 | 16 | -3 | 0.711 |
| moderate vote | licensed | 64 | 37 | 7 | +30 | 0.000 |
| moderate vote | NOT licensed | 78 | 12 | 19 | -7 | 0.281 |
| weak vote | licensed | 120 | 54 | 7 | +47 | 0.000 |
| weak vote | NOT licensed | 76 | 12 | 3 | +9 | 0.035 |
| ragged | licensed | 24 | 5 | 3 | +2 | 0.727 |
| ragged | NOT licensed | 3 | 2 | 0 | +2 | 0.500 |
| **all buckets** | **licensed** | 208 | 96 | 17 | **+79** | 0.000 |
| **all buckets** | **NOT licensed** | 203 | 39 | 38 | **+1** | 1.000 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | NOT licensed | 38 | 10 | 22 | -12 | 0.050 |
| moderate vote | licensed | 38 | 9 | 11 | -2 | 0.824 |
| moderate vote | NOT licensed | 61 | 14 | 19 | -5 | 0.487 |
| weak vote | licensed | 109 | 26 | 9 | +17 | 0.006 |
| weak vote | NOT licensed | 40 | 9 | 2 | +7 | 0.065 |
| ragged | licensed | 20 | 4 | 6 | -2 | 0.754 |
| **all buckets** | **licensed** | 167 | 39 | 26 | **+13** | 0.136 |
| **all buckets** | **NOT licensed** | 139 | 33 | 43 | **-10** | 0.302 |

### A4: CVS accuracy (1820 scored; 208/411 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1025/1820 (56.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1033/1820 (56.8%) | 65 | 57 | +8 | 0.526 |
| ESV v3 (strict SOUND) | 1028/1820 (56.5%) | 72 | 69 | +3 | 0.866 |
| Judge-select | 1105/1820 (60.7%) | 135 | 55 | +80 | 0.000 |
| CVS (licensed selection) | 1104/1820 (60.7%) | 96 | 17 | +79 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 109 | 38 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 116 | 40 | 0.000 |
| CVS vs Judge-select | 38 | 39 | 1.000 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 480/552 (87.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 489/552 (88.6%) | 13 | 4 | +9 | 0.049 |
| ESV v3 (strict SOUND) | 480/552 (87.0%) | 16 | 16 | +0 | 1.000 |
| Judge-select | 504/552 (91.3%) | 30 | 6 | +24 | 0.000 |
| CVS (licensed selection) | 507/552 (91.8%) | 28 | 1 | +27 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 21 | 3 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 33 | 6 | 0.000 |
| CVS vs Judge-select | 5 | 2 | 0.453 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 135/532 (25.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 123/532 (23.1%) | 23 | 35 | -12 | 0.148 |
| ESV v3 (strict SOUND) | 130/532 (24.4%) | 24 | 29 | -5 | 0.583 |
| Judge-select | 139/532 (26.1%) | 40 | 36 | +4 | 0.731 |
| CVS (licensed selection) | 140/532 (26.3%) | 11 | 6 | +5 | 0.332 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 38 | 21 | 0.036 |
| CVS vs ESV v3 (strict SOUND) | 32 | 22 | 0.220 |
| CVS vs Judge-select | 30 | 29 | 1.000 |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 410/736 (55.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 421/736 (57.2%) | 29 | 18 | +11 | 0.144 |
| ESV v3 (strict SOUND) | 418/736 (56.8%) | 32 | 24 | +8 | 0.350 |
| Judge-select | 462/736 (62.8%) | 65 | 13 | +52 | 0.000 |
| CVS (licensed selection) | 457/736 (62.1%) | 57 | 10 | +47 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 50 | 14 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 51 | 12 | 0.000 |
| CVS vs Judge-select | 3 | 8 | 0.227 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 82 | 320 | 0/82 (0.0%) | 0/320 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 1 | 0 | 0/1 (0.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 113 | 72 | 110/113 (97.3%) | 67/72 (93.1%) | 1.0 |
| gsm8k | SOUND, flagged | 5 | 1 | 0/5 (0.0%) | 0/1 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 218 | 1517 | 0/218 (0.0%) | 0/1517 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 61 | 229 | 58/61 (95.1%) | 202/229 (88.2%) | 1.1 |
| jeebench | SOUND, flagged | 1 | 10 | 0/1 (0.0%) | 0/10 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 152 | 1254 | 0/152 (0.0%) | 1/1254 (0.1%) | 0.0 |
| math500 | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 153 | 271 | 138/153 (90.2%) | 207/271 (76.4%) | 1.2 |
| math500 | SOUND, flagged | 2 | 9 | 0/2 (0.0%) | 0/9 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 452 | 3091 | 0/452 (0.0%) | 1/3091 (0.0%) | 0.0 |
| pooled | FLAWED, step or fact | 0 | 4 | - | 0/4 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 2 | 0/1 (0.0%) | 0/2 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 327 | 572 | 306/327 (93.6%) | 476/572 (83.2%) | 1.1 |
| pooled | SOUND, flagged | 8 | 20 | 0/8 (0.0%) | 0/20 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 82 | 320 | 62/82 (75.6%) | 24/320 (7.5%) | 10.1 |
| gsm8k | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 1 | 0 | 1/1 (100.0%) | - | n/a |
| gsm8k | SOUND, 0 flags | 113 | 72 | 108/113 (95.6%) | 17/72 (23.6%) | 4.0 |
| gsm8k | SOUND, flagged | 5 | 1 | 5/5 (100.0%) | 1/1 (100.0%) | 1.0 |
| jeebench | FLAWED, step + fact | 218 | 1517 | 71/218 (32.6%) | 279/1517 (18.4%) | 1.8 |
| jeebench | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 61 | 229 | 45/61 (73.8%) | 127/229 (55.5%) | 1.3 |
| jeebench | SOUND, flagged | 1 | 10 | 1/1 (100.0%) | 3/10 (30.0%) | 3.3 |
| math500 | FLAWED, step + fact | 152 | 1254 | 102/152 (67.1%) | 102/1254 (8.1%) | 8.2 |
| math500 | FLAWED, step or fact | 0 | 1 | - | 1/1 (100.0%) | n/a |
| math500 | SOUND, 0 flags | 153 | 271 | 136/153 (88.9%) | 93/271 (34.3%) | 2.6 |
| math500 | SOUND, flagged | 2 | 9 | 2/2 (100.0%) | 3/9 (33.3%) | 3.0 |
| pooled | FLAWED, step + fact | 452 | 3091 | 235/452 (52.0%) | 405/3091 (13.1%) | 4.0 |
| pooled | FLAWED, step or fact | 0 | 4 | - | 1/4 (25.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 2 | 1/1 (100.0%) | 0/2 (0.0%) | inf |
| pooled | SOUND, 0 flags | 327 | 572 | 289/327 (88.4%) | 237/572 (41.4%) | 2.1 |
| pooled | SOUND, flagged | 8 | 20 | 8/8 (100.0%) | 7/20 (35.0%) | 2.9 |
