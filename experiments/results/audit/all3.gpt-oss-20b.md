# Eq. (2) audit (checker `gpt-oss-20b`, k = 4, bar conditioned on split)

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
| gsm8k | dev | 53 | 134 | 16.3 | 15.9 | 13.8 |  | 9 |
| gsm8k | test | 148 | 260 | 28.5 | 27.0 | 24.4 |  | 10 |
| gsm8k | all | 201 | 394 | 22.9 | 21.8 | 19.4 | [11.9, 40.4] | 19 |
| jeebench | dev | 83 | 562 | 9.8 | 10.2 | 28.1 |  | 13 |
| jeebench | test | 197 | 1198 | 20.1 | 21.5 | 125.1 |  | 7 |
| jeebench | all | 280 | 1760 | 16.6 | 17.5 | 62.2 | [42.4, 111.2] | 20 |
| math500 | dev | 74 | 356 | 12.2 | 24.6 | 43.3 |  | 7 |
| math500 | test | 233 | 1179 | 19.4 | 33.0 | 38.8 |  | 27 |
| math500 | all | 307 | 1535 | 17.1 | 30.6 | 39.7 | [27.4, 64.4] | 34 |
| pooled (diagnostic only) | dev | 210 | 1052 | 14.8 | 20.2 | 28.7 |  | 29 |
| pooled (diagnostic only) | test | 578 | 2637 | 23.3 | 31.7 | 50.8 |  | 44 |
| pooled (diagnostic only) | all | 788 | 3689 | 20.4 | 27.7 | 42.1 | [32.5, 57.4] | 73 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 24 | 20 | 4 | +16 | 0.002 |
| strong vote | NOT licensed | 10 | 6 | 3 | +3 | 0.508 |
| moderate vote | licensed | 102 | 92 | 3 | +89 | 0.000 |
| weak vote | licensed | 131 | 110 | 3 | +107 | 0.000 |
| ragged | licensed | 11 | 9 | 0 | +9 | 0.004 |
| **all buckets** | **licensed** | 268 | 231 | 10 | **+221** | 0.000 |
| **all buckets** | **NOT licensed** | 10 | 6 | 3 | **+3** | 0.508 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 13 | 11 | 2 | +9 | 0.022 |
| strong vote | NOT licensed | 10 | 5 | 4 | +1 | 1.000 |
| moderate vote | licensed | 64 | 52 | 2 | +50 | 0.000 |
| weak vote | licensed | 75 | 64 | 1 | +63 | 0.000 |
| ragged | licensed | 3 | 3 | 0 | +3 | 0.250 |
| **all buckets** | **licensed** | 155 | 130 | 5 | **+125** | 0.000 |
| **all buckets** | **NOT licensed** | 10 | 5 | 4 | **+1** | 1.000 |

### A4: CVS accuracy (2540 scored; 268/278 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1548/2540 (60.9%) | 135 | 9 | +126 | 0.000 |
| Judge-select | 1646/2540 (64.8%) | 237 | 13 | +224 | 0.000 |
| CVS (licensed selection) | 1643/2540 (64.7%) | 231 | 10 | +221 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 240 | 26 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 113 | 18 | 0.000 |
| CVS vs Judge-select | 3 | 6 | 0.508 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 722/792 (91.2%) | 43 | 4 | +39 | 0.000 |
| Judge-select | 728/792 (91.9%) | 50 | 5 | +45 | 0.000 |
| CVS (licensed selection) | 725/792 (91.5%) | 44 | 2 | +42 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 35 | 4 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 12 | 9 | 0.664 |
| CVS vs Judge-select | 3 | 6 | 0.508 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 209/772 (27.1%) | 27 | 3 | +24 | 0.000 |
| Judge-select | 269/772 (34.8%) | 86 | 2 | +84 | 0.000 |
| CVS (licensed selection) | 269/772 (34.8%) | 86 | 2 | +84 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 114 | 15 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 63 | 3 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 617/976 (63.2%) | 65 | 2 | +63 | 0.000 |
| Judge-select | 649/976 (66.5%) | 101 | 6 | +95 | 0.000 |
| CVS (licensed selection) | 649/976 (66.5%) | 101 | 6 | +95 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 91 | 7 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 38 | 6 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 24 | 20 | 4 | +16 | 0.002 |
| strong vote | NOT licensed | 10 | 6 | 3 | +3 | 0.508 |
| moderate vote | licensed | 102 | 92 | 3 | +89 | 0.000 |
| weak vote | licensed | 131 | 110 | 3 | +107 | 0.000 |
| ragged | licensed | 11 | 9 | 0 | +9 | 0.004 |
| **all buckets** | **licensed** | 268 | 231 | 10 | **+221** | 0.000 |
| **all buckets** | **NOT licensed** | 10 | 6 | 3 | **+3** | 0.508 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 7 | 5 | 2 | +3 | 0.453 |
| strong vote | NOT licensed | 16 | 11 | 4 | +7 | 0.118 |
| moderate vote | licensed | 64 | 52 | 2 | +50 | 0.000 |
| weak vote | licensed | 75 | 64 | 1 | +63 | 0.000 |
| ragged | licensed | 3 | 3 | 0 | +3 | 0.250 |
| **all buckets** | **licensed** | 149 | 124 | 5 | **+119** | 0.000 |
| **all buckets** | **NOT licensed** | 16 | 11 | 4 | **+7** | 0.118 |

### A4: CVS accuracy (2540 scored; 268/278 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1422/2540 (56.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1429/2540 (56.3%) | 85 | 78 | +7 | 0.639 |
| ESV v3 (strict SOUND) | 1548/2540 (60.9%) | 135 | 9 | +126 | 0.000 |
| Judge-select | 1646/2540 (64.8%) | 237 | 13 | +224 | 0.000 |
| CVS (licensed selection) | 1643/2540 (64.7%) | 231 | 10 | +221 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 240 | 26 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 113 | 18 | 0.000 |
| CVS vs Judge-select | 3 | 6 | 0.508 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 683/792 (86.2%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 694/792 (87.6%) | 17 | 6 | +11 | 0.035 |
| ESV v3 (strict SOUND) | 722/792 (91.2%) | 43 | 4 | +39 | 0.000 |
| Judge-select | 728/792 (91.9%) | 50 | 5 | +45 | 0.000 |
| CVS (licensed selection) | 725/792 (91.5%) | 44 | 2 | +42 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 35 | 4 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 12 | 9 | 0.664 |
| CVS vs Judge-select | 3 | 6 | 0.508 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 209/772 (27.1%) | 27 | 3 | +24 | 0.000 |
| Judge-select | 269/772 (34.8%) | 86 | 2 | +84 | 0.000 |
| CVS (licensed selection) | 269/772 (34.8%) | 86 | 2 | +84 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 114 | 15 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 63 | 3 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 617/976 (63.2%) | 65 | 2 | +63 | 0.000 |
| Judge-select | 649/976 (66.5%) | 101 | 6 | +95 | 0.000 |
| CVS (licensed selection) | 649/976 (66.5%) | 101 | 6 | +95 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 91 | 7 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 38 | 6 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 7 | 7 | 0 | +7 | 0.016 |
| strong vote | NOT licensed | 17 | 11 | 6 | +5 | 0.332 |
| moderate vote | licensed | 70 | 64 | 1 | +63 | 0.000 |
| weak vote | licensed | 103 | 89 | 2 | +87 | 0.000 |
| ragged | licensed | 5 | 4 | 0 | +4 | 0.125 |
| ragged | NOT licensed | 2 | 2 | 0 | +2 | 0.500 |
| **all buckets** | **licensed** | 185 | 164 | 3 | **+161** | 0.000 |
| **all buckets** | **NOT licensed** | 19 | 13 | 6 | **+7** | 0.167 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 4 | 3 | 1 | +2 | 0.625 |
| strong vote | NOT licensed | 13 | 9 | 4 | +5 | 0.267 |
| moderate vote | licensed | 48 | 39 | 1 | +38 | 0.000 |
| weak vote | licensed | 62 | 55 | 0 | +55 | 0.000 |
| ragged | licensed | 2 | 2 | 0 | +2 | 0.500 |
| **all buckets** | **licensed** | 116 | 99 | 2 | **+97** | 0.000 |
| **all buckets** | **NOT licensed** | 13 | 9 | 4 | **+5** | 0.267 |

### A4: CVS accuracy (1820 scored; 185/204 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1025/1820 (56.3%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1033/1820 (56.8%) | 65 | 57 | +8 | 0.526 |
| ESV v3 (strict SOUND) | 1127/1820 (61.9%) | 108 | 6 | +102 | 0.000 |
| Judge-select | 1193/1820 (65.5%) | 177 | 9 | +168 | 0.000 |
| CVS (licensed selection) | 1186/1820 (65.2%) | 164 | 3 | +161 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 170 | 17 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 76 | 17 | 0.000 |
| CVS vs Judge-select | 6 | 13 | 0.167 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 480/552 (87.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 489/552 (88.6%) | 13 | 4 | +9 | 0.049 |
| ESV v3 (strict SOUND) | 509/552 (92.2%) | 32 | 3 | +29 | 0.000 |
| Judge-select | 513/552 (92.9%) | 37 | 4 | +33 | 0.000 |
| CVS (licensed selection) | 511/552 (92.6%) | 32 | 1 | +31 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 24 | 2 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 8 | 6 | 0.791 |
| CVS vs Judge-select | 3 | 5 | 0.727 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 135/532 (25.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 123/532 (23.1%) | 23 | 35 | -12 | 0.148 |
| ESV v3 (strict SOUND) | 157/532 (29.5%) | 24 | 2 | +22 | 0.000 |
| Judge-select | 196/532 (36.8%) | 62 | 1 | +61 | 0.000 |
| CVS (licensed selection) | 196/532 (36.8%) | 62 | 1 | +61 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 84 | 11 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 42 | 3 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 410/736 (55.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 421/736 (57.2%) | 29 | 18 | +11 | 0.144 |
| ESV v3 (strict SOUND) | 461/736 (62.6%) | 52 | 1 | +51 | 0.000 |
| Judge-select | 484/736 (65.8%) | 78 | 4 | +74 | 0.000 |
| CVS (licensed selection) | 479/736 (65.1%) | 70 | 1 | +69 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 62 | 4 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 26 | 8 | 0.003 |
| CVS vs Judge-select | 3 | 8 | 0.227 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 26 | 372 | 0/26 (0.0%) | 0/372 (0.0%) | n/a |
| gsm8k | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 167 | 15 | 167/167 (100.0%) | 15/15 (100.0%) | 1.0 |
| gsm8k | SOUND, flagged | 8 | 0 | 0/8 (0.0%) | - | n/a |
| gsm8k | unreadable | 0 | 3 | - | 0/3 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 197 | 1705 | 0/197 (0.0%) | 0/1705 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 1 | 16 | 0/1 (0.0%) | 0/16 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 4 | - | 0/4 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 76 | 30 | 75/76 (98.7%) | 27/30 (90.0%) | 1.1 |
| jeebench | SOUND, flagged | 6 | 1 | 0/6 (0.0%) | 0/1 (0.0%) | n/a |
| jeebench | unreadable | 0 | 4 | - | 0/4 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 102 | 1474 | 1/102 (1.0%) | 0/1474 (0.0%) | inf |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 197 | 58 | 195/197 (99.0%) | 32/58 (55.2%) | 1.8 |
| math500 | SOUND, flagged | 8 | 2 | 0/8 (0.0%) | 0/2 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 325 | 3551 | 1/325 (0.3%) | 0/3551 (0.0%) | inf |
| pooled | FLAWED, step or fact | 1 | 19 | 0/1 (0.0%) | 0/19 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 0 | 6 | - | 0/6 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 440 | 103 | 437/440 (99.3%) | 74/103 (71.8%) | 1.4 |
| pooled | SOUND, flagged | 22 | 3 | 0/22 (0.0%) | 0/3 (0.0%) | n/a |
| pooled | unreadable | 0 | 7 | - | 0/7 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 26 | 372 | 17/26 (65.4%) | 7/372 (1.9%) | 34.7 |
| gsm8k | FLAWED, step or fact | 0 | 3 | - | 0/3 (0.0%) | n/a |
| gsm8k | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 167 | 15 | 163/167 (97.6%) | 12/15 (80.0%) | 1.2 |
| gsm8k | SOUND, flagged | 8 | 0 | 8/8 (100.0%) | - | n/a |
| gsm8k | unreadable | 0 | 3 | - | 0/3 (0.0%) | n/a |
| jeebench | FLAWED, step + fact | 197 | 1705 | 121/197 (61.4%) | 14/1705 (0.8%) | 74.8 |
| jeebench | FLAWED, step or fact | 1 | 16 | 0/1 (0.0%) | 0/16 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 4 | - | 0/4 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 76 | 30 | 71/76 (93.4%) | 6/30 (20.0%) | 4.7 |
| jeebench | SOUND, flagged | 6 | 1 | 6/6 (100.0%) | 0/1 (0.0%) | inf |
| jeebench | unreadable | 0 | 4 | - | 0/4 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 102 | 1474 | 72/102 (70.6%) | 15/1474 (1.0%) | 69.4 |
| math500 | FLAWED, unlocalised | 0 | 1 | - | 0/1 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 197 | 58 | 190/197 (96.4%) | 18/58 (31.0%) | 3.1 |
| math500 | SOUND, flagged | 8 | 2 | 8/8 (100.0%) | 1/2 (50.0%) | 2.0 |
| pooled | FLAWED, step + fact | 325 | 3551 | 210/325 (64.6%) | 36/3551 (1.0%) | 63.7 |
| pooled | FLAWED, step or fact | 1 | 19 | 0/1 (0.0%) | 0/19 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 0 | 6 | - | 0/6 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 440 | 103 | 424/440 (96.4%) | 36/103 (35.0%) | 2.8 |
| pooled | SOUND, flagged | 22 | 3 | 22/22 (100.0%) | 1/3 (33.3%) | 3.0 |
| pooled | unreadable | 0 | 7 | - | 0/7 (0.0%) | n/a |
