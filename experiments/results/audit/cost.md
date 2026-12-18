# Cost per 1,000 instances (USD, OpenRouter list prices as of 2026-12-17)

`CVS` is charged exactly what judge-select is charged: the threshold is applied offline to
picks already made, so the gate itself costs nothing. `checker alone` buys no solver samples.
Every figure is an upper bound: a provider routing to a cheaper endpoint pays less.

## gsm8k

| checker | n | gate open | maj@4 | USC | ESV v3 | judge-select / **CVS** | **checker alone** |
|---|---|---|---|---|---|---|---|
| gemma-3-12b-it | 792 | 30% | $0.16 | $0.18 | $0.24 | **$0.19** | **$0.06** |
| gemma-3-27b-it | 792 | 30% | $0.16 | $0.18 | $0.26 | **$0.20** | **$0.08** |
| gemma-3-4b-it | 785 | 30% | $0.03 | $0.04 | $0.09 | **$0.03** | - |
| gpt-oss-120b | 1188 | 27% | $0.10 | $0.12 | $0.34 | **$0.20** | **$0.16** |
| gpt-oss-20b | 792 | 30% | $0.16 | $0.18 | $0.31 | **$0.19** | **$0.07** |
| llama-3.1-8b-instruct | 792 | 30% | $0.16 | $0.18 | $0.24 | **$0.19** | **$0.09** |
| mistral-nemo | 792 | 19% | $0.13 | $0.14 | $0.15 | **$0.13** | - |
| mistral-small-3.2-24b-instruct | 792 | 30% | $0.16 | $0.18 | $0.26 | **$0.20** | **$0.06** |
| qwen-2.5-7b-instruct | 554 | 0% | $0.16 | $0.16 | $0.16 | **$0.16** | - |
| qwen3-14b | 792 | 30% | $0.16 | $0.18 | $0.37 | **$0.28** | **$0.21** |

## math500

| checker | n | gate open | maj@4 | USC | ESV v3 | judge-select / **CVS** | **checker alone** |
|---|---|---|---|---|---|---|---|
| gemma-3-12b-it | 976 | 62% | $0.32 | $0.39 | $0.55 | **$0.46** | **$0.13** |
| gemma-3-27b-it | 976 | 62% | $0.32 | $0.39 | $0.59 | **$0.48** | **$0.14** |
| gemma-3-4b-it | 488 | 80% | $0.08 | $0.11 | $0.30 | **$0.08** | - |
| gpt-oss-120b | 976 | 62% | $0.32 | $0.39 | $1.14 | **$0.76** | **$0.53** |
| gpt-oss-20b | 976 | 62% | $0.32 | $0.39 | $0.72 | **$0.48** | **$0.21** |
| llama-3.1-8b-instruct | 976 | 62% | $0.32 | $0.39 | $0.60 | **$0.45** | **$0.53** |
| mistral-nemo | 488 | 43% | $0.57 | $0.66 | $0.63 | **$0.57** | - |
| mistral-small-3.2-24b-instruct | 976 | 62% | $0.32 | $0.39 | $0.59 | **$0.45** | **$0.13** |
| qwen3-14b | 976 | 62% | $0.32 | $0.39 | $0.97 | **$0.94** | **$0.72** |

## jeebench

| checker | n | gate open | maj@4 | USC | ESV v3 | judge-select / **CVS** | **checker alone** |
|---|---|---|---|---|---|---|---|
| gemma-3-12b-it | 772 | 90% | $0.52 | $0.67 | $0.90 | **$0.75** | **$0.23** |
| gemma-3-27b-it | 772 | 90% | $0.52 | $0.67 | $0.98 | **$0.80** | **$0.24** |
| gemma-3-4b-it | 772 | 90% | $0.07 | $0.10 | $0.36 | **$0.25** | - |
| gpt-oss-120b | 772 | 90% | $0.52 | $0.67 | $2.12 | **$1.58** | **$1.26** |
| gpt-oss-20b | 772 | 90% | $0.52 | $0.67 | $1.29 | **$0.91** | **$0.42** |
| llama-3.1-8b-instruct | 772 | 90% | $0.52 | $0.67 | $0.96 | **$0.77** | **$0.85** |
| mistral-nemo | 772 | 84% | $0.45 | $0.56 | $0.59 | **$0.54** | - |
| mistral-small-3.2-24b-instruct | 772 | 90% | $0.52 | $0.67 | $0.97 | **$0.76** | **$0.26** |
| qwen3-14b | 772 | 90% | $0.52 | $0.67 | $1.51 | **$1.53** | **$1.32** |

