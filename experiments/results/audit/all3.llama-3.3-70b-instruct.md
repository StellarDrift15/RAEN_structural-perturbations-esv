# Eq. (2) audit (checker `llama-3.3-70b-instruct`, k = 4, bar conditioned on split)

Offline re-scoring of stored records; no model calls. Dev pairs are < 60, test pairs >= 60. Every fit is **per benchmark**.

## jeebench

_no records_

## math500

_no records_

## gsm8k

_no records_

## Lambda

`Lambda (SOUND verdict)` is the paper's quantity. The two `pick` columns are the selection likelihood ratios each arm's own licensing needs. The final column is the event count the false-positive rate rests on.

| corpus | slice | right cands | wrong cands | Lambda (SOUND verdict) | Lambda (ESV pick) | Lambda (judge pick) | 95% CI (judge, all) | wrong cands picked |
|---|---|---|---|---|---|---|---|---|
| pooled (diagnostic only) | dev | 0 | 0 | n/a | n/a | n/a |  | 0 |
| pooled (diagnostic only) | test | 0 | 0 | n/a | n/a | n/a |  | 0 |
| pooled (diagnostic only) | all | 0 | 0 | n/a | n/a | n/a |  | 0 |

## Mode `all`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

_(no data)_

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

_(no data)_

### A4: CVS accuracy (0 scored; 0/0 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | - | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | - | 0 | 0 | +0 | n/a |
| ESV v3 (strict SOUND) | - | 0 | 0 | +0 | n/a |
| Judge-select | - | 0 | 0 | +0 | n/a |
| CVS (licensed selection) | - | 0 | 0 | +0 | n/a |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 0 | 0 | n/a |
| CVS vs ESV v3 (strict SOUND) | 0 | 0 | n/a |
| CVS vs Judge-select | 0 | 0 | n/a |

## Mode `cv`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

_(no data)_

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

_(no data)_

### A4: CVS accuracy (0 scored; 0/0 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | - | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | - | 0 | 0 | +0 | n/a |
| ESV v3 (strict SOUND) | - | 0 | 0 | +0 | n/a |
| Judge-select | - | 0 | 0 | +0 | n/a |
| CVS (licensed selection) | - | 0 | 0 | +0 | n/a |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 0 | 0 | n/a |
| CVS vs ESV v3 (strict SOUND) | 0 | 0 | n/a |
| CVS vs Judge-select | 0 | 0 | n/a |

## Mode `frozen`

### A2: Judge-select overturns, by whether Eq. (2) licenses them

_(no data)_

### A2: ESV v3 overturns, by whether Eq. (2) licenses them

_(no data)_

### A4: CVS accuracy (0 scored; 0/0 attempted overturns licensed)

| arm | accuracy | fixes vs maj@4 | breaks vs maj@4 | net | McNemar p |
|---|---|---|---|---|---|
| CoT maj@4 | - | 0 | 0 | +0 | n/a |
| Universal Self-Consistency | - | 0 | 0 | +0 | n/a |
| ESV v3 (strict SOUND) | - | 0 | 0 | +0 | n/a |
| Judge-select | - | 0 | 0 | +0 | n/a |
| CVS (licensed selection) | - | 0 | 0 | +0 | n/a |

| comparison | CVS better | CVS worse | McNemar p |
|---|---|---|---|
| CVS vs Universal Self-Consistency | 0 | 0 | n/a |
| CVS vs ESV v3 (strict SOUND) | 0 | 0 | n/a |
| CVS vs Judge-select | 0 | 0 | n/a |

## A3: Lambda by evidence configuration

Each arm's own structured evidence about a candidate against its own choice of that candidate. If one scalar Lambda is too crude, the configurations separate.

**ESV v3's verdicts vs ESV v3's picks:**

_(no data)_

**ESV v3's verdicts vs judge-select's picks** (two independent calls; measures whether the structured labels predict a separate selector's choice):

_(no data)_
