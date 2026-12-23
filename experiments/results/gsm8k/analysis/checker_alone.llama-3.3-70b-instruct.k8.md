# Checker-alone baseline (meta-llama/llama-3.3-70b-instruct, gsm8k)

Checker-alone instances scored: 396 of 396. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **meta-llama/llama-3.3-70b-instruct** | 380/396 (96.0%) |
| CoT maj@8 | gemma-3-4b-it | 358/396 (90.4%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 381/396 (96.2%) |
| ESV v3 | gemma-3-4b-it + meta-llama/llama-3.3-70b-instruct | 356/396 (89.9%) |
| Judge-select | gemma-3-4b-it + meta-llama/llama-3.3-70b-instruct | 365/396 (92.2%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 380/396 (96.0%) |
| CoT maj@8 | granite-4.2-8b | 376/396 (94.9%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 384/396 (97.0%) |
| ESV v3 | granite-4.2-8b + meta-llama/llama-3.3-70b-instruct | 369/396 (93.2%) |
| Judge-select | granite-4.2-8b + meta-llama/llama-3.3-70b-instruct | 370/396 (93.4%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 380/396 (96.0%) |
| CoT maj@8 | mistral-nemo | 349/396 (88.1%) |
| CoT pass@8 (oracle) | mistral-nemo | 379/396 (95.7%) |
| ESV v3 | mistral-nemo + meta-llama/llama-3.3-70b-instruct | 324/396 (81.8%) |
| Judge-select | mistral-nemo + meta-llama/llama-3.3-70b-instruct | 344/396 (86.9%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 380/396 (96.0%) |
| CoT maj@8 | phi-4 | 378/396 (95.5%) |
| CoT pass@8 (oracle) | phi-4 | 388/396 (98.0%) |
| ESV v3 | phi-4 + meta-llama/llama-3.3-70b-instruct | 374/396 (94.4%) |
| Judge-select | phi-4 + meta-llama/llama-3.3-70b-instruct | 372/396 (93.9%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 380/396 (96.0%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 92 | 70/92 (76.1%) | 32.9% | 68/70 (97.1%) | 3/22 (13.6%) |
| granite-4.2-8b | 45 | 27/45 (60.0%) | 39.4% | 26/27 (96.3%) | 1/18 (5.6%) |
| mistral-nemo | 203 | 162/203 (79.8%) | 28.3% | 155/162 (95.7%) | 3/41 (7.3%) |
| phi-4 | 41 | 25/41 (61.0%) | 40.2% | 21/25 (84.0%) | 2/16 (12.5%) |
