# Checker-alone baseline (mistralai/mistral-small-3.2-24b-instruct, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **mistralai/mistral-small-3.2-24b-instruct** | 377/488 (77.3%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + mistralai/mistral-small-3.2-24b-instruct | 343/488 (70.3%) |
| Judge-select | gemma-3-4b-it + mistralai/mistral-small-3.2-24b-instruct | 348/488 (71.3%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 377/488 (77.3%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + mistralai/mistral-small-3.2-24b-instruct | 466/488 (95.5%) |
| Judge-select | granite-4.2-8b + mistralai/mistral-small-3.2-24b-instruct | 455/488 (93.2%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 377/488 (77.3%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + mistralai/mistral-small-3.2-24b-instruct | 229/488 (46.9%) |
| Judge-select | mistral-nemo + mistralai/mistral-small-3.2-24b-instruct | 256/488 (52.5%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 377/488 (77.3%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + mistralai/mistral-small-3.2-24b-instruct | 406/488 (83.2%) |
| Judge-select | phi-4 + mistralai/mistral-small-3.2-24b-instruct | 404/488 (82.8%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 377/488 (77.3%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 216 | 87/216 (40.3%) | 17.0% | 76/87 (87.4%) | 25/129 (19.4%) |
| granite-4.2-8b | 68 | 18/68 (26.5%) | 17.4% | 16/18 (88.9%) | 21/50 (42.0%) |
| mistral-nemo | 346 | 182/346 (52.6%) | 14.7% | 172/182 (94.5%) | 11/164 (6.7%) |
| phi-4 | 145 | 47/145 (32.4%) | 15.5% | 40/47 (85.1%) | 33/98 (33.7%) |
