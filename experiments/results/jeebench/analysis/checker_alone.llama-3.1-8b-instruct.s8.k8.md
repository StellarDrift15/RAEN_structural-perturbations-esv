# Checker-alone baseline (meta-llama/llama-3.1-8b-instruct, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **meta-llama/llama-3.1-8b-instruct** | 70/386 (18.1%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + meta-llama/llama-3.1-8b-instruct | 115/386 (29.8%) |
| Judge-select | gemma-3-4b-it + meta-llama/llama-3.1-8b-instruct | 116/386 (30.1%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 70/386 (18.1%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + meta-llama/llama-3.1-8b-instruct | 348/386 (90.2%) |
| Judge-select | granite-4.2-8b + meta-llama/llama-3.1-8b-instruct | 326/386 (84.5%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 70/386 (18.1%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + meta-llama/llama-3.1-8b-instruct | 64/386 (16.6%) |
| Judge-select | mistral-nemo + meta-llama/llama-3.1-8b-instruct | 57/386 (14.8%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 70/386 (18.1%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + meta-llama/llama-3.1-8b-instruct | 195/386 (50.5%) |
| Judge-select | phi-4 + meta-llama/llama-3.1-8b-instruct | 181/386 (46.9%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 70/386 (18.1%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 316 | 47/316 (14.9%) | 12.0% | 16/47 (34.0%) | 64/269 (23.8%) |
| granite-4.2-8b | 141 | 23/141 (16.3%) | 10.8% | 11/23 (47.8%) | 74/118 (62.7%) |
| mistral-nemo | 356 | 75/356 (21.1%) | 11.9% | 22/75 (29.3%) | 21/281 (7.5%) |
| phi-4 | 291 | 43/291 (14.8%) | 11.9% | 21/43 (48.8%) | 89/248 (35.9%) |
