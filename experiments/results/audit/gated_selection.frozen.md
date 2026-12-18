# Does the threshold law rescue a weak checker?  (fit mode: `frozen`)

`ungated` takes the checker's pick wherever it commits, which is what ESV v3 did. `GATED` takes it only where Lambda clears that vote split's bar. Both Lambda and the bar are fitted without the pair being decided. `pass@4` is the oracle ceiling.

| benchmark | checker | n | Lambda | maj@4 | ungated | **GATED** | pass@4 | gated - maj@4 | gap closed | McNemar p |
|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-4b-it | 545 | 2.3 | 87.3% | 85.0% | **88.6%** | 93.9% | +1.3 | 19% | 0.039 |
| math500 | gemma-3-4b-it | 368 | 1.8 | 44.6% | 38.9% | **45.4%** | 60.6% | +0.8 | 5% | 0.648 |
| jeebench | gemma-3-4b-it | 532 | 1.4 | 25.6% | 22.9% | **26.3%** | 44.2% | +0.8 | 4% | 0.424 |
| gsm8k | mistral-nemo | 552 | 1.7 | 89.5% | 87.7% | **89.3%** | 94.0% | -0.2 | -4% | 1.000 |
| math500 | mistral-nemo | 368 | 1.5 | 66.8% | 65.5% | **66.3%** | 75.8% | -0.5 | -6% | 0.804 |
| jeebench | mistral-nemo | 532 | 1.3 | 33.6% | 30.5% | **33.8%** | 54.3% | +0.2 | 1% | 1.000 |
| gsm8k | gpt-oss-120b | 828 | 27.3 | 87.8% | 92.5% | **92.1%** | 94.1% | +4.3 | 69% | 0.000 |
| math500 | gpt-oss-120b | 736 | 28.4 | 55.7% | 62.2% | **61.5%** | 68.2% | +5.8 | 47% | 0.000 |
| jeebench | gpt-oss-120b | 532 | 54.2 | 25.4% | 29.3% | **29.3%** | 43.2% | +3.9 | 22% | 0.000 |

## Per-bucket detail

### gsm8k / gemma-3-4b-it

Lambda = 2.3. Overturns licensed by bucket: strong vote: 0/16, moderate vote: 0/21, weak vote: 13/13

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 372 | 98.1% | 98.1% | 98.1% |
| strong vote | 99 | 79.8% | 69.7% | 79.8% |
| moderate vote | 45 | 60.0% | 37.8% | 60.0% |
| weak vote | 29 | 17.2% | 41.4% | 41.4% |

### math500 / gemma-3-4b-it

Lambda = 1.8. Overturns licensed by bucket: strong vote: 0/12, moderate vote: 0/27, weak vote: 70/70, ragged: 0/3

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 74 | 94.6% | 94.6% | 94.6% |
| strong vote | 54 | 72.2% | 55.6% | 72.2% |
| moderate vote | 81 | 39.5% | 18.5% | 39.5% |
| weak vote | 155 | 14.8% | 16.8% | 16.8% |
| ragged | 4 | 0.0% | 50.0% | 0.0% |

### jeebench / gemma-3-4b-it

Lambda = 1.4. Overturns licensed by bucket: strong vote: 0/29, moderate vote: 0/42, weak vote: 65/65, ragged: 0/20

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 62 | 69.4% | 69.4% | 69.4% |
| strong vote | 90 | 30.0% | 25.6% | 30.0% |
| moderate vote | 146 | 30.1% | 22.6% | 30.1% |
| weak vote | 184 | 7.6% | 9.8% | 9.8% |
| ragged | 50 | 16.0% | 10.0% | 16.0% |

### gsm8k / mistral-nemo

Lambda = 1.7. Overturns licensed by bucket: strong vote: 0/18, moderate vote: 0/6, weak vote: 6/7

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 448 | 96.2% | 96.2% | 96.2% |
| strong vote | 62 | 69.4% | 59.7% | 69.4% |
| moderate vote | 18 | 66.7% | 44.4% | 66.7% |
| weak vote | 24 | 33.3% | 33.3% | 29.2% |

### math500 / mistral-nemo

Lambda = 1.5. Overturns licensed by bucket: strong vote: 0/12, moderate vote: 21/21, weak vote: 12/12, ragged: 0/1

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 207 | 96.1% | 96.1% | 96.1% |
| strong vote | 36 | 58.3% | 50.0% | 58.3% |
| moderate vote | 60 | 25.0% | 25.0% | 25.0% |
| weak vote | 62 | 17.7% | 14.5% | 14.5% |
| ragged | 3 | 0.0% | 0.0% | 0.0% |

### jeebench / mistral-nemo

Lambda = 1.3. Overturns licensed by bucket: strong vote: 0/61, moderate vote: 0/63, weak vote: 10/38, ragged: 10/10

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 91 | 70.3% | 70.3% | 70.3% |
| strong vote | 131 | 38.9% | 32.1% | 38.9% |
| moderate vote | 154 | 30.5% | 22.7% | 30.5% |
| weak vote | 137 | 11.7% | 13.1% | 10.9% |
| ragged | 19 | 5.3% | 15.8% | 15.8% |

### gsm8k / gpt-oss-120b

Lambda = 27.3. Overturns licensed by bucket: strong vote: 0/13, moderate vote: 16/16, weak vote: 22/22

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 602 | 97.0% | 97.0% | 97.0% |
| strong vote | 130 | 79.2% | 81.5% | 79.2% |
| moderate vote | 53 | 56.6% | 86.8% | 86.8% |
| weak vote | 43 | 23.3% | 69.8% | 69.8% |

### math500 / gpt-oss-120b

Lambda = 28.4. Overturns licensed by bucket: strong vote: 0/5, moderate vote: 25/25, weak vote: 26/26

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 281 | 95.7% | 95.7% | 95.7% |
| strong vote | 90 | 66.7% | 72.2% | 66.7% |
| moderate vote | 141 | 33.3% | 47.5% | 47.5% |
| weak vote | 217 | 15.7% | 26.3% | 26.3% |
| ragged | 7 | 0.0% | 0.0% | 0.0% |

### jeebench / gpt-oss-120b

Lambda = 54.2. Overturns licensed by bucket: strong vote: 4/4, moderate vote: 7/7, weak vote: 12/12, ragged: 2/2

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 57 | 57.9% | 57.9% | 57.9% |
| strong vote | 93 | 38.7% | 40.9% | 40.9% |
| moderate vote | 156 | 26.3% | 30.8% | 30.8% |
| weak vote | 171 | 9.4% | 15.2% | 15.2% |
| ragged | 55 | 16.4% | 20.0% | 20.0% |
