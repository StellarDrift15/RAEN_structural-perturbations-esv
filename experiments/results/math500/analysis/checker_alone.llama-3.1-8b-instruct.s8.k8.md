# Checker-alone baseline (meta-llama/llama-3.1-8b-instruct, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **meta-llama/llama-3.1-8b-instruct** | 259/488 (53.1%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + meta-llama/llama-3.1-8b-instruct | 335/488 (68.6%) |
| Judge-select | gemma-3-4b-it + meta-llama/llama-3.1-8b-instruct | 331/488 (67.8%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 259/488 (53.1%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + meta-llama/llama-3.1-8b-instruct | 460/488 (94.3%) |
| Judge-select | granite-4.2-8b + meta-llama/llama-3.1-8b-instruct | 453/488 (92.8%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 259/488 (53.1%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + meta-llama/llama-3.1-8b-instruct | 218/488 (44.7%) |
| Judge-select | mistral-nemo + meta-llama/llama-3.1-8b-instruct | 181/488 (37.1%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 259/488 (53.1%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + meta-llama/llama-3.1-8b-instruct | 399/488 (81.8%) |
| Judge-select | phi-4 + meta-llama/llama-3.1-8b-instruct | 403/488 (82.6%) |
| checker alone, same instances | meta-llama/llama-3.1-8b-instruct | 259/488 (53.1%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 228 | 53/228 (23.2%) | 11.9% | 35/53 (66.0%) | 46/175 (26.3%) |
| granite-4.2-8b | 66 | 14/66 (21.2%) | 13.6% | 12/14 (85.7%) | 21/52 (40.4%) |
| mistral-nemo | 419 | 116/419 (27.7%) | 11.9% | 89/116 (76.7%) | 27/303 (8.9%) |
| phi-4 | 155 | 29/155 (18.7%) | 9.9% | 17/29 (58.6%) | 59/126 (46.8%) |
