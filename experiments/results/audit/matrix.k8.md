# Combined results matrix (k = 8)

Offline re-scoring of stored records; no model calls. `CVS` = the checker's
free-form judge-select pick committed only where Eq. (2) licenses overturning
the vote majority; elsewhere the majority stands. Bars and Lambda fitted per
benchmark over all pairs (`all` mode).

## 1. Solver baselines (no checker involved)

| benchmark | solver | n | DQA (1 sample) | DQA maj@8 | CoT (1 sample) | CoT maj@8 | pass@8 (CoT) | CoT maj@4 (ref) | pass@4 (ref) |
|---|---|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-4b-it | 396 | 7.1% | 7.3% | 85.9% | 90.4% | 96.2% | 88.9% | 93.2% |
| gsm8k | granite-4.2-8b | 396 | 18.2% | 19.2% | 93.9% | 94.9% | 97.0% | 95.2% | 96.7% |
| gsm8k | mistral-nemo | 396 | 9.1% | 11.1% | 77.3% | 88.1% | 95.7% | 83.6% | 93.4% |
| gsm8k | phi-4 | 396 | 27.5% | 27.3% | 95.2% | 95.5% | 98.0% | 95.7% | 97.0% |
| math500 | gemma-3-4b-it | 488 | 9.6% | 9.4% | 65.8% | 69.5% | 83.0% | 68.0% | 77.3% |
| math500 | granite-4.2-8b | 488 | 25.6% | 29.1% | 95.7% | 98.8% | 99.0% | 98.4% | 98.8% |
| math500 | mistral-nemo | 488 | 8.8% | 12.5% | 38.9% | 50.2% | 69.3% | 45.7% | 60.2% |
| math500 | phi-4 | 488 | 25.6% | 27.0% | 82.8% | 86.5% | 91.8% | 84.8% | 89.8% |
| jeebench | gemma-3-4b-it | 386 | 11.9% | 13.2% | 28.0% | 33.9% | 63.0% | 31.6% | 50.5% |
| jeebench | granite-4.2-8b | 386 | 16.1% | 15.8% | 86.0% | 94.0% | 97.9% | 92.5% | 96.6% |
| jeebench | mistral-nemo | 386 | 12.2% | 13.5% | 12.4% | 17.6% | 46.6% | 16.3% | 33.2% |
| jeebench | phi-4 | 386 | 17.9% | 18.7% | 49.7% | 54.4% | 81.6% | 53.1% | 72.8% |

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
judge-select selection likelihood ratio. `Delta` is CVS minus CoT maj@8.

| benchmark | checker | solver pool | n | Lambda | licensed / attempted | CoT maj@8 | USC (own n) | ESV v3 | judge-select | **CVS** | **CVS - maj@8** | CVS vs judge (better/worse, p) | pass@8 | weak-vote share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-12b-it | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 5.7 | 19/113 (17%) | 92.2% | 91.9% (n=1584) | 90.7% | 91.0% | **92.6%** | **+0.4** | 55/30, p=0.009 | 96.7% | 4% |
| gsm8k | gemma-3-27b-it | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 7.5 | 29/84 (35%) | 92.2% | 91.9% (n=1584) | 90.9% | 92.4% | **92.6%** | **+0.3** | 23/21, p=0.880 | 96.7% | 4% |
| gsm8k | gemma-3-4b-it | granite-4.2-8b, mistral-nemo, phi-4 | 1188 | 2.6 | 9/115 (8%) | 92.8% | 92.7% (n=1188) | 89.4% | 88.2% | **93.1%** | **+0.3** | 73/15, p=0.000 | 96.9% | 4% |
| gsm8k | gpt-oss-120b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 20.1 | 45/83 (54%) | 92.2% | 91.9% (n=1584) | 94.4% | 94.8% | **94.2%** | **+2.0** | 13/23, p=0.132 | 96.7% | 4% |
| gsm8k | gpt-oss-20b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 14.1 | 42/85 (49%) | 92.2% | 91.9% (n=1584) | 94.4% | 94.4% | **93.8%** | **+1.6** | 14/24, p=0.143 | 96.7% | 4% |
| gsm8k | granite-4.2-8b | gemma-3-4b-it, mistral-nemo, phi-4 | 1188 | 16.8 | 37/71 (52%) | 91.3% | 90.8% (n=1188) | 92.2% | 93.6% | **92.9%** | **+1.6** | 12/20, p=0.215 | 96.6% | 5% |
| gsm8k | llama-3.1-8b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 2.7 | 17/156 (11%) | 92.2% | 91.9% (n=1584) | 91.1% | 87.4% | **92.3%** | **+0.1** | 96/19, p=0.000 | 96.7% | 4% |
| gsm8k | llama-3.3-70b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 6.2 | 23/113 (20%) | 92.2% | 91.9% (n=1584) | 89.8% | 91.6% | **92.7%** | **+0.5** | 47/29, p=0.050 | 96.7% | 4% |
| gsm8k | mistral-nemo | gemma-3-4b-it, granite-4.2-8b, phi-4 | 1188 | 2.2 | 8/62 (13%) | 93.6% | 93.4% (n=1188) | 90.7% | 91.3% | **93.9%** | **+0.3** | 38/8, p=0.000 | 97.1% | 2% |
| gsm8k | mistral-small-3.2-24b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 6.0 | 21/111 (19%) | 92.2% | 91.9% (n=1584) | 90.7% | 91.5% | **92.6%** | **+0.4** | 49/31, p=0.057 | 96.7% | 4% |
| gsm8k | phi-4 | gemma-3-4b-it, granite-4.2-8b, mistral-nemo | 1188 | 6.7 | 22/88 (25%) | 91.2% | 90.5% (n=1188) | 89.2% | 90.7% | **91.8%** | **+0.7** | 33/20, p=0.098 | 96.3% | 5% |
| gsm8k | qwen3-14b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1584 | 13.6 | 43/79 (54%) | 92.2% | 91.9% (n=1584) | 93.8% | 94.3% | **93.6%** | **+1.3** | 10/22, p=0.050 | 96.7% | 4% |
| math500 | gemma-3-12b-it | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 6.7 | 184/308 (60%) | 76.2% | 75.5% (n=1952) | 74.4% | 76.5% | **78.6%** | **+2.4** | 64/23, p=0.000 | 85.8% | 19% |
| math500 | gemma-3-27b-it | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 6.5 | 213/347 (61%) | 76.2% | 75.5% (n=1952) | 73.5% | 76.6% | **78.7%** | **+2.5** | 69/29, p=0.000 | 85.8% | 19% |
| math500 | gemma-3-4b-it | granite-4.2-8b, mistral-nemo, phi-4 | 1464 | 2.9 | 80/349 (23%) | 78.5% | 77.5% (n=1464) | 74.2% | 71.4% | **78.7%** | **+0.2** | 137/30, p=0.000 | 86.7% | 20% |
| math500 | gpt-oss-120b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 89.8 | 164/172 (95%) | 76.2% | 75.5% (n=1952) | 80.7% | 83.7% | **83.6%** | **+7.4** | 3/4, p=1.000 | 85.8% | 19% |
| math500 | gpt-oss-20b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 56.3 | 178/185 (96%) | 76.2% | 75.5% (n=1952) | 80.2% | 83.5% | **83.5%** | **+7.3** | 4/3, p=1.000 | 85.8% | 19% |
| math500 | granite-4.2-8b | gemma-3-4b-it, mistral-nemo, phi-4 | 1464 | 100.1 | 148/152 (97%) | 68.7% | 68.0% (n=1464) | 70.8% | 77.9% | **77.8%** | **+9.1** | 1/2, p=1.000 | 81.4% | 25% |
| math500 | llama-3.1-8b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 2.8 | 72/459 (16%) | 76.2% | 75.5% (n=1952) | 72.3% | 70.1% | **76.7%** | **+0.5** | 171/41, p=0.000 | 85.8% | 19% |
| math500 | llama-3.3-70b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 4.9 | 192/369 (52%) | 76.2% | 75.5% (n=1952) | 73.1% | 74.2% | **77.4%** | **+1.2** | 94/31, p=0.000 | 85.8% | 19% |
| math500 | mistral-nemo | gemma-3-4b-it, granite-4.2-8b, phi-4 | 1464 | 2.6 | 51/210 (24%) | 84.9% | 84.3% (n=1464) | 79.3% | 80.7% | **85.5%** | **+0.5** | 85/15, p=0.000 | 91.3% | 9% |
| math500 | mistral-small-3.2-24b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 5.3 | 202/371 (54%) | 76.2% | 75.5% (n=1952) | 74.0% | 74.9% | **77.2%** | **+1.0** | 80/36, p=0.000 | 85.8% | 19% |
| math500 | phi-4 | gemma-3-4b-it, granite-4.2-8b, mistral-nemo | 1462 | 5.1 | 209/340 (61%) | 72.9% | 72.2% (n=1462) | 69.6% | 72.2% | **74.6%** | **+1.7** | 58/22, p=0.000 | 83.7% | 22% |
| math500 | qwen3-14b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1952 | 28.5 | 174/206 (84%) | 76.2% | 75.5% (n=1952) | 78.9% | 82.6% | **82.5%** | **+6.2** | 11/14, p=0.690 | 85.8% | 19% |
| jeebench | gemma-3-12b-it | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 2.7 | 181/580 (31%) | 50.0% | 49.0% (n=1535) | 46.6% | 45.3% | **50.7%** | **+0.6** | 149/66, p=0.000 | 72.3% | 28% |
| jeebench | gemma-3-27b-it | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 2.3 | 157/640 (25%) | 50.0% | 49.0% (n=1535) | 45.2% | 44.1% | **50.4%** | **+0.4** | 172/75, p=0.000 | 72.3% | 28% |
| jeebench | gemma-3-4b-it | granite-4.2-8b, mistral-nemo, phi-4 | 1157 | 1.5 | 39/513 (8%) | 55.4% | 55.7% (n=1149) | 48.0% | 44.9% | **56.0%** | **+0.6** | 174/46, p=0.000 | 75.5% | 28% |
| jeebench | gpt-oss-120b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 114.2 | 288/288 (100%) | 50.0% | 49.0% (n=1535) | 56.4% | 66.6% | **66.6%** | **+16.5** | 0/0, p=1.000 | 72.3% | 28% |
| jeebench | gpt-oss-20b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 46.5 | 290/301 (96%) | 50.0% | 49.0% (n=1535) | 55.2% | 65.1% | **65.3%** | **+15.3** | 7/4, p=0.549 | 72.3% | 28% |
| jeebench | granite-4.2-8b | gemma-3-4b-it, mistral-nemo, phi-4 | 1158 | 43.7 | 211/211 (100%) | 35.3% | 34.2% (n=1150) | 36.7% | 50.0% | **50.0%** | **+14.7** | 0/0, p=1.000 | 63.6% | 37% |
| jeebench | llama-3.1-8b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 2.0 | 121/586 (21%) | 50.0% | 49.0% (n=1535) | 46.8% | 44.1% | **50.1%** | **+0.1** | 154/61, p=0.000 | 72.3% | 28% |
| jeebench | llama-3.3-70b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 2.5 | 187/589 (32%) | 50.0% | 49.0% (n=1535) | 44.7% | 45.2% | **50.9%** | **+0.8** | 151/64, p=0.000 | 72.3% | 28% |
| jeebench | mistral-nemo | gemma-3-4b-it, granite-4.2-8b, phi-4 | 1157 | 2.0 | 73/401 (18%) | 60.8% | 59.6% (n=1149) | 51.8% | 52.5% | **60.8%** | -0.1 | 141/45, p=0.000 | 80.8% | 20% |
| jeebench | mistral-small-3.2-24b-instruct | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 2.5 | 184/630 (29%) | 50.0% | 49.0% (n=1535) | 47.1% | 45.2% | **50.9%** | **+0.9** | 159/71, p=0.000 | 72.3% | 28% |
| jeebench | phi-4 | gemma-3-4b-it, granite-4.2-8b, mistral-nemo | 1154 | 2.3 | 143/570 (25%) | 48.6% | 46.6% (n=1154) | 42.8% | 44.5% | **49.5%** | **+0.9** | 127/70, p=0.000 | 69.2% | 29% |
| jeebench | qwen3-14b | gemma-3-4b-it, granite-4.2-8b, mistral-nemo, phi-4 | 1543 | 9.4 | 325/391 (83%) | 50.0% | 49.0% (n=1535) | 52.0% | 57.2% | **58.2%** | **+8.2** | 34/19, p=0.053 | 72.3% | 28% |

**USC caveat:** USC is skipped on gate-open instances in independent-checker
records, so it is joined from each solver's own self-check file. JEEBench's
`qwen-2.5-7b-instruct` has no self-check file, so USC in the two cross-checker
rows covers only the other solver in the pool and is NOT comparable to the
772-instance columns beside it.
