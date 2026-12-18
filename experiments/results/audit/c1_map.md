# C1 decision map

Offline re-scoring of stored records. `C1` asks whether verified selection is in
scope at all: a checker that already solves better than the pool's oracle ceiling
has nothing to harvest. Regimes:

- **voting wins** - the checker solves *worse* than plain maj@4. Selection is not
  needed; CVS only has to avoid breaking the vote. This is the weak-checker rescue.
- **CROSSOVER** - the checker sits between maj@4 and pass@4. Selection must earn its
  place, and the share of the oracle gap it must capture is given.
- **out of scope** - the checker solves at or above pass@4. Even a perfect selector
  loses. Report and exclude.

## Solver pool (the left-hand side of C1)

| benchmark | solver | n | CoT 1x | CoT maj@4 | pass@4 | oracle gap |
|---|---|---|---|---|---|---|
| gsm8k | gemma-3-4b-it | 396 | 85.9% | 88.9% | **93.2%** | +4.3 |
| gsm8k | mistral-nemo | 396 | 77.3% | 83.6% | **93.4%** | +9.8 |
| math500 | gemma-3-4b-it | 488 | 65.8% | 68.0% | **77.3%** | +9.2 |
| math500 | mistral-nemo | 488 | 38.9% | 45.7% | **60.2%** | +14.5 |
| jeebench | gemma-3-4b-it | 386 | 28.0% | 31.6% | **50.5%** | +18.9 |
| jeebench | mistral-nemo | 386 | 12.4% | 16.3% | **33.2%** | +16.8 |

## Checkers solving alone (the right-hand side of C1)

| checker | gsm8k | math500 | jeebench | readable (min) |
|---|---|---|---|---|
| gemma-3-12b-it | 93.2% | 81.8% | 43.8% | 97.2% |
| gemma-3-27b-it | 96.0% | 88.9% | 59.8% | 98.7% |
| gpt-oss-120b | 98.0% | 94.1% | 89.1% | 93.0% |
| gpt-oss-20b | 96.7% | 95.3% | 94.8% | 100.0% |
| llama-3.1-8b-instruct | 74.0% | 38.1% | 9.6% | 56.5% |
| mistral-small-3.2-24b-instruct | 94.4% | 77.3% | 47.4% | 99.2% |
| qwen3-14b | 96.7% | 95.5% | 87.3% | 96.6% |

## The map

| benchmark | checker | solver | checker solves | maj@4 | pass@4 | regime | needs |
|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-12b-it | gemma-3-4b-it | 93.2% | 88.9% | 93.2% | out of scope | impossible |
| gsm8k | gemma-3-12b-it | mistral-nemo | 93.2% | 83.6% | 93.4% | **CROSSOVER** | 97% of gap |
| gsm8k | gemma-3-27b-it | gemma-3-4b-it | 96.0% | 88.9% | 93.2% | out of scope | impossible |
| gsm8k | gemma-3-27b-it | mistral-nemo | 96.0% | 83.6% | 93.4% | out of scope | impossible |
| gsm8k | gpt-oss-120b | gemma-3-4b-it | 98.0% | 88.9% | 93.2% | out of scope | impossible |
| gsm8k | gpt-oss-120b | mistral-nemo | 98.0% | 83.6% | 93.4% | out of scope | impossible |
| gsm8k | gpt-oss-20b | gemma-3-4b-it | 96.7% | 88.9% | 93.2% | out of scope | impossible |
| gsm8k | gpt-oss-20b | mistral-nemo | 96.7% | 83.6% | 93.4% | out of scope | impossible |
| gsm8k | llama-3.1-8b-instruct | gemma-3-4b-it | 74.0% | 88.9% | 93.2% | voting wins | - |
| gsm8k | llama-3.1-8b-instruct | mistral-nemo | 74.0% | 83.6% | 93.4% | voting wins | - |
| gsm8k | mistral-small-3.2-24b-instruct | gemma-3-4b-it | 94.4% | 88.9% | 93.2% | out of scope | impossible |
| gsm8k | mistral-small-3.2-24b-instruct | mistral-nemo | 94.4% | 83.6% | 93.4% | out of scope | impossible |
| gsm8k | qwen3-14b | gemma-3-4b-it | 96.7% | 88.9% | 93.2% | out of scope | impossible |
| gsm8k | qwen3-14b | mistral-nemo | 96.7% | 83.6% | 93.4% | out of scope | impossible |
| math500 | gemma-3-12b-it | gemma-3-4b-it | 81.8% | 68.0% | 77.3% | out of scope | impossible |
| math500 | gemma-3-12b-it | mistral-nemo | 81.8% | 45.7% | 60.2% | out of scope | impossible |
| math500 | gemma-3-27b-it | gemma-3-4b-it | 88.9% | 68.0% | 77.3% | out of scope | impossible |
| math500 | gemma-3-27b-it | mistral-nemo | 88.9% | 45.7% | 60.2% | out of scope | impossible |
| math500 | gpt-oss-120b | gemma-3-4b-it | 94.1% | 68.0% | 77.3% | out of scope | impossible |
| math500 | gpt-oss-120b | mistral-nemo | 94.1% | 45.7% | 60.2% | out of scope | impossible |
| math500 | gpt-oss-20b | gemma-3-4b-it | 95.3% | 68.0% | 77.3% | out of scope | impossible |
| math500 | gpt-oss-20b | mistral-nemo | 95.3% | 45.7% | 60.2% | out of scope | impossible |
| math500 | llama-3.1-8b-instruct | gemma-3-4b-it | 38.1% | 68.0% | 77.3% | voting wins | - |
| math500 | llama-3.1-8b-instruct | mistral-nemo | 38.1% | 45.7% | 60.2% | voting wins | - |
| math500 | mistral-small-3.2-24b-instruct | gemma-3-4b-it | 77.3% | 68.0% | 77.3% | out of scope | impossible |
| math500 | mistral-small-3.2-24b-instruct | mistral-nemo | 77.3% | 45.7% | 60.2% | out of scope | impossible |
| math500 | qwen3-14b | gemma-3-4b-it | 95.5% | 68.0% | 77.3% | out of scope | impossible |
| math500 | qwen3-14b | mistral-nemo | 95.5% | 45.7% | 60.2% | out of scope | impossible |
| jeebench | gemma-3-12b-it | gemma-3-4b-it | 43.8% | 31.6% | 50.5% | **CROSSOVER** | 64% of gap |
| jeebench | gemma-3-12b-it | mistral-nemo | 43.8% | 16.3% | 33.2% | out of scope | impossible |
| jeebench | gemma-3-27b-it | gemma-3-4b-it | 59.8% | 31.6% | 50.5% | out of scope | impossible |
| jeebench | gemma-3-27b-it | mistral-nemo | 59.8% | 16.3% | 33.2% | out of scope | impossible |
| jeebench | gpt-oss-120b | gemma-3-4b-it | 89.1% | 31.6% | 50.5% | out of scope | impossible |
| jeebench | gpt-oss-120b | mistral-nemo | 89.1% | 16.3% | 33.2% | out of scope | impossible |
| jeebench | gpt-oss-20b | gemma-3-4b-it | 94.8% | 31.6% | 50.5% | out of scope | impossible |
| jeebench | gpt-oss-20b | mistral-nemo | 94.8% | 16.3% | 33.2% | out of scope | impossible |
| jeebench | llama-3.1-8b-instruct | gemma-3-4b-it | 9.6% | 31.6% | 50.5% | voting wins | - |
| jeebench | llama-3.1-8b-instruct | mistral-nemo | 9.6% | 16.3% | 33.2% | voting wins | - |
| jeebench | mistral-small-3.2-24b-instruct | gemma-3-4b-it | 47.4% | 31.6% | 50.5% | **CROSSOVER** | 84% of gap |
| jeebench | mistral-small-3.2-24b-instruct | mistral-nemo | 47.4% | 16.3% | 33.2% | out of scope | impossible |
| jeebench | qwen3-14b | gemma-3-4b-it | 87.3% | 31.6% | 50.5% | out of scope | impossible |
| jeebench | qwen3-14b | mistral-nemo | 87.3% | 16.3% | 33.2% | out of scope | impossible |

**Tally:** voting wins 6, CROSSOVER 3, out of scope 33 (of 42 cells).
