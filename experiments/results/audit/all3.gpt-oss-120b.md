# Eq. (2) audit (checker `gpt-oss-120b`, k = 4, bar conditioned on split)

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

Solvers: gemma-3-4b-it, mistral-nemo, qwen-2.5-7b-instruct. Instances: 1188.

### Corpus

| vote split | bucket | dev (<60) | test (>=60) | total |
|---|---|---|---|---|
| 3-1 | strong vote | 36 | 130 | 166 |
| 2-1-1 | moderate vote | 29 | 53 | 82 |
| 2-2 | weak vote | 9 | 25 | 34 |
| 1-1-1-1 | weak vote | 15 | 18 | 33 |

Gate closed (unanimous, no call): 873. Gate open: 315.

### The bar, fitted three ways

**Conditioned on the split pattern** (Table 9 convention):

| vote split | bucket | bar (dev fit) | bar (test fit) | bar (all fit) | majority right | challengers right |
|---|---|---|---|---|---|---|
| 3-1 | strong vote | 59.5 | 41.3 | 44.1 | 131/166 | 13/166 |
| 2-1-1 | moderate vote | 5.1 | 6.4 | 5.9 | 45/82 | 28/164 |
| 2-2 | weak vote | 0.1 | 0.4 | 0.3 | 10/34 | 20/34 |
| 1-1-1-1 | weak vote | 1.5 | 0.6 | 0.7 | 3/33 | 12/99 |

**Conditioned on vote count alone** (Fig. 2 convention):

| to lift... | bar (dev fit) | bar (test fit) | bar (all fit) |
|---|---|---|---|
| 1-vote over a 3-vote majority | 32.4 | 24.8 | 27.1 |
| 2-vote over a 3-vote majority | 3.4 | 3.9 | 3.7 |
| 1-vote over a 2-vote majority | 9.7 | 6.4 | 7.2 |

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| gsm8k | dev | 67 | 170 | 22.8 | 22.8 | 23.9 |  | 7 |
| gsm8k | test | 195 | 346 | 29.8 | 29.8 | 27.2 |  | 12 |
| gsm8k | all | 262 | 516 | 27.3 | 27.3 | 25.9 | [15.8, 59.4] | 19 |
| jeebench | dev | 83 | 562 | 24.4 | 30.5 | 144.4 |  | 3 |
| jeebench | test | 197 | 1198 | 79.1 | 77.5 | 900.0 |  | 1 |
| jeebench | all | 280 | 1760 | 48.9 | 54.2 | 333.1 | [163.4, 1369.0] | 4 |
| math500 | dev | 74 | 356 | 11.8 | 25.3 | 50.5 |  | 6 |
| math500 | test | 233 | 1179 | 14.7 | 29.5 | 66.4 |  | 16 |
| math500 | all | 307 | 1535 | 13.9 | 28.4 | 62.0 | [40.2, 113.0] | 22 |
| pooled (diagnostic only) | dev | 224 | 1088 | 19.4 | 30.8 | 58.6 |  | 16 |
| pooled (diagnostic only) | test | 625 | 2723 | 24.8 | 41.2 | 81.4 |  | 29 |
| pooled (diagnostic only) | all | 849 | 3811 | 23.2 | 37.9 | 73.3 | [52.2, 116.4] | 45 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 26 | 24 | 2 | +22 | 0.000 |
| strong vote | NOT licensed | 18 | 12 | 4 | +8 | 0.077 |
| moderate vote | licensed | 105 | 98 | 0 | +98 | 0.000 |
| weak vote | licensed | 132 | 124 | 1 | +123 | 0.000 |
| ragged | licensed | 9 | 9 | 0 | +9 | 0.004 |
| **all buckets** | **licensed** | 272 | 255 | 3 | **+252** | 0.000 |
| **all buckets** | **NOT licensed** | 18 | 12 | 4 | **+8** | 0.077 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 8 | 7 | 1 | +6 | 0.070 |
| strong vote | NOT licensed | 22 | 15 | 5 | +10 | 0.041 |
| moderate vote | licensed | 67 | 60 | 0 | +60 | 0.000 |
| weak vote | licensed | 72 | 65 | 1 | +64 | 0.000 |
| ragged | licensed | 3 | 3 | 0 | +3 | 0.250 |
| **all buckets** | **licensed** | 150 | 135 | 2 | **+133** | 0.000 |
| **all buckets** | **NOT licensed** | 22 | 15 | 5 | **+10** | 0.041 |

### A4: CVS accuracy (2936 scored; 272/290 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1779/2936 (60.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1784/2936 (60.8%) | 85 | 80 | +5 | 0.756 |
| ESV v3 (strict SOUND) | 1922/2936 (65.5%) | 150 | 7 | +143 | 0.000 |
| Judge-select | 2039/2936 (69.4%) | 267 | 7 | +260 | 0.000 |
| CVS (licensed selection) | 2031/2936 (69.2%) | 255 | 3 | +252 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 263 | 16 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 123 | 14 | 0.000 |
| CVS vs Judge-select | 4 | 12 | 0.077 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1040/1188 (87.5%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1049/1188 (88.3%) | 17 | 8 | +9 | 0.108 |
| ESV v3 (strict SOUND) | 1095/1188 (92.2%) | 61 | 6 | +55 | 0.000 |
| Judge-select | 1104/1188 (92.9%) | 69 | 5 | +64 | 0.000 |
| CVS (licensed selection) | 1096/1188 (92.3%) | 57 | 1 | +56 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 50 | 3 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 11 | 10 | 1.000 |
| CVS vs Judge-select | 4 | 12 | 0.077 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 212/772 (27.5%) | 28 | 1 | +27 | 0.000 |
| Judge-select | 283/772 (36.7%) | 98 | 0 | +98 | 0.000 |
| CVS (licensed selection) | 283/772 (36.7%) | 98 | 0 | +98 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 120 | 7 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 73 | 2 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 615/976 (63.0%) | 61 | 0 | +61 | 0.000 |
| Judge-select | 652/976 (66.8%) | 100 | 2 | +98 | 0.000 |
| CVS (licensed selection) | 652/976 (66.8%) | 100 | 2 | +98 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 93 | 6 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 39 | 2 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 26 | 24 | 2 | +22 | 0.000 |
| strong vote | NOT licensed | 18 | 12 | 4 | +8 | 0.077 |
| moderate vote | licensed | 105 | 98 | 0 | +98 | 0.000 |
| weak vote | licensed | 132 | 124 | 1 | +123 | 0.000 |
| ragged | licensed | 9 | 9 | 0 | +9 | 0.004 |
| **all buckets** | **licensed** | 272 | 255 | 3 | **+252** | 0.000 |
| **all buckets** | **NOT licensed** | 18 | 12 | 4 | **+8** | 0.077 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 8 | 7 | 1 | +6 | 0.070 |
| strong vote | NOT licensed | 22 | 15 | 5 | +10 | 0.041 |
| moderate vote | licensed | 67 | 60 | 0 | +60 | 0.000 |
| weak vote | licensed | 72 | 65 | 1 | +64 | 0.000 |
| ragged | licensed | 3 | 3 | 0 | +3 | 0.250 |
| **all buckets** | **licensed** | 150 | 135 | 2 | **+133** | 0.000 |
| **all buckets** | **NOT licensed** | 22 | 15 | 5 | **+10** | 0.041 |

### A4: CVS accuracy (2936 scored; 272/290 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1779/2936 (60.6%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1784/2936 (60.8%) | 85 | 80 | +5 | 0.756 |
| ESV v3 (strict SOUND) | 1922/2936 (65.5%) | 150 | 7 | +143 | 0.000 |
| Judge-select | 2039/2936 (69.4%) | 267 | 7 | +260 | 0.000 |
| CVS (licensed selection) | 2031/2936 (69.2%) | 255 | 3 | +252 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 263 | 16 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 123 | 14 | 0.000 |
| CVS vs Judge-select | 4 | 12 | 0.077 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1040/1188 (87.5%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1049/1188 (88.3%) | 17 | 8 | +9 | 0.108 |
| ESV v3 (strict SOUND) | 1095/1188 (92.2%) | 61 | 6 | +55 | 0.000 |
| Judge-select | 1104/1188 (92.9%) | 69 | 5 | +64 | 0.000 |
| CVS (licensed selection) | 1096/1188 (92.3%) | 57 | 1 | +56 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 50 | 3 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 11 | 10 | 1.000 |
| CVS vs Judge-select | 4 | 12 | 0.077 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 185/772 (24.0%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 170/772 (22.0%) | 32 | 47 | -15 | 0.115 |
| ESV v3 (strict SOUND) | 212/772 (27.5%) | 28 | 1 | +27 | 0.000 |
| Judge-select | 283/772 (36.7%) | 98 | 0 | +98 | 0.000 |
| CVS (licensed selection) | 283/772 (36.7%) | 98 | 0 | +98 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 120 | 7 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 73 | 2 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 554/976 (56.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 565/976 (57.9%) | 36 | 25 | +11 | 0.200 |
| ESV v3 (strict SOUND) | 615/976 (63.0%) | 61 | 0 | +61 | 0.000 |
| Judge-select | 652/976 (66.8%) | 100 | 2 | +98 | 0.000 |
| CVS (licensed selection) | 652/976 (66.8%) | 100 | 2 | +98 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 93 | 6 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 39 | 2 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 9 | 9 | 0 | +9 | 0.004 |
| strong vote | NOT licensed | 21 | 16 | 5 | +11 | 0.027 |
| moderate vote | licensed | 71 | 66 | 0 | +66 | 0.000 |
| weak vote | licensed | 101 | 94 | 1 | +93 | 0.000 |
| ragged | licensed | 3 | 3 | 0 | +3 | 0.250 |
| ragged | NOT licensed | 1 | 1 | 0 | +1 | 1.000 |
| **all buckets** | **licensed** | 184 | 172 | 1 | **+171** | 0.000 |
| **all buckets** | **NOT licensed** | 22 | 17 | 5 | **+12** | 0.017 |

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

| bucket | Eq. (2) says | overturns | fixes | breaks | net | McNemar p |
|---|---|---|---|---|---|---|
| strong vote | licensed | 4 | 3 | 1 | +2 | 0.625 |
| strong vote | NOT licensed | 18 | 13 | 5 | +8 | 0.096 |
| moderate vote | licensed | 48 | 43 | 0 | +43 | 0.000 |
| weak vote | licensed | 60 | 54 | 1 | +53 | 0.000 |
| ragged | licensed | 2 | 2 | 0 | +2 | 0.500 |
| **all buckets** | **licensed** | 114 | 102 | 2 | **+100** | 0.000 |
| **all buckets** | **NOT licensed** | 18 | 13 | 5 | **+8** | 0.096 |

### A4: CVS accuracy (2096 scored; 184/206 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 1272/2096 (60.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 1278/2096 (61.0%) | 65 | 59 | +6 | 0.654 |
| ESV v3 (strict SOUND) | 1380/2096 (65.8%) | 115 | 7 | +108 | 0.000 |
| Judge-select | 1455/2096 (69.4%) | 189 | 6 | +183 | 0.000 |
| CVS (licensed selection) | 1443/2096 (68.8%) | 172 | 1 | +171 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 178 | 13 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 78 | 15 | 0.000 |
| CVS vs Judge-select | 5 | 17 | 0.017 |

**gsm8k**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 727/828 (87.8%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 734/828 (88.6%) | 13 | 6 | +7 | 0.167 |
| ESV v3 (strict SOUND) | 766/828 (92.5%) | 45 | 6 | +39 | 0.000 |
| Judge-select | 771/828 (93.1%) | 49 | 5 | +44 | 0.000 |
| CVS (licensed selection) | 765/828 (92.4%) | 39 | 1 | +38 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 34 | 3 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 7 | 8 | 1.000 |
| CVS vs Judge-select | 4 | 10 | 0.180 |

**jeebench**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 135/532 (25.4%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 123/532 (23.1%) | 23 | 35 | -12 | 0.148 |
| ESV v3 (strict SOUND) | 156/532 (29.3%) | 22 | 1 | +21 | 0.000 |
| Judge-select | 199/532 (37.4%) | 64 | 0 | +64 | 0.000 |
| CVS (licensed selection) | 199/532 (37.4%) | 64 | 0 | +64 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 82 | 6 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 45 | 2 | 0.000 |
| CVS vs Judge-select | 0 | 0 | n/a |

**math500**

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | 410/736 (55.7%) | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | 421/736 (57.2%) | 29 | 18 | +11 | 0.144 |
| ESV v3 (strict SOUND) | 458/736 (62.2%) | 48 | 0 | +48 | 0.000 |
| Judge-select | 485/736 (65.9%) | 76 | 1 | +75 | 0.000 |
| CVS (licensed selection) | 479/736 (65.1%) | 69 | 0 | +69 | 0.000 |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 62 | 4 | 0.000 |
| CVS vs ESV v3 (strict SOUND) | 26 | 5 | 0.000 |
| CVS vs Judge-select | 1 | 7 | 0.070 |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 40 | 500 | 0/40 (0.0%) | 0/500 (0.0%) | n/a |
| gsm8k | SOUND, 0 flags | 222 | 16 | 222/222 (100.0%) | 16/16 (100.0%) | 1.0 |
| jeebench | FLAWED, step + fact | 210 | 1722 | 0/210 (0.0%) | 0/1722 (0.0%) | n/a |
| jeebench | FLAWED, step or fact | 0 | 10 | - | 0/10 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 70 | 9 | 69/70 (98.6%) | 8/9 (88.9%) | 1.1 |
| jeebench | unreadable | 0 | 17 | - | 0/17 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 117 | 1462 | 0/117 (0.0%) | 0/1462 (0.0%) | n/a |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 187 | 68 | 182/187 (97.3%) | 32/68 (47.1%) | 2.1 |
| math500 | SOUND, flagged | 2 | 0 | 0/2 (0.0%) | - | n/a |
| math500 | unreadable | 1 | 3 | 0/1 (0.0%) | 0/3 (0.0%) | n/a |
| pooled | FLAWED, step + fact | 367 | 3684 | 0/367 (0.0%) | 0/3684 (0.0%) | n/a |
| pooled | FLAWED, step or fact | 0 | 12 | - | 0/12 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 479 | 93 | 473/479 (98.7%) | 56/93 (60.2%) | 1.6 |
| pooled | SOUND, flagged | 2 | 0 | 0/2 (0.0%) | - | n/a |
| pooled | unreadable | 1 | 20 | 0/1 (0.0%) | 0/20 (0.0%) | n/a |

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

| corpus | evidence configuration | right cands | wrong cands | picked when right | picked when wrong | Lambda |
|---|---|---|---|---|---|---|
| gsm8k | FLAWED, step + fact | 40 | 500 | 30/40 (75.0%) | 5/500 (1.0%) | 75.0 |
| gsm8k | SOUND, 0 flags | 222 | 16 | 220/222 (99.1%) | 14/16 (87.5%) | 1.1 |
| jeebench | FLAWED, step + fact | 210 | 1722 | 144/210 (68.6%) | 3/1722 (0.2%) | 393.6 |
| jeebench | FLAWED, step or fact | 0 | 10 | - | 0/10 (0.0%) | n/a |
| jeebench | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| jeebench | SOUND, 0 flags | 70 | 9 | 68/70 (97.1%) | 1/9 (11.1%) | 8.7 |
| jeebench | unreadable | 0 | 17 | - | 0/17 (0.0%) | n/a |
| math500 | FLAWED, step + fact | 117 | 1462 | 89/117 (76.1%) | 3/1462 (0.2%) | 370.7 |
| math500 | FLAWED, step or fact | 0 | 2 | - | 0/2 (0.0%) | n/a |
| math500 | SOUND, 0 flags | 187 | 68 | 181/187 (96.8%) | 19/68 (27.9%) | 3.5 |
| math500 | SOUND, flagged | 2 | 0 | 2/2 (100.0%) | - | n/a |
| math500 | unreadable | 1 | 3 | 1/1 (100.0%) | 0/3 (0.0%) | inf |
| pooled | FLAWED, step + fact | 367 | 3684 | 263/367 (71.7%) | 11/3684 (0.3%) | 240.0 |
| pooled | FLAWED, step or fact | 0 | 12 | - | 0/12 (0.0%) | n/a |
| pooled | FLAWED, unlocalised | 0 | 2 | - | 0/2 (0.0%) | n/a |
| pooled | SOUND, 0 flags | 479 | 93 | 469/479 (97.9%) | 34/93 (36.6%) | 2.7 |
| pooled | SOUND, flagged | 2 | 0 | 2/2 (100.0%) | - | n/a |
| pooled | unreadable | 1 | 20 | 1/1 (100.0%) | 0/20 (0.0%) | inf |
