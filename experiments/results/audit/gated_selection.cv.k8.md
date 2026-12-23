# Does the threshold law rescue a weak checker?  (fit mode: `cv`, k = 8)

`ungated` takes the checker's pick wherever it commits, which is what ESV v3 did. `GATED` takes it only where Lambda clears that vote split's bar. Both Lambda and the bar are fitted without the pair being decided. `pass@8` is the oracle ceiling.

| benchmark | checker | n | Lambda | maj@8 | ungated | **GATED** | pass@8 | gated - maj@8 | gap closed | McNemar p |
|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b-instruct | 1584 | 1.7 | 92.2% | 91.1% | **92.2%** | 96.7% | +0.0 | 0% | n/a |
| math500 | llama-3.1-8b-instruct | 1952 | 1.4 | 76.2% | 72.3% | **76.3%** | 85.8% | +0.1 | 1% | 1.000 |
| jeebench | llama-3.1-8b-instruct | 1543 | 1.7 | 50.0% | 46.8% | **49.8%** | 72.3% | -0.3 | -1% | 0.388 |
| gsm8k | gemma-3-12b-it | 1584 | 4.8 | 92.2% | 90.7% | **92.2%** | 96.7% | -0.1 | -1% | 1.000 |
| math500 | gemma-3-12b-it | 1952 | 4.9 | 76.2% | 74.4% | **76.1%** | 85.8% | -0.2 | -2% | 0.771 |
| jeebench | gemma-3-12b-it | 1543 | 2.1 | 50.0% | 46.6% | **49.7%** | 72.3% | -0.3 | -1% | 0.458 |
| gsm8k | qwen3-14b | 1584 | 12.8 | 92.2% | 93.8% | **92.6%** | 96.7% | +0.4 | 8% | 0.238 |
| math500 | qwen3-14b | 1952 | 14.9 | 76.2% | 78.9% | **79.0%** | 85.8% | +2.8 | 29% | 0.000 |
| jeebench | qwen3-14b | 1543 | 6.3 | 50.0% | 52.0% | **52.9%** | 72.3% | +2.9 | 13% | 0.000 |
| gsm8k | mistral-small-3.2-24b-instruct | 1584 | 5.0 | 92.2% | 90.7% | **92.2%** | 96.7% | -0.1 | -1% | 1.000 |
| math500 | mistral-small-3.2-24b-instruct | 1952 | 4.5 | 76.2% | 74.0% | **76.0%** | 85.8% | -0.3 | -3% | 0.568 |
| jeebench | mistral-small-3.2-24b-instruct | 1543 | 2.6 | 50.0% | 47.1% | **50.9%** | 72.3% | +0.9 | 4% | 0.120 |
| gsm8k | gemma-3-27b-it | 1584 | 5.3 | 92.2% | 90.9% | **92.3%** | 96.7% | +0.1 | 1% | 1.000 |
| math500 | gemma-3-27b-it | 1952 | 4.4 | 76.2% | 73.5% | **76.0%** | 85.8% | -0.2 | -2% | 0.644 |
| jeebench | gemma-3-27b-it | 1543 | 2.0 | 50.0% | 45.2% | **50.1%** | 72.3% | +0.1 | 0% | 1.000 |
| gsm8k | gpt-oss-20b | 1584 | 17.4 | 92.2% | 94.4% | **93.5%** | 96.7% | +1.3 | 28% | 0.000 |
| math500 | gpt-oss-20b | 1952 | 33.5 | 76.2% | 80.2% | **80.1%** | 85.8% | +3.9 | 41% | 0.000 |
| jeebench | gpt-oss-20b | 1543 | 22.7 | 50.0% | 55.2% | **55.8%** | 72.3% | +5.8 | 26% | 0.000 |
| gsm8k | llama-3.3-70b-instruct | 1584 | 4.4 | 92.2% | 89.8% | **92.3%** | 96.7% | +0.1 | 1% | 1.000 |
| math500 | llama-3.3-70b-instruct | 1952 | 4.2 | 76.2% | 73.1% | **76.0%** | 85.8% | -0.2 | -2% | 0.659 |
| jeebench | llama-3.3-70b-instruct | 1543 | 2.3 | 50.0% | 44.7% | **49.9%** | 72.3% | -0.1 | -1% | 0.896 |
| gsm8k | gpt-oss-120b | 1584 | 21.8 | 92.2% | 94.4% | **93.6%** | 96.7% | +1.4 | 31% | 0.000 |
| math500 | gpt-oss-120b | 1952 | 43.2 | 76.2% | 80.7% | **80.6%** | 85.8% | +4.4 | 46% | 0.000 |
| jeebench | gpt-oss-120b | 1543 | 48.4 | 50.0% | 56.4% | **56.7%** | 72.3% | +6.7 | 30% | 0.000 |
| gsm8k | gemma-3-4b-it | 1188 | 3.3 | 92.8% | 89.4% | **92.8%** | 96.9% | +0.0 | 0% | 1.000 |
| math500 | gemma-3-4b-it | 1464 | 4.0 | 78.5% | 74.2% | **78.0%** | 86.7% | -0.5 | -6% | 0.118 |
| jeebench | gemma-3-4b-it | 1157 | 2.1 | 55.4% | 48.0% | **55.1%** | 75.5% | -0.3 | -1% | 0.581 |
| gsm8k | mistral-nemo | 1188 | 1.8 | 93.6% | 90.7% | **93.4%** | 97.1% | -0.2 | -5% | 0.500 |
| math500 | mistral-nemo | 1464 | 2.1 | 84.9% | 79.3% | **84.9%** | 91.3% | +0.0 | 0% | 1.000 |
| jeebench | mistral-nemo | 1157 | 1.8 | 60.8% | 51.8% | **60.9%** | 80.8% | +0.1 | 0% | 1.000 |
| gsm8k | granite-4.2-8b | 1188 | 24.1 | 91.3% | 92.2% | **91.8%** | 96.6% | +0.4 | 8% | 0.267 |
| math500 | granite-4.2-8b | 1464 | 27.3 | 68.7% | 70.8% | **70.8%** | 81.4% | +2.1 | 17% | 0.000 |
| jeebench | granite-4.2-8b | 1158 | 13.6 | 35.3% | 36.7% | **36.8%** | 63.6% | +1.5 | 5% | 0.002 |
| gsm8k | phi-4 | 1188 | 5.1 | 91.2% | 89.2% | **91.2%** | 96.3% | +0.0 | 0% | 1.000 |
| math500 | phi-4 | 1462 | 3.9 | 72.9% | 69.6% | **72.8%** | 83.7% | -0.1 | -1% | 1.000 |
| jeebench | phi-4 | 1154 | 2.0 | 48.6% | 42.8% | **48.5%** | 69.2% | -0.1 | -0% | 1.000 |

## Per-bucket detail

### gsm8k / llama-3.1-8b-instruct

Lambda = 1.7. Overturns licensed by bucket: strong vote: 0/7, moderate vote: 0/20, weak vote: 4/17, ragged: 0/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 84.7% | 86.7% |
| moderate vote | 118 | 73.7% | 64.4% | 73.7% |
| weak vote | 64 | 35.9% | 32.8% | 35.9% |
| ragged | 7 | 57.1% | 42.9% | 57.1% |

### math500 / llama-3.1-8b-instruct

Lambda = 1.4. Overturns licensed by bucket: strong vote: 0/49, moderate vote: 2/46, weak vote: 26/104, ragged: 0/8

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 70.4% | 86.6% |
| moderate vote | 207 | 51.2% | 44.0% | 51.2% |
| weak vote | 373 | 22.0% | 18.8% | 22.3% |
| ragged | 39 | 43.6% | 33.3% | 43.6% |

### jeebench / llama-3.1-8b-instruct

Lambda = 1.7. Overturns licensed by bucket: strong vote: 0/36, moderate vote: 5/67, weak vote: 10/95, ragged: 0/54

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 58.7% | 63.4% |
| moderate vote | 311 | 44.7% | 37.6% | 43.4% |
| weak vote | 439 | 18.2% | 16.6% | 18.2% |
| ragged | 194 | 32.5% | 27.8% | 32.5% |

### gsm8k / gemma-3-12b-it

Lambda = 4.8. Overturns licensed by bucket: strong vote: 0/23, moderate vote: 3/33, weak vote: 11/24

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 79.3% | 86.7% |
| moderate vote | 118 | 73.7% | 65.3% | 72.9% |
| weak vote | 64 | 35.9% | 37.5% | 35.9% |
| ragged | 7 | 57.1% | 57.1% | 57.1% |

### math500 / gemma-3-12b-it

Lambda = 4.9. Overturns licensed by bucket: strong vote: 0/32, moderate vote: 15/33, weak vote: 94/112, ragged: 0/7

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 77.3% | 86.6% |
| moderate vote | 207 | 51.2% | 50.7% | 53.6% |
| weak vote | 373 | 22.0% | 19.8% | 19.8% |
| ragged | 39 | 43.6% | 41.0% | 43.6% |

### jeebench / gemma-3-12b-it

Lambda = 2.1. Overturns licensed by bucket: strong vote: 6/48, moderate vote: 14/72, weak vote: 48/137, ragged: 0/55

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 53.1% | 61.0% |
| moderate vote | 311 | 44.7% | 38.3% | 44.1% |
| weak vote | 439 | 18.2% | 18.0% | 18.9% |
| ragged | 194 | 32.5% | 29.4% | 32.5% |

### gsm8k / qwen3-14b

Lambda = 12.8. Overturns licensed by bucket: strong vote: 0/16, moderate vote: 10/28, weak vote: 13/16, ragged: 0/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 87.7% | 86.7% |
| moderate vote | 118 | 73.7% | 86.4% | 72.9% |
| weak vote | 64 | 35.9% | 46.9% | 46.9% |
| ragged | 7 | 57.1% | 57.1% | 57.1% |

### math500 / qwen3-14b

Lambda = 14.9. Overturns licensed by bucket: strong vote: 0/19, moderate vote: 28/48, weak vote: 79/83, ragged: 11/11

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 84.5% | 86.6% |
| moderate vote | 207 | 51.2% | 61.4% | 58.9% |
| weak vote | 373 | 22.0% | 32.2% | 32.2% |
| ragged | 39 | 43.6% | 43.6% | 43.6% |

### jeebench / qwen3-14b

Lambda = 6.3. Overturns licensed by bucket: strong vote: 16/50, moderate vote: 46/77, weak vote: 118/120, ragged: 38/38

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 61.0% | 65.4% |
| moderate vote | 311 | 44.7% | 47.3% | 48.9% |
| weak vote | 439 | 18.2% | 23.5% | 23.0% |
| ragged | 194 | 32.5% | 35.1% | 35.1% |

### gsm8k / mistral-small-3.2-24b-instruct

Lambda = 5.0. Overturns licensed by bucket: strong vote: 0/27, moderate vote: 1/33, weak vote: 10/18, ragged: 0/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 80.8% | 86.7% |
| moderate vote | 118 | 73.7% | 62.7% | 73.7% |
| weak vote | 64 | 35.9% | 37.5% | 34.4% |
| ragged | 7 | 57.1% | 57.1% | 57.1% |

### math500 / mistral-small-3.2-24b-instruct

Lambda = 4.5. Overturns licensed by bucket: strong vote: 0/52, moderate vote: 21/71, weak vote: 105/163, ragged: 0/14

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 73.3% | 86.6% |
| moderate vote | 207 | 51.2% | 51.2% | 54.1% |
| weak vote | 373 | 22.0% | 19.8% | 19.0% |
| ragged | 39 | 43.6% | 46.2% | 43.6% |

### jeebench / mistral-small-3.2-24b-instruct

Lambda = 2.6. Overturns licensed by bucket: strong vote: 28/91, moderate vote: 25/124, weak vote: 84/177, ragged: 0/79

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 50.4% | 63.4% |
| moderate vote | 311 | 44.7% | 40.8% | 46.0% |
| weak vote | 439 | 18.2% | 19.4% | 20.5% |
| ragged | 194 | 32.5% | 29.4% | 32.5% |

### gsm8k / gemma-3-27b-it

Lambda = 5.3. Overturns licensed by bucket: strong vote: 0/29, moderate vote: 1/28, weak vote: 7/13, ragged: 0/2

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 80.8% | 86.7% |
| moderate vote | 118 | 73.7% | 68.6% | 73.7% |
| weak vote | 64 | 35.9% | 32.8% | 37.5% |
| ragged | 7 | 57.1% | 42.9% | 57.1% |

### math500 / gemma-3-27b-it

Lambda = 4.4. Overturns licensed by bucket: strong vote: 0/52, moderate vote: 18/57, weak vote: 80/125, ragged: 0/9

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 69.7% | 86.6% |
| moderate vote | 207 | 51.2% | 49.3% | 52.7% |
| weak vote | 373 | 22.0% | 21.2% | 20.1% |
| ragged | 39 | 43.6% | 46.2% | 43.6% |

### jeebench / gemma-3-27b-it

Lambda = 2.0. Overturns licensed by bucket: strong vote: 0/63, moderate vote: 17/94, weak vote: 32/145, ragged: 0/70

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 48.4% | 63.4% |
| moderate vote | 311 | 44.7% | 35.4% | 44.7% |
| weak vote | 439 | 18.2% | 17.8% | 18.5% |
| ragged | 194 | 32.5% | 29.9% | 32.5% |

### gsm8k / gpt-oss-20b

Lambda = 17.4. Overturns licensed by bucket: strong vote: 0/19, moderate vote: 14/31, weak vote: 18/22

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 87.7% | 86.7% |
| moderate vote | 118 | 73.7% | 88.1% | 78.8% |
| weak vote | 64 | 35.9% | 60.9% | 57.8% |
| ragged | 7 | 57.1% | 57.1% | 57.1% |

### math500 / gpt-oss-20b

Lambda = 33.5. Overturns licensed by bucket: strong vote: 0/10, moderate vote: 35/39, weak vote: 71/71, ragged: 7/7

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 85.9% | 86.6% |
| moderate vote | 207 | 51.2% | 65.7% | 63.8% |
| weak vote | 373 | 22.0% | 34.9% | 34.9% |
| ragged | 39 | 43.6% | 48.7% | 48.7% |

### jeebench / gpt-oss-20b

Lambda = 22.7. Overturns licensed by bucket: strong vote: 17/28, moderate vote: 39/39, weak vote: 71/71, ragged: 20/20

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 65.7% | 69.3% |
| moderate vote | 311 | 44.7% | 52.1% | 52.1% |
| weak vote | 439 | 18.2% | 28.2% | 28.2% |
| ragged | 194 | 32.5% | 36.1% | 36.1% |

### gsm8k / llama-3.3-70b-instruct

Lambda = 4.4. Overturns licensed by bucket: strong vote: 0/32, moderate vote: 1/42, weak vote: 17/32, ragged: 0/3

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 76.4% | 86.7% |
| moderate vote | 118 | 73.7% | 61.0% | 73.7% |
| weak vote | 64 | 35.9% | 34.4% | 37.5% |
| ragged | 7 | 57.1% | 42.9% | 57.1% |

### math500 / llama-3.3-70b-instruct

Lambda = 4.2. Overturns licensed by bucket: strong vote: 0/61, moderate vote: 21/78, weak vote: 101/177, ragged: 0/16

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 71.8% | 86.6% |
| moderate vote | 207 | 51.2% | 47.3% | 54.1% |
| weak vote | 373 | 22.0% | 19.0% | 19.3% |
| ragged | 39 | 43.6% | 38.5% | 43.6% |

### jeebench / llama-3.3-70b-instruct

Lambda = 2.3. Overturns licensed by bucket: strong vote: 17/95, moderate vote: 21/140, weak vote: 101/207, ragged: 0/82

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 44.5% | 61.0% |
| moderate vote | 311 | 44.7% | 33.4% | 45.7% |
| weak vote | 439 | 18.2% | 17.3% | 18.5% |
| ragged | 194 | 32.5% | 34.5% | 32.5% |

### gsm8k / gpt-oss-120b

Lambda = 21.8. Overturns licensed by bucket: strong vote: 0/20, moderate vote: 16/27, weak vote: 15/19, ragged: 0/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1192 | 98.2% | 98.2% | 98.2% |
| strong vote | 203 | 86.7% | 86.2% | 86.7% |
| moderate vote | 118 | 73.7% | 89.8% | 82.2% |
| weak vote | 64 | 35.9% | 60.9% | 54.7% |
| ragged | 7 | 57.1% | 57.1% | 57.1% |

### math500 / gpt-oss-120b

Lambda = 43.2. Overturns licensed by bucket: strong vote: 3/7, moderate vote: 35/36, weak vote: 64/64, ragged: 6/6

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1056 | 98.8% | 98.8% | 98.8% |
| strong vote | 277 | 86.6% | 88.1% | 87.7% |
| moderate vote | 207 | 51.2% | 67.1% | 66.7% |
| weak vote | 373 | 22.0% | 34.9% | 34.9% |
| ragged | 39 | 43.6% | 48.7% | 48.7% |

### jeebench / gpt-oss-120b

Lambda = 48.4. Overturns licensed by bucket: strong vote: 17/27, moderate vote: 35/35, weak vote: 65/65, ragged: 19/19

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 345 | 95.4% | 95.4% | 95.4% |
| strong vote | 254 | 63.4% | 67.7% | 69.3% |
| moderate vote | 311 | 44.7% | 53.4% | 53.4% |
| weak vote | 439 | 18.2% | 29.4% | 29.4% |
| ragged | 194 | 32.5% | 38.7% | 38.7% |

### gsm8k / gemma-3-4b-it

Lambda = 3.3. Overturns licensed by bucket: strong vote: 0/30, moderate vote: 2/26, weak vote: 3/12, ragged: 0/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 892 | 98.4% | 98.4% | 98.4% |
| strong vote | 153 | 90.2% | 75.2% | 90.2% |
| moderate vote | 91 | 72.5% | 53.8% | 71.4% |
| weak vote | 46 | 37.0% | 37.0% | 39.1% |
| ragged | 6 | 66.7% | 50.0% | 66.7% |

### math500 / gemma-3-4b-it

Lambda = 4.0. Overturns licensed by bucket: strong vote: 0/32, moderate vote: 4/46, weak vote: 37/91, ragged: 0/11

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 807 | 98.9% | 98.9% | 98.9% |
| strong vote | 206 | 91.7% | 79.1% | 91.7% |
| moderate vote | 136 | 61.8% | 45.6% | 62.5% |
| weak vote | 292 | 22.3% | 18.8% | 19.5% |
| ragged | 23 | 56.5% | 39.1% | 56.5% |

### jeebench / gemma-3-4b-it

Lambda = 2.1. Overturns licensed by bucket: strong vote: 0/64, moderate vote: 8/60, weak vote: 13/106, ragged: 0/54

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 312 | 97.1% | 97.1% | 97.1% |
| strong vote | 186 | 73.7% | 51.6% | 73.7% |
| moderate vote | 192 | 47.4% | 35.9% | 46.9% |
| weak vote | 319 | 17.9% | 14.4% | 17.2% |
| ragged | 148 | 35.8% | 27.7% | 35.8% |

### gsm8k / mistral-nemo

Lambda = 1.8. Overturns licensed by bucket: strong vote: 0/30, moderate vote: 1/16, weak vote: 3/5, ragged: 0/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 1006 | 97.9% | 97.9% | 97.9% |
| strong vote | 104 | 80.8% | 60.6% | 80.8% |
| moderate vote | 48 | 68.8% | 47.9% | 66.7% |
| weak vote | 26 | 34.6% | 23.1% | 30.8% |
| ragged | 4 | 25.0% | 0.0% | 25.0% |

### math500 / mistral-nemo

Lambda = 2.1. Overturns licensed by bucket: strong vote: 0/70, moderate vote: 16/37, weak vote: 8/50, ragged: 0/12

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 998 | 98.8% | 98.8% | 98.8% |
| strong vote | 191 | 83.8% | 52.9% | 83.8% |
| moderate vote | 122 | 40.2% | 36.1% | 41.0% |
| weak vote | 127 | 27.6% | 18.1% | 26.8% |
| ragged | 26 | 50.0% | 26.9% | 50.0% |

### jeebench / mistral-nemo

Lambda = 1.8. Overturns licensed by bucket: strong vote: 0/94, moderate vote: 16/104, weak vote: 20/89, ragged: 0/35

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 342 | 95.6% | 95.6% | 95.6% |
| strong vote | 243 | 64.6% | 44.4% | 64.6% |
| moderate vote | 245 | 48.6% | 30.6% | 45.7% |
| weak vote | 234 | 24.8% | 23.1% | 28.2% |
| ragged | 93 | 46.2% | 37.6% | 46.2% |

### gsm8k / granite-4.2-8b

Lambda = 24.1. Overturns licensed by bucket: strong vote: 0/6, moderate vote: 8/15, weak vote: 6/6

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 841 | 98.5% | 98.5% | 98.5% |
| strong vote | 174 | 86.8% | 87.9% | 86.8% |
| moderate vote | 110 | 74.5% | 80.0% | 77.3% |
| weak vote | 59 | 35.6% | 39.0% | 39.0% |
| ragged | 4 | 75.0% | 75.0% | 75.0% |

### math500 / granite-4.2-8b

Lambda = 27.3. Overturns licensed by bucket: strong vote: 0/6, moderate vote: 18/20, weak vote: 33/33, ragged: 1/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 636 | 98.3% | 98.3% | 98.3% |
| strong vote | 225 | 84.0% | 83.6% | 84.0% |
| moderate vote | 204 | 51.0% | 56.9% | 56.4% |
| weak vote | 370 | 21.6% | 26.8% | 26.8% |
| ragged | 29 | 27.6% | 31.0% | 31.0% |

### jeebench / granite-4.2-8b

Lambda = 13.6. Overturns licensed by bucket: strong vote: 5/8, moderate vote: 13/13, weak vote: 28/28, ragged: 6/6

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 108 | 85.2% | 85.2% | 85.2% |
| strong vote | 180 | 51.7% | 53.3% | 53.9% |
| moderate vote | 286 | 40.6% | 40.9% | 40.9% |
| weak vote | 428 | 17.3% | 19.9% | 19.9% |
| ragged | 156 | 21.8% | 22.4% | 22.4% |

### gsm8k / phi-4

Lambda = 5.1. Overturns licensed by bucket: strong vote: 0/25, moderate vote: 0/30, weak vote: 13/21, ragged: 0/1

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 837 | 98.2% | 98.2% | 98.2% |
| strong vote | 178 | 87.1% | 79.8% | 87.1% |
| moderate vote | 105 | 76.2% | 67.6% | 76.2% |
| weak vote | 61 | 36.1% | 36.1% | 36.1% |
| ragged | 7 | 57.1% | 42.9% | 57.1% |

### math500 / phi-4

Lambda = 3.9. Overturns licensed by bucket: strong vote: 0/47, moderate vote: 24/64, weak vote: 154/175, ragged: 0/21

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 727 | 99.0% | 99.0% | 99.0% |
| strong vote | 209 | 87.1% | 69.9% | 87.1% |
| moderate vote | 159 | 50.9% | 47.8% | 52.2% |
| weak vote | 328 | 20.1% | 18.9% | 19.2% |
| ragged | 39 | 43.6% | 35.9% | 43.6% |

### jeebench / phi-4

Lambda = 2.0. Overturns licensed by bucket: strong vote: 12/70, moderate vote: 0/108, weak vote: 42/176, ragged: 0/103

| bucket | n | maj@8 | ungated | GATED |
|---|---|---|---|---|
| gate closed | 273 | 97.1% | 97.1% | 97.1% |
| strong vote | 153 | 62.7% | 39.9% | 62.7% |
| moderate vote | 210 | 43.3% | 31.9% | 43.3% |
| weak vote | 333 | 15.0% | 15.0% | 14.7% |
| ragged | 185 | 31.9% | 27.6% | 31.9% |
