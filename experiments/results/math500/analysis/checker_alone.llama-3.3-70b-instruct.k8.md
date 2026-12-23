# Checker-alone baseline (meta-llama/llama-3.3-70b-instruct, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **meta-llama/llama-3.3-70b-instruct** | 377/488 (77.3%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + meta-llama/llama-3.3-70b-instruct | 339/488 (69.5%) |
| Judge-select | gemma-3-4b-it + meta-llama/llama-3.3-70b-instruct | 344/488 (70.5%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 377/488 (77.3%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + meta-llama/llama-3.3-70b-instruct | 458/488 (93.9%) |
| Judge-select | granite-4.2-8b + meta-llama/llama-3.3-70b-instruct | 451/488 (92.4%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 377/488 (77.3%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + meta-llama/llama-3.3-70b-instruct | 224/488 (45.9%) |
| Judge-select | mistral-nemo + meta-llama/llama-3.3-70b-instruct | 254/488 (52.0%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 377/488 (77.3%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + meta-llama/llama-3.3-70b-instruct | 405/488 (83.0%) |
| Judge-select | phi-4 + meta-llama/llama-3.3-70b-instruct | 399/488 (81.8%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 377/488 (77.3%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 207 | 85/207 (41.1%) | 17.6% | 75/85 (88.2%) | 16/122 (13.1%) |
| granite-4.2-8b | 67 | 25/67 (37.3%) | 23.6% | 21/25 (84.0%) | 12/42 (28.6%) |
| mistral-nemo | 370 | 195/370 (52.7%) | 14.7% | 179/195 (91.8%) | 11/175 (6.3%) |
| phi-4 | 145 | 54/145 (37.2%) | 17.4% | 43/54 (79.6%) | 30/91 (33.0%) |
