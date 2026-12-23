# Checker-alone baseline (mistralai/mistral-small-3.2-24b-instruct, gsm8k)

Checker-alone instances scored: 396 of 396. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **mistralai/mistral-small-3.2-24b-instruct** | 382/396 (96.5%) |
| CoT maj@8 | gemma-3-4b-it | 358/396 (90.4%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 381/396 (96.2%) |
| ESV v3 | gemma-3-4b-it + mistralai/mistral-small-3.2-24b-instruct | 354/396 (89.4%) |
| Judge-select | gemma-3-4b-it + mistralai/mistral-small-3.2-24b-instruct | 358/396 (90.4%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 382/396 (96.5%) |
| CoT maj@8 | granite-4.2-8b | 376/396 (94.9%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 384/396 (97.0%) |
| ESV v3 | granite-4.2-8b + mistralai/mistral-small-3.2-24b-instruct | 370/396 (93.4%) |
| Judge-select | granite-4.2-8b + mistralai/mistral-small-3.2-24b-instruct | 371/396 (93.7%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 382/396 (96.5%) |
| CoT maj@8 | mistral-nemo | 349/396 (88.1%) |
| CoT pass@8 (oracle) | mistral-nemo | 379/396 (95.7%) |
| ESV v3 | mistral-nemo + mistralai/mistral-small-3.2-24b-instruct | 339/396 (85.6%) |
| Judge-select | mistral-nemo + mistralai/mistral-small-3.2-24b-instruct | 343/396 (86.6%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 382/396 (96.5%) |
| CoT maj@8 | phi-4 | 378/396 (95.5%) |
| CoT pass@8 (oracle) | phi-4 | 388/396 (98.0%) |
| ESV v3 | phi-4 + mistralai/mistral-small-3.2-24b-instruct | 374/396 (94.4%) |
| Judge-select | phi-4 + mistralai/mistral-small-3.2-24b-instruct | 377/396 (95.2%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 382/396 (96.5%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 92 | 65/92 (70.7%) | 33.3% | 61/65 (93.8%) | 2/27 (7.4%) |
| granite-4.2-8b | 44 | 27/44 (61.4%) | 39.2% | 25/27 (92.6%) | 2/17 (11.8%) |
| mistral-nemo | 199 | 156/199 (78.4%) | 29.2% | 152/156 (97.4%) | 2/43 (4.7%) |
| phi-4 | 39 | 27/39 (69.2%) | 40.2% | 25/27 (92.6%) | 3/12 (25.0%) |
