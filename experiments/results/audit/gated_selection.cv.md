# Does the threshold law rescue a weak checker?  (fit mode: `cv`, k = 4)

`ungated` takes the checker's pick wherever it commits, which is what ESV v3 did. `GATED` takes it only where Lambda clears that vote split's bar. Both Lambda and the bar are fitted without the pair being decided. `pass@4` is the oracle ceiling.

| benchmark | checker | n | Lambda | maj@4 | ungated | **GATED** | pass@4 | gated - maj@4 | gap closed | McNemar p |
|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-4b-it | 785 | 2.3 | 87.1% | 85.0% | **88.3%** | 93.9% | +1.1 | 17% | 0.012 |
| math500 | gemma-3-4b-it | 488 | 1.8 | 45.5% | 40.4% | **46.1%** | 60.7% | +0.6 | 4% | 0.664 |
| jeebench | gemma-3-4b-it | 772 | 1.4 | 25.5% | 23.8% | **26.3%** | 43.8% | +0.8 | 4% | 0.238 |
| gsm8k | mistral-nemo | 792 | 1.7 | 89.5% | 87.5% | **89.5%** | 93.8% | +0.0 | 0% | 1.000 |
| math500 | mistral-nemo | 488 | 1.5 | 68.0% | 66.4% | **67.2%** | 77.7% | -0.8 | -9% | 0.289 |
| jeebench | mistral-nemo | 772 | 1.3 | 33.2% | 29.4% | **33.3%** | 52.3% | +0.1 | 1% | 1.000 |
| gsm8k | gpt-oss-120b | 1188 | 27.3 | 87.5% | 92.2% | **91.8%** | 93.7% | +4.2 | 68% | 0.000 |
| math500 | gpt-oss-120b | 976 | 28.4 | 56.8% | 63.0% | **62.5%** | 69.2% | +5.7 | 46% | 0.000 |
| jeebench | gpt-oss-120b | 772 | 54.2 | 24.0% | 27.5% | **27.5%** | 41.7% | +3.5 | 20% | 0.000 |

## Per-bucket detail

### gsm8k / gemma-3-4b-it

Lambda = 2.3. Overturns licensed by bucket: strong vote: 0/22, moderate vote: 0/29, weak vote: 15/15

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 547 | 98.5% | 98.5% | 98.5% |
| strong vote | 125 | 80.8% | 68.0% | 80.8% |
| moderate vote | 67 | 55.2% | 40.3% | 55.2% |
| weak vote | 46 | 15.2% | 34.8% | 34.8% |

### math500 / gemma-3-4b-it

Lambda = 1.8. Overturns licensed by bucket: strong vote: 0/16, moderate vote: 0/33, weak vote: 81/85, ragged: 3/3

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 103 | 96.1% | 96.1% | 96.1% |
| strong vote | 70 | 75.7% | 57.1% | 75.7% |
| moderate vote | 108 | 39.8% | 24.1% | 39.8% |
| weak vote | 202 | 13.4% | 14.9% | 13.9% |
| ragged | 5 | 0.0% | 40.0% | 40.0% |

### jeebench / gemma-3-4b-it

Lambda = 1.4. Overturns licensed by bucket: strong vote: 0/41, moderate vote: 0/73, weak vote: 93/93, ragged: 0/29

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 81 | 65.4% | 65.4% | 65.4% |
| strong vote | 129 | 34.1% | 31.0% | 34.1% |
| moderate vote | 229 | 28.8% | 23.6% | 28.8% |
| weak vote | 258 | 7.8% | 10.1% | 10.1% |
| ragged | 75 | 18.7% | 14.7% | 18.7% |

### gsm8k / mistral-nemo

Lambda = 1.7. Overturns licensed by bucket: strong vote: 0/23, moderate vote: 0/9, weak vote: 13/13

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 645 | 96.9% | 96.9% | 96.9% |
| strong vote | 80 | 68.8% | 55.0% | 68.8% |
| moderate vote | 31 | 64.5% | 48.4% | 64.5% |
| weak vote | 36 | 25.0% | 25.0% | 25.0% |

### math500 / mistral-nemo

Lambda = 1.5. Overturns licensed by bucket: strong vote: 0/16, moderate vote: 7/28, weak vote: 7/15, ragged: 0/2

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 280 | 96.1% | 96.1% | 96.1% |
| strong vote | 52 | 63.5% | 51.9% | 63.5% |
| moderate vote | 77 | 22.1% | 23.4% | 14.3% |
| weak vote | 75 | 17.3% | 13.3% | 20.0% |
| ragged | 4 | 0.0% | 0.0% | 0.0% |

### jeebench / mistral-nemo

Lambda = 1.3. Overturns licensed by bucket: strong vote: 0/81, moderate vote: 0/97, weak vote: 56/56, ragged: 12/12

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 127 | 65.4% | 65.4% | 65.4% |
| strong vote | 197 | 39.1% | 32.5% | 39.1% |
| moderate vote | 230 | 30.4% | 23.0% | 30.4% |
| weak vote | 188 | 12.8% | 12.2% | 12.2% |
| ragged | 30 | 6.7% | 13.3% | 13.3% |

### gsm8k / gpt-oss-120b

Lambda = 27.3. Overturns licensed by bucket: strong vote: 0/17, moderate vote: 25/25, weak vote: 28/28

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 873 | 97.5% | 97.5% | 97.5% |
| strong vote | 166 | 78.9% | 81.9% | 78.9% |
| moderate vote | 82 | 54.9% | 84.1% | 84.1% |
| weak vote | 67 | 19.4% | 58.2% | 58.2% |

### math500 / gpt-oss-120b

Lambda = 28.4. Overturns licensed by bucket: strong vote: 0/5, moderate vote: 34/34, weak vote: 32/32

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 383 | 96.1% | 96.1% | 96.1% |
| strong vote | 122 | 70.5% | 74.6% | 70.5% |
| moderate vote | 185 | 32.4% | 47.6% | 47.6% |
| weak vote | 277 | 14.4% | 24.5% | 24.5% |
| ragged | 9 | 0.0% | 0.0% | 0.0% |

### jeebench / gpt-oss-120b

Lambda = 54.2. Overturns licensed by bucket: strong vote: 8/8, moderate vote: 8/8, weak vote: 12/12, ragged: 3/3

| bucket | n | maj@4 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 78 | 53.8% | 53.8% | 53.8% |
| strong vote | 142 | 37.3% | 41.5% | 41.5% |
| moderate vote | 229 | 22.7% | 26.2% | 26.2% |
| weak vote | 238 | 10.1% | 14.3% | 14.3% |
| ragged | 85 | 16.5% | 20.0% | 20.0% |
