# C1 decision map (k = 8)

Offline re-scoring of stored records. `C1` asks whether verified selection is in
scope at all: a checker that already solves better than the pool's oracle ceiling
has nothing to harvest. Regimes:

- **voting wins** - the checker solves *worse* than plain maj@8. Selection is not
  needed; CVS only has to avoid breaking the vote. This is the weak-checker rescue.
- **CROSSOVER** - the checker sits between maj@8 and pass@8. Selection must earn its
  place, and the share of the oracle gap it must capture is given.
- **out of scope** - the checker solves at or above pass@8. Even a perfect selector
  loses. Report and exclude.

## Solver pool (the left-hand side of C1)

| benchmark | solver | n | CoT 1x | CoT maj@8 | pass@8 | oracle gap | maj@4 (ref) | pass@4 (ref) |
|---|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-4b-it | 396 | 85.9% | 90.4% | **96.2%** | +5.8 | 88.9% | 93.2% |
| gsm8k | mistral-nemo | 396 | 77.3% | 88.1% | **95.7%** | +7.6 | 83.6% | 93.4% |
| gsm8k | granite-4.2-8b | 396 | 93.9% | 94.9% | **97.0%** | +2.0 | 95.2% | 96.7% |
| gsm8k | phi-4 | 396 | 95.2% | 95.5% | **98.0%** | +2.5 | 95.7% | 97.0% |
| math500 | gemma-3-4b-it | 488 | 65.8% | 69.5% | **83.0%** | +13.5 | 68.0% | 77.3% |
| math500 | mistral-nemo | 488 | 38.9% | 50.2% | **69.3%** | +19.1 | 45.7% | 60.2% |
| math500 | granite-4.2-8b | 488 | 95.7% | 98.8% | **99.0%** | +0.2 | 98.4% | 98.8% |
| math500 | phi-4 | 488 | 82.8% | 86.5% | **91.8%** | +5.3 | 84.8% | 89.8% |
| jeebench | gemma-3-4b-it | 386 | 28.0% | 33.9% | **63.0%** | +29.0 | 31.6% | 50.5% |
| jeebench | mistral-nemo | 386 | 12.4% | 17.6% | **46.6%** | +29.0 | 16.3% | 33.2% |
| jeebench | granite-4.2-8b | 386 | 86.0% | 94.0% | **97.9%** | +3.9 | 92.5% | 96.6% |
| jeebench | phi-4 | 386 | 49.7% | 54.4% | **81.6%** | +27.2 | 53.1% | 72.8% |

## Checkers solving alone (the right-hand side of C1)

| checker | gsm8k | math500 | jeebench | readable (min) |
|---|---|---|---|---|
| gemma-3-12b-it | 93.2% | 81.8% | 43.8% | 97.2% |
| gemma-3-27b-it | 96.0% | 88.9% | 59.8% | 98.7% |
| gpt-oss-120b | 98.0% | 94.1% | 89.1% | 93.0% |
| gpt-oss-20b | 96.7% | 95.3% | 94.8% | 100.0% |
| llama-3.1-8b-instruct | 74.0% | 38.1% | 9.6% | 56.5% |
| llama-3.3-70b-instruct | 96.0% | 77.3% | 40.7% | 99.5% |
| mistral-small-3.2-24b-instruct | 94.4% | 77.3% | 47.4% | 99.2% |
| qwen3-14b | 96.7% | 95.5% | 87.3% | 96.6% |

## The map

| benchmark | checker | solver | checker solves | maj@8 | pass@8 | regime | needs |
|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-12b-it | gemma-3-4b-it | 93.2% | 90.4% | 96.2% | **CROSSOVER** | 48% of gap |
| gsm8k | gemma-3-12b-it | mistral-nemo | 93.2% | 88.1% | 95.7% | **CROSSOVER** | 67% of gap |
| gsm8k | gemma-3-12b-it | granite-4.2-8b | 93.2% | 94.9% | 97.0% | voting wins | - |
| gsm8k | gemma-3-12b-it | phi-4 | 93.2% | 95.5% | 98.0% | voting wins | - |
| gsm8k | gemma-3-27b-it | gemma-3-4b-it | 96.0% | 90.4% | 96.2% | **CROSSOVER** | 96% of gap |
| gsm8k | gemma-3-27b-it | mistral-nemo | 96.0% | 88.1% | 95.7% | out of scope | impossible |
| gsm8k | gemma-3-27b-it | granite-4.2-8b | 96.0% | 94.9% | 97.0% | **CROSSOVER** | 50% of gap |
| gsm8k | gemma-3-27b-it | phi-4 | 96.0% | 95.5% | 98.0% | **CROSSOVER** | 20% of gap |
| gsm8k | gpt-oss-120b | gemma-3-4b-it | 98.0% | 90.4% | 96.2% | out of scope | impossible |
| gsm8k | gpt-oss-120b | mistral-nemo | 98.0% | 88.1% | 95.7% | out of scope | impossible |
| gsm8k | gpt-oss-120b | granite-4.2-8b | 98.0% | 94.9% | 97.0% | out of scope | impossible |
| gsm8k | gpt-oss-120b | phi-4 | 98.0% | 95.5% | 98.0% | out of scope | impossible |
| gsm8k | gpt-oss-20b | gemma-3-4b-it | 96.7% | 90.4% | 96.2% | out of scope | impossible |
| gsm8k | gpt-oss-20b | mistral-nemo | 96.7% | 88.1% | 95.7% | out of scope | impossible |
| gsm8k | gpt-oss-20b | granite-4.2-8b | 96.7% | 94.9% | 97.0% | **CROSSOVER** | 88% of gap |
| gsm8k | gpt-oss-20b | phi-4 | 96.7% | 95.5% | 98.0% | **CROSSOVER** | 50% of gap |
| gsm8k | llama-3.1-8b-instruct | gemma-3-4b-it | 74.0% | 90.4% | 96.2% | voting wins | - |
| gsm8k | llama-3.1-8b-instruct | mistral-nemo | 74.0% | 88.1% | 95.7% | voting wins | - |
| gsm8k | llama-3.1-8b-instruct | granite-4.2-8b | 74.0% | 94.9% | 97.0% | voting wins | - |
| gsm8k | llama-3.1-8b-instruct | phi-4 | 74.0% | 95.5% | 98.0% | voting wins | - |
| gsm8k | llama-3.3-70b-instruct | gemma-3-4b-it | 96.0% | 90.4% | 96.2% | **CROSSOVER** | 96% of gap |
| gsm8k | llama-3.3-70b-instruct | mistral-nemo | 96.0% | 88.1% | 95.7% | out of scope | impossible |
| gsm8k | llama-3.3-70b-instruct | granite-4.2-8b | 96.0% | 94.9% | 97.0% | **CROSSOVER** | 50% of gap |
| gsm8k | llama-3.3-70b-instruct | phi-4 | 96.0% | 95.5% | 98.0% | **CROSSOVER** | 20% of gap |
| gsm8k | mistral-small-3.2-24b-instruct | gemma-3-4b-it | 94.4% | 90.4% | 96.2% | **CROSSOVER** | 70% of gap |
| gsm8k | mistral-small-3.2-24b-instruct | mistral-nemo | 94.4% | 88.1% | 95.7% | **CROSSOVER** | 83% of gap |
| gsm8k | mistral-small-3.2-24b-instruct | granite-4.2-8b | 94.4% | 94.9% | 97.0% | voting wins | - |
| gsm8k | mistral-small-3.2-24b-instruct | phi-4 | 94.4% | 95.5% | 98.0% | voting wins | - |
| gsm8k | qwen3-14b | gemma-3-4b-it | 96.7% | 90.4% | 96.2% | out of scope | impossible |
| gsm8k | qwen3-14b | mistral-nemo | 96.7% | 88.1% | 95.7% | out of scope | impossible |
| gsm8k | qwen3-14b | granite-4.2-8b | 96.7% | 94.9% | 97.0% | **CROSSOVER** | 88% of gap |
| gsm8k | qwen3-14b | phi-4 | 96.7% | 95.5% | 98.0% | **CROSSOVER** | 50% of gap |
| math500 | gemma-3-12b-it | gemma-3-4b-it | 81.8% | 69.5% | 83.0% | **CROSSOVER** | 91% of gap |
| math500 | gemma-3-12b-it | mistral-nemo | 81.8% | 50.2% | 69.3% | out of scope | impossible |
| math500 | gemma-3-12b-it | granite-4.2-8b | 81.8% | 98.8% | 99.0% | voting wins | - |
| math500 | gemma-3-12b-it | phi-4 | 81.8% | 86.5% | 91.8% | voting wins | - |
| math500 | gemma-3-27b-it | gemma-3-4b-it | 88.9% | 69.5% | 83.0% | out of scope | impossible |
| math500 | gemma-3-27b-it | mistral-nemo | 88.9% | 50.2% | 69.3% | out of scope | impossible |
| math500 | gemma-3-27b-it | granite-4.2-8b | 88.9% | 98.8% | 99.0% | voting wins | - |
| math500 | gemma-3-27b-it | phi-4 | 88.9% | 86.5% | 91.8% | **CROSSOVER** | 46% of gap |
| math500 | gpt-oss-120b | gemma-3-4b-it | 94.1% | 69.5% | 83.0% | out of scope | impossible |
| math500 | gpt-oss-120b | mistral-nemo | 94.1% | 50.2% | 69.3% | out of scope | impossible |
| math500 | gpt-oss-120b | granite-4.2-8b | 94.1% | 98.8% | 99.0% | voting wins | - |
| math500 | gpt-oss-120b | phi-4 | 94.1% | 86.5% | 91.8% | out of scope | impossible |
| math500 | gpt-oss-20b | gemma-3-4b-it | 95.3% | 69.5% | 83.0% | out of scope | impossible |
| math500 | gpt-oss-20b | mistral-nemo | 95.3% | 50.2% | 69.3% | out of scope | impossible |
| math500 | gpt-oss-20b | granite-4.2-8b | 95.3% | 98.8% | 99.0% | voting wins | - |
| math500 | gpt-oss-20b | phi-4 | 95.3% | 86.5% | 91.8% | out of scope | impossible |
| math500 | llama-3.1-8b-instruct | gemma-3-4b-it | 38.1% | 69.5% | 83.0% | voting wins | - |
| math500 | llama-3.1-8b-instruct | mistral-nemo | 38.1% | 50.2% | 69.3% | voting wins | - |
| math500 | llama-3.1-8b-instruct | granite-4.2-8b | 38.1% | 98.8% | 99.0% | voting wins | - |
| math500 | llama-3.1-8b-instruct | phi-4 | 38.1% | 86.5% | 91.8% | voting wins | - |
| math500 | llama-3.3-70b-instruct | gemma-3-4b-it | 77.3% | 69.5% | 83.0% | **CROSSOVER** | 58% of gap |
| math500 | llama-3.3-70b-instruct | mistral-nemo | 77.3% | 50.2% | 69.3% | out of scope | impossible |
| math500 | llama-3.3-70b-instruct | granite-4.2-8b | 77.3% | 98.8% | 99.0% | voting wins | - |
| math500 | llama-3.3-70b-instruct | phi-4 | 77.3% | 86.5% | 91.8% | voting wins | - |
| math500 | mistral-small-3.2-24b-instruct | gemma-3-4b-it | 77.3% | 69.5% | 83.0% | **CROSSOVER** | 58% of gap |
| math500 | mistral-small-3.2-24b-instruct | mistral-nemo | 77.3% | 50.2% | 69.3% | out of scope | impossible |
| math500 | mistral-small-3.2-24b-instruct | granite-4.2-8b | 77.3% | 98.8% | 99.0% | voting wins | - |
| math500 | mistral-small-3.2-24b-instruct | phi-4 | 77.3% | 86.5% | 91.8% | voting wins | - |
| math500 | qwen3-14b | gemma-3-4b-it | 95.5% | 69.5% | 83.0% | out of scope | impossible |
| math500 | qwen3-14b | mistral-nemo | 95.5% | 50.2% | 69.3% | out of scope | impossible |
| math500 | qwen3-14b | granite-4.2-8b | 95.5% | 98.8% | 99.0% | voting wins | - |
| math500 | qwen3-14b | phi-4 | 95.5% | 86.5% | 91.8% | out of scope | impossible |
| jeebench | gemma-3-12b-it | gemma-3-4b-it | 43.8% | 33.9% | 63.0% | **CROSSOVER** | 34% of gap |
| jeebench | gemma-3-12b-it | mistral-nemo | 43.8% | 17.6% | 46.6% | **CROSSOVER** | 90% of gap |
| jeebench | gemma-3-12b-it | granite-4.2-8b | 43.8% | 94.0% | 97.9% | voting wins | - |
| jeebench | gemma-3-12b-it | phi-4 | 43.8% | 54.4% | 81.6% | voting wins | - |
| jeebench | gemma-3-27b-it | gemma-3-4b-it | 59.8% | 33.9% | 63.0% | **CROSSOVER** | 89% of gap |
| jeebench | gemma-3-27b-it | mistral-nemo | 59.8% | 17.6% | 46.6% | out of scope | impossible |
| jeebench | gemma-3-27b-it | granite-4.2-8b | 59.8% | 94.0% | 97.9% | voting wins | - |
| jeebench | gemma-3-27b-it | phi-4 | 59.8% | 54.4% | 81.6% | **CROSSOVER** | 20% of gap |
| jeebench | gpt-oss-120b | gemma-3-4b-it | 89.1% | 33.9% | 63.0% | out of scope | impossible |
| jeebench | gpt-oss-120b | mistral-nemo | 89.1% | 17.6% | 46.6% | out of scope | impossible |
| jeebench | gpt-oss-120b | granite-4.2-8b | 89.1% | 94.0% | 97.9% | voting wins | - |
| jeebench | gpt-oss-120b | phi-4 | 89.1% | 54.4% | 81.6% | out of scope | impossible |
| jeebench | gpt-oss-20b | gemma-3-4b-it | 94.8% | 33.9% | 63.0% | out of scope | impossible |
| jeebench | gpt-oss-20b | mistral-nemo | 94.8% | 17.6% | 46.6% | out of scope | impossible |
| jeebench | gpt-oss-20b | granite-4.2-8b | 94.8% | 94.0% | 97.9% | **CROSSOVER** | 20% of gap |
| jeebench | gpt-oss-20b | phi-4 | 94.8% | 54.4% | 81.6% | out of scope | impossible |
| jeebench | llama-3.1-8b-instruct | gemma-3-4b-it | 9.6% | 33.9% | 63.0% | voting wins | - |
| jeebench | llama-3.1-8b-instruct | mistral-nemo | 9.6% | 17.6% | 46.6% | voting wins | - |
| jeebench | llama-3.1-8b-instruct | granite-4.2-8b | 9.6% | 94.0% | 97.9% | voting wins | - |
| jeebench | llama-3.1-8b-instruct | phi-4 | 9.6% | 54.4% | 81.6% | voting wins | - |
| jeebench | llama-3.3-70b-instruct | gemma-3-4b-it | 40.7% | 33.9% | 63.0% | **CROSSOVER** | 23% of gap |
| jeebench | llama-3.3-70b-instruct | mistral-nemo | 40.7% | 17.6% | 46.6% | **CROSSOVER** | 79% of gap |
| jeebench | llama-3.3-70b-instruct | granite-4.2-8b | 40.7% | 94.0% | 97.9% | voting wins | - |
| jeebench | llama-3.3-70b-instruct | phi-4 | 40.7% | 54.4% | 81.6% | voting wins | - |
| jeebench | mistral-small-3.2-24b-instruct | gemma-3-4b-it | 47.4% | 33.9% | 63.0% | **CROSSOVER** | 46% of gap |
| jeebench | mistral-small-3.2-24b-instruct | mistral-nemo | 47.4% | 17.6% | 46.6% | out of scope | impossible |
| jeebench | mistral-small-3.2-24b-instruct | granite-4.2-8b | 47.4% | 94.0% | 97.9% | voting wins | - |
| jeebench | mistral-small-3.2-24b-instruct | phi-4 | 47.4% | 54.4% | 81.6% | voting wins | - |
| jeebench | qwen3-14b | gemma-3-4b-it | 87.3% | 33.9% | 63.0% | out of scope | impossible |
| jeebench | qwen3-14b | mistral-nemo | 87.3% | 17.6% | 46.6% | out of scope | impossible |
| jeebench | qwen3-14b | granite-4.2-8b | 87.3% | 94.0% | 97.9% | voting wins | - |
| jeebench | qwen3-14b | phi-4 | 87.3% | 54.4% | 81.6% | out of scope | impossible |

**Tally:** voting wins 35, CROSSOVER 26, out of scope 35 (of 96 cells).
