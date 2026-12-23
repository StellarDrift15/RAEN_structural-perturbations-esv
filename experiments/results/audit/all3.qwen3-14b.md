# Eq. (2) audit (checker `qwen3-14b`, k = 4, bar conditioned on split)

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
| gsm8k | dev | 53 | 134 | 9.7 | 11.1 | 12.9 |  | 10 |
| gsm8k | test | 148 | 260 | 13.0 | 14.1 | 18.9 |  | 13 |
| gsm8k | all | 201 | 394 | 11.6 | 12.9 | 16.3 | [10.7, 29.1] | 23 |
| jeebench | dev | 83 | 562 | 3.3 | 3.9 | 7.2 |  | 48 |
| jeebench | test | 197 | 1198 | 7.0 | 7.2 | 9.8 |  | 76 |
| jeebench | all | 280 | 1760 | 5.6 | 6.1 | 8.8 | [7.1, 10.9] | 124 |
| math500 | dev | 74 | 356 | 6.0 | 8.3 | 27.1 |  | 11 |
| math500 | test | 233 | 1179 | 8.5 | 12.4 | 24.2 |  | 42 |
| math500 | all | 307 | 1535 | 7.8 | 11.2 | 24.8 | [19.1, 34.1] | 53 |
| pooled (diagnostic only) | dev | 210 | 1052 | 6.3 | 8.0 | 11.9 |  | 69 |
| pooled (diagnostic only) | test | 578 | 2637 | 9.4 | 11.7 | 16.2 |  | 131 |
| pooled (diagnostic only) | all | 788 | 3689 | 8.3 | 10.5 | 14.7 | [12.7, 17.4] | 200 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 23 | 13 | 2 | +11 | 0.007 |
| strong vote | NOT licensed | 22 | 13 | 6 | +7 | 0.167 |
| moderate vote | licensed | 135 | 87 | 9 | +78 | 0.000 |
| weak vote | licensed | 144 | 106 | 1 | +105 | 0.000 |
| ragged | licensed | 20 | 11 | 3 | +8 | 0.057 |
| **all buckets** | **licensed** | 322 | 217 | 15 | **+202** | 0.000 |
| **all buckets** | **NOT licensed** | 22 | 13 | 6 | **+7** | 0.167 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 11 | 6 | 1 | +5 | 0.125 |
| strong vote | NOT licensed | 23 | 12 | 7 | +5 | 0.359 |
| moderate vote | licensed | 77 | 47 | 9 | +38 | 0.000 |
| weak vote | licensed | 112 | 59 | 5 | +54 | 0.000 |
| ragged | licensed | 7 | 6 | 0 | +6 | 0.031 |
| **all buckets** | **licensed** | 207 | 118 | 15 | **+103** | 0.000 |
| **all buckets** | **NOT licensed** | 23 | 12 | 7 | **+5** | 0.359 |

### A4: CVS accuracy (2540 scored; 322/344 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1530/2540 (60.2%) | 130 | 22 | +108 | 0.000 |
| Judge-select | 1631/2540 (64.2%) | 230 | 21 | +209 | 0.000 |
| CVS (licensed selection) | 1624/2540 (63.9%) | 217 | 15 | +202 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 227 | 32 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 120 | 26 | 0.000 |
| CVS vs Judge-select | 6 | 13 | 0.167 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 719/792 (90.8%) | 41 | 5 | +36 | 0.000 |
| Judge-select | 730/792 (92.2%) | 50 | 3 | +47 | 0.000 |
| CVS (licensed selection) | 727/792 (91.8%) | 44 | 0 | +44 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 36 | 3 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 15 | 7 | 0.134 |
| CVS vs Judge-select | 3 | 6 | 0.508 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 207/772 (26.8%) | 30 | 8 | +22 | 0.000 |
| Judge-select | 255/772 (33.0%) | 82 | 12 | +70 | 0.000 |
| CVS (licensed selection) | 255/772 (33.0%) | 82 | 12 | +70 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 102 | 17 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 57 | 9 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 604/976 (61.9%) | 59 | 9 | +50 | 0.000 |
| Judge-select | 646/976 (66.2%) | 98 | 6 | +92 | 0.000 |
| CVS (licensed selection) | 642/976 (65.8%) | 91 | 3 | +88 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 89 | 12 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 48 | 10 | 0.000 |
| CVS vs Judge-select | 3 | 7 | 0.344 |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 23 | 13 | 2 | +11 | 0.007 |
| strong vote | NOT licensed | 22 | 13 | 6 | +7 | 0.167 |
| moderate vote | licensed | 135 | 87 | 9 | +78 | 0.000 |
| weak vote | licensed | 144 | 106 | 1 | +105 | 0.000 |
| ragged | licensed | 20 | 11 | 3 | +8 | 0.057 |
| **all buckets** | **licensed** | 322 | 217 | 15 | **+202** | 0.000 |
| **all buckets** | **NOT licensed** | 22 | 13 | 6 | **+7** | 0.167 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 11 | 6 | 1 | +5 | 0.125 |
| strong vote | NOT licensed | 23 | 12 | 7 | +5 | 0.359 |
| moderate vote | licensed | 77 | 47 | 9 | +38 | 0.000 |
| weak vote | licensed | 112 | 59 | 5 | +54 | 0.000 |
| ragged | licensed | 7 | 6 | 0 | +6 | 0.031 |
| **all buckets** | **licensed** | 207 | 118 | 15 | **+103** | 0.000 |
| **all buckets** | **NOT licensed** | 23 | 12 | 7 | **+5** | 0.359 |

### A4: CVS accuracy (2540 scored; 322/344 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1530/2540 (60.2%) | 130 | 22 | +108 | 0.000 |
| Judge-select | 1631/2540 (64.2%) | 230 | 21 | +209 | 0.000 |
| CVS (licensed selection) | 1624/2540 (63.9%) | 217 | 15 | +202 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 227 | 32 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 120 | 26 | 0.000 |
| CVS vs Judge-select | 6 | 13 | 0.167 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 719/792 (90.8%) | 41 | 5 | +36 | 0.000 |
| Judge-select | 730/792 (92.2%) | 50 | 3 | +47 | 0.000 |
| CVS (licensed selection) | 727/792 (91.8%) | 44 | 0 | +44 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 36 | 3 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 15 | 7 | 0.134 |
| CVS vs Judge-select | 3 | 6 | 0.508 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 207/772 (26.8%) | 30 | 8 | +22 | 0.000 |
| Judge-select | 255/772 (33.0%) | 82 | 12 | +70 | 0.000 |
| CVS (licensed selection) | 255/772 (33.0%) | 82 | 12 | +70 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 102 | 17 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 57 | 9 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 604/976 (61.9%) | 59 | 9 | +50 | 0.000 |
| Judge-select | 646/976 (66.2%) | 98 | 6 | +92 | 0.000 |
| CVS (licensed selection) | 642/976 (65.8%) | 91 | 3 | +88 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 89 | 12 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 48 | 10 | 0.000 |
| CVS vs Judge-select | 3 | 7 | 0.344 |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 15 | 9 | 2 | +7 | 0.065 |
| strong vote | NOT licensed | 17 | 11 | 4 | +7 | 0.118 |
| moderate vote | licensed | 94 | 61 | 8 | +53 | 0.000 |
| weak vote | licensed | 107 | 82 | 1 | +81 | 0.000 |
| ragged | licensed | 10 | 5 | 2 | +3 | 0.453 |
| ragged | NOT licensed | 3 | 3 | 0 | +3 | 0.250 |
| **all buckets** | **licensed** | 226 | 157 | 13 | **+144** | 0.000 |
| **all buckets** | **NOT licensed** | 20 | 14 | 4 | **+10** | 0.031 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 8 | 4 | 1 | +3 | 0.375 |
| strong vote | NOT licensed | 19 | 11 | 5 | +6 | 0.210 |
| moderate vote | licensed | 53 | 35 | 6 | +29 | 0.000 |
| weak vote | licensed | 83 | 48 | 4 | +44 | 0.000 |
| ragged | licensed | 4 | 3 | 0 | +3 | 0.250 |
| ragged | NOT licensed | 1 | 1 | 0 | +1 | 1.000 |
| **all buckets** | **licensed** | 148 | 90 | 11 | **+79** | 0.000 |
| **all buckets** | **NOT licensed** | 20 | 12 | 5 | **+7** | 0.143 |

### A4: CVS accuracy (1820 scored; 226/246 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1025/1820 (56.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1033/1820 (56.8%) | 65 | 57 | +8 | 0.526 |
| ESV v3 (strict SOUND) | 1111/1820 (61.0%) | 102 | 16 | +86 | 0.000 |
| Judge-select | 1179/1820 (64.8%) | 171 | 17 | +154 | 0.000 |
| CVS (licensed selection) | 1169/1820 (64.2%) | 157 | 13 | +144 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 164 | 28 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 82 | 24 | 0.000 |
| CVS vs Judge-select | 4 | 14 | 0.031 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 480/552 (87.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 489/552 (88.6%) | 13 | 4 | +9 | 0.049 |
| ESV v3 (strict SOUND) | 506/552 (91.7%) | 31 | 5 | +26 | 0.000 |
| Judge-select | 513/552 (92.9%) | 36 | 3 | +33 | 0.000 |
| CVS (licensed selection) | 511/552 (92.6%) | 31 | 0 | +31 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 25 | 3 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 11 | 6 | 0.332 |
| CVS vs Judge-select | 3 | 5 | 0.727 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 135/532 (25.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 123/532 (23.1%) | 23 | 35 | -12 | 0.148 |
| ESV v3 (strict SOUND) | 154/532 (28.9%) | 25 | 6 | +19 | 0.001 |
| Judge-select | 185/532 (34.8%) | 60 | 10 | +50 | 0.000 |
| CVS (licensed selection) | 185/532 (34.8%) | 60 | 10 | +50 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 76 | 14 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 38 | 7 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 410/736 (55.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 421/736 (57.2%) | 29 | 18 | +11 | 0.144 |
| ESV v3 (strict SOUND) | 451/736 (61.3%) | 46 | 5 | +41 | 0.000 |
| Judge-select | 481/736 (65.4%) | 75 | 4 | +71 | 0.000 |
| CVS (licensed selection) | 473/736 (64.3%) | 66 | 3 | +63 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 63 | 11 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 33 | 11 | 0.001 |
| CVS vs Judge-select | 1 | 9 | 0.021 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 27 | 361 | 0/27 (0.0%) | 0/361 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 167 | 26 | 164/167 (98.2%) | 25/26 (96.2%) | 1.0 |
| gsm8k | SOUND, flagged | 5 | 3 | 0/5 (0.0%) | 0/3 (0.0%) | n/a |
| gsm8k | unreadable | 1 | 3 | 0/1 (0.0%) | 0/3 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 190 | 1656 | 0/190 (0.0%) | 0/1656 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 82 | 88 | 82/82 (100.0%) | 85/88 (96.6%) | 1.0 |
| jeebench | SOUND, flagged | 8 | 13 | 0/8 (0.0%) | 0/13 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 102 | 1402 | 1/102 (1.0%) | 0/1402 (0.0%) | inf |
| math500 | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 195 | 119 | 189/195 (96.9%) | 85/119 (71.4%) | 1.4 |
| math500 | SOUND, flagged | 10 | 13 | 0/10 (0.0%) | 0/13 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 319 | 3419 | 1/319 (0.3%) | 0/3419 (0.0%) | inf |
| pooled | FLAWED, step or fact | 0 | 4 | - | 0/4 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 444 | 233 | 435/444 (98.0%) | 195/233 (83.7%) | 1.2 |
| pooled | SOUND, flagged | 23 | 29 | 0/23 (0.0%) | 0/29 (0.0%) | n/a |
| pooled | unreadable | 1 | 3 | 0/1 (0.0%) | 0/3 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 27 | 361 | 20/27 (74.1%) | 11/361 (3.0%) | 24.3 |
| gsm8k | FLAWED, unlocalised | 1 | 1 | 1/1 (100.0%) | 0/1 (0.0%) | inf |
| gsm8k | SOUND, 0 flags | 167 | 26 | 165/167 (98.8%) | 11/26 (42.3%) | 2.3 |
| gsm8k | SOUND, flagged | 5 | 3 | 5/5 (100.0%) | 1/3 (33.3%) | 3.0 |
| gsm8k | unreadable | 1 | 3 | 0/1 (0.0%) | 0/3 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 190 | 1656 | 89/190 (46.8%) | 92/1656 (5.6%) | 8.4 |
| jeebench | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 82 | 88 | 78/82 (95.1%) | 28/88 (31.8%) | 3.0 |
| jeebench | SOUND, flagged | 8 | 13 | 7/8 (87.5%) | 4/13 (30.8%) | 2.8 |
| math500 | FLAWED, step + fact | 102 | 1402 | 72/102 (70.6%) | 18/1402 (1.3%) | 55.0 |
| math500 | FLAWED, step or fact | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 195 | 119 | 181/195 (92.8%) | 31/119 (26.1%) | 3.6 |
| math500 | SOUND, flagged | 10 | 13 | 10/10 (100.0%) | 4/13 (30.8%) | 3.2 |
| pooled | FLAWED, step + fact | 319 | 3419 | 181/319 (56.7%) | 121/3419 (3.5%) | 16.0 |
| pooled | FLAWED, step or fact | 0 | 4 | - | 0/4 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 1 | 1 | 1/1 (100.0%) | 0/1 (0.0%) | inf |
| pooled | SOUND, 0 flags | 444 | 233 | 424/444 (95.5%) | 70/233 (30.0%) | 3.2 |
| pooled | SOUND, flagged | 23 | 29 | 22/23 (95.7%) | 9/29 (31.0%) | 3.1 |
| pooled | unreadable | 1 | 3 | 0/1 (0.0%) | 0/3 (0.0%) | n/a |
