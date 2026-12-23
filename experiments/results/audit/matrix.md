# Combined results matrix (k = 4)

Offline re-scoring of stored records; no model calls. `CVS` = the checker's
free-form judge-select pick committed only where Eq. (2) licenses overturning
the vote majority; elsewhere the majority stands. Bars and Lambda fitted per
benchmark over all pairs (`all` mode).

## 1. Solver baselines (no checker involved)

| benchmark | solver | n | DQA (1 sample) | DQA maj@4 | CoT (1 sample) | CoT maj@4 | pass@4 (CoT) |
|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-4b-it | 396 | 7.1% | 7.1% | 85.9% | 88.9% | 93.2% |
| gsm8k | granite-4.2-8b | 396 | 18.2% | 18.9% | 93.9% | 95.2% | 96.7% |
| gsm8k | mistral-nemo | 396 | 9.1% | 10.6% | 77.3% | 83.6% | 93.4% |
| gsm8k | phi-4 | 396 | 27.5% | 26.8% | 95.2% | 95.7% | 97.0% |
| gsm8k | qwen-2.5-7b-instruct | 396 | 18.2% | 18.7% | 86.9% | 90.2% | 94.4% |
| math500 | gemma-3-4b-it | 488 | 9.6% | 9.8% | 65.8% | 68.0% | 77.3% |
| math500 | granite-4.2-8b | 488 | 25.6% | 28.7% | 95.7% | 98.4% | 98.8% |
| math500 | mistral-nemo | 488 | 8.8% | 11.9% | 38.9% | 45.7% | 60.2% |
| math500 | phi-4 | 488 | 25.6% | 26.0% | 82.8% | 84.8% | 89.8% |
| jeebench | gemma-3-4b-it | 386 | 11.9% | 11.9% | 28.0% | 31.6% | 50.5% |
| jeebench | granite-4.2-8b | 386 | 16.1% | 16.8% | 86.0% | 92.5% | 96.6% |
| jeebench | mistral-nemo | 386 | 12.2% | 11.9% | 12.4% | 16.3% | 33.2% |
| jeebench | phi-4 | 386 | 17.9% | 18.4% | 49.7% | 53.1% | 72.8% |
| jeebench | qwen-2.5-7b-instruct | 386 | 21.5% | 19.7% | 28.5% | 34.7% | 54.4% |

## 2. Checker solving alone (direct Q&A, no ESV structure, no voting)

| benchmark | model | n | accuracy |
|---|---|---|---|
| gsm8k | gemma-3-12b-it | 396 | **93.2%** |
| gsm8k | gemma-3-27b-it | 396 | **96.0%** |
| gsm8k | gpt-oss-120b | 396 | **98.0%** |
| gsm8k | gpt-oss-20b | 396 | **96.7%** |
| gsm8k | llama-3.1-8b-instruct | 396 | **74.0%** |
| gsm8k | llama-3.3-70b-instruct | 396 | **96.0%** |
| gsm8k | mistral-small-3.2-24b-instruct | 396 | **94.4%** |
| gsm8k | qwen3-14b | 396 | **96.7%** |
| math500 | gemma-3-12b-it | 488 | **81.8%** |
| math500 | gemma-3-27b-it | 488 | **88.9%** |
| math500 | gpt-oss-120b | 488 | **94.1%** |
| math500 | gpt-oss-20b | 488 | **95.3%** |
| math500 | llama-3.1-8b-instruct | 488 | **38.1%** |
| math500 | llama-3.3-70b-instruct | 488 | **77.3%** |
| math500 | mistral-small-3.2-24b-instruct | 488 | **77.3%** |
| math500 | qwen3-14b | 488 | **95.5%** |
| jeebench | gemma-3-12b-it | 386 | **43.8%** |
| jeebench | gemma-3-27b-it | 386 | **59.8%** |
| jeebench | gpt-oss-120b | 386 | **89.1%** |
| jeebench | gpt-oss-20b | 386 | **94.8%** |
| jeebench | llama-3.1-8b-instruct | 386 | **9.6%** |
| jeebench | llama-3.3-70b-instruct | 386 | **40.7%** |
| jeebench | mistral-small-3.2-24b-instruct | 386 | **47.4%** |
| jeebench | qwen3-14b | 386 | **87.3%** |

## 3. Selection methods, by benchmark x checker

Solver pool = every solver verified by that checker, pooled. `Lambda` is the
judge-select selection likelihood ratio. `Delta` is CVS minus CoT maj@4.

| benchmark | checker | solver pool | n | Lambda | licensed / attempted | CoT maj@4 | USC (own n) | ESV v3 | judge-select | **CVS** | **CVS - maj@4** | CVS vs judge (better/worse, p) | pass@4 | weak-vote share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-12b-it | gemma-3-4b-it, mistral-nemo | 792 | 5.2 | 60/79 (76%) | 86.2% | 87.6% (n=792) | 86.5% | 88.6% | **89.3%** | **+3.0** | 10/5, p=0.302 | 93.3% | 7% |
| gsm8k | gemma-3-27b-it | gemma-3-4b-it, mistral-nemo | 792 | 8.2 | 50/65 (77%) | 86.2% | 87.6% (n=792) | 85.9% | 90.4% | **90.9%** | **+4.7** | 7/3, p=0.344 | 93.3% | 7% |
| gsm8k | gpt-oss-120b | gemma-3-4b-it, mistral-nemo, qwen-2.5-7b-instruct | 1188 | 25.9 | 62/80 (78%) | 87.5% | 88.3% (n=1188) | 92.2% | 92.9% | **92.3%** | **+4.7** | 4/12, p=0.077 | 93.7% | 6% |
| gsm8k | gpt-oss-20b | gemma-3-4b-it, mistral-nemo | 792 | 19.4 | 49/59 (83%) | 86.2% | 87.6% (n=792) | 91.2% | 91.9% | **91.5%** | **+5.3** | 3/6, p=0.508 | 93.3% | 7% |
| gsm8k | llama-3.1-8b-instruct | gemma-3-4b-it, mistral-nemo | 792 | 1.5 | 18/88 (20%) | 86.2% | 87.6% (n=792) | 86.0% | 81.2% | **86.7%** | **+0.5** | 52/8, p=0.000 | 93.3% | 7% |
| gsm8k | mistral-small-3.2-24b-instruct | gemma-3-4b-it, mistral-nemo | 792 | 4.9 | 52/66 (79%) | 86.2% | 87.6% (n=792) | 86.1% | 88.3% | **88.9%** | **+2.7** | 8/3, p=0.227 | 93.3% | 7% |
| gsm8k | qwen3-14b | gemma-3-4b-it, mistral-nemo | 792 | 16.3 | 48/58 (83%) | 86.2% | 87.6% (n=792) | 90.8% | 92.2% | **91.8%** | **+5.6** | 3/6, p=0.508 | 93.3% | 7% |
| math500 | gemma-3-12b-it | gemma-3-4b-it, mistral-nemo | 976 | 5.3 | 171/191 (90%) | 56.8% | 57.9% (n=976) | 57.2% | 61.8% | **62.0%** | **+5.2** | 9/7, p=0.804 | 69.2% | 28% |
| math500 | gemma-3-27b-it | gemma-3-4b-it, mistral-nemo | 976 | 6.0 | 184/204 (90%) | 56.8% | 57.9% (n=976) | 57.1% | 63.4% | **63.4%** | **+6.7** | 8/8, p=1.000 | 69.2% | 28% |
| math500 | gpt-oss-120b | gemma-3-4b-it, mistral-nemo | 976 | 62.0 | 110/110 (100%) | 56.8% | 57.9% (n=976) | 63.0% | 66.8% | **66.8%** | **+10.0** | 0/0, p=1.000 | 69.2% | 28% |
| math500 | gpt-oss-20b | gemma-3-4b-it, mistral-nemo | 976 | 39.7 | 121/121 (100%) | 56.8% | 57.9% (n=976) | 63.2% | 66.5% | **66.5%** | **+9.7** | 0/0, p=1.000 | 69.2% | 28% |
| math500 | llama-3.1-8b-instruct | gemma-3-4b-it, mistral-nemo | 976 | 1.7 | 82/217 (38%) | 56.8% | 57.9% (n=976) | 56.5% | 53.1% | **56.9%** | **+0.1** | 56/19, p=0.000 | 69.2% | 28% |
| math500 | mistral-small-3.2-24b-instruct | gemma-3-4b-it, mistral-nemo | 976 | 3.7 | 219/246 (89%) | 56.8% | 57.9% (n=976) | 57.3% | 60.0% | **60.7%** | **+3.9** | 13/7, p=0.263 | 69.2% | 28% |
| math500 | qwen3-14b | gemma-3-4b-it, mistral-nemo | 976 | 24.8 | 115/127 (91%) | 56.8% | 57.9% (n=976) | 61.9% | 66.2% | **65.8%** | **+9.0** | 3/7, p=0.344 | 69.2% | 28% |
| jeebench | gemma-3-12b-it | gemma-3-4b-it, mistral-nemo | 772 | 2.0 | 124/271 (46%) | 24.0% | 22.0% (n=772) | 22.8% | 24.9% | **25.4%** | **+1.4** | 30/26, p=0.689 | 41.7% | 31% |
| jeebench | gemma-3-27b-it | gemma-3-4b-it, mistral-nemo | 772 | 1.8 | 163/318 (51%) | 24.0% | 22.0% (n=772) | 23.1% | 24.0% | **25.5%** | **+1.6** | 38/26, p=0.169 | 41.7% | 31% |
| jeebench | gemma-3-4b-it | mistral-nemo, qwen-2.5-7b-instruct | 772 | 1.5 | 171/404 (42%) | 25.5% | 14.2% (n=386) | 23.8% | 23.3% | **28.1%** | **+2.6** | 62/25, p=0.000 | 43.8% | 33% |
| jeebench | gpt-oss-120b | gemma-3-4b-it, mistral-nemo | 772 | 333.1 | 100/100 (100%) | 24.0% | 22.0% (n=772) | 27.5% | 36.7% | **36.7%** | **+12.7** | 0/0, p=1.000 | 41.7% | 31% |
| jeebench | gpt-oss-20b | gemma-3-4b-it, mistral-nemo | 772 | 62.2 | 98/98 (100%) | 24.0% | 22.0% (n=772) | 27.1% | 34.8% | **34.8%** | **+10.9** | 0/0, p=1.000 | 41.7% | 31% |
| jeebench | llama-3.1-8b-instruct | gemma-3-4b-it, mistral-nemo | 772 | 1.5 | 74/212 (35%) | 24.0% | 22.0% (n=772) | 22.3% | 22.5% | **24.2%** | **+0.3** | 32/19, p=0.092 | 41.7% | 31% |
| jeebench | mistral-nemo | gemma-3-4b-it, qwen-2.5-7b-instruct | 772 | 1.6 | 80/276 (29%) | 33.2% | 29.8% (n=386) | 29.4% | 30.7% | **34.8%** | **+1.7** | 64/32, p=0.001 | 52.3% | 24% |
| jeebench | mistral-small-3.2-24b-instruct | gemma-3-4b-it, mistral-nemo | 772 | 1.9 | 156/323 (48%) | 24.0% | 22.0% (n=772) | 23.8% | 24.7% | **25.5%** | **+1.6** | 39/33, p=0.556 | 41.7% | 31% |
| jeebench | qwen3-14b | gemma-3-4b-it, mistral-nemo | 772 | 8.8 | 159/159 (100%) | 24.0% | 22.0% (n=772) | 26.8% | 33.0% | **33.0%** | **+9.1** | 0/0, p=1.000 | 41.7% | 31% |

**USC caveat:** USC is skipped on gate-open instances in independent-checker
records, so it is joined from each solver's own self-check file. JEEBench's
`qwen-2.5-7b-instruct` has no self-check file, so USC in the two cross-checker
rows covers only the other solver in the pool and is NOT comparable to the
772-instance columns beside it.
