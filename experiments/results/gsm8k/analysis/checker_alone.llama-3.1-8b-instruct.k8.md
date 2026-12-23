# Checker-alone baseline (meta-llama/llama-3.1-8b-instruct, gsm8k)

Checker-alone instances scored: 396 of 396. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **meta-llama/llama-3.1-8b-instruct** | 293/396 (74.0%) |
| CoT maj@8 | gemma-3-4b-it | 358/396 (90.4%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 381/396 (96.2%) |
| ESV v3 | gemma-3-4b-it + meta-llama/llama-3.1-8b-instruct | 356/396 (89.9%) |
| Judge-select | gemma-3-4b-it + meta-llama/llama-3.1-8b-instruct | 344/396 (86.9%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 293/396 (74.0%) |
| CoT maj@8 | granite-4.2-8b | 376/396 (94.9%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 384/396 (97.0%) |
| ESV v3 | granite-4.2-8b + meta-llama/llama-3.1-8b-instruct | 375/396 (94.7%) |
| Judge-select | granite-4.2-8b + meta-llama/llama-3.1-8b-instruct | 370/396 (93.4%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 293/396 (74.0%) |
| CoT maj@8 | mistral-nemo | 349/396 (88.1%) |
| CoT pass@8 (oracle) | mistral-nemo | 379/396 (95.7%) |
| ESV v3 | mistral-nemo + meta-llama/llama-3.1-8b-instruct | 334/396 (84.3%) |
| Judge-select | mistral-nemo + meta-llama/llama-3.1-8b-instruct | 294/396 (74.2%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 293/396 (74.0%) |
| CoT maj@8 | phi-4 | 378/396 (95.5%) |
| CoT pass@8 (oracle) | phi-4 | 388/396 (98.0%) |
| ESV v3 | phi-4 + meta-llama/llama-3.1-8b-instruct | 378/396 (95.5%) |
| Judge-select | phi-4 + meta-llama/llama-3.1-8b-instruct | 377/396 (95.2%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 293/396 (74.0%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 92 | 31/92 (33.7%) | 22.1% | 25/31 (80.6%) | 22/61 (36.1%) |
| granite-4.2-8b | 41 | 19/41 (46.3%) | 27.4% | 16/19 (84.2%) | 8/22 (36.4%) |
| mistral-nemo | 197 | 75/197 (38.1%) | 21.5% | 71/75 (94.7%) | 32/122 (26.2%) |
| phi-4 | 40 | 19/40 (47.5%) | 24.2% | 17/19 (89.5%) | 10/21 (47.6%) |
