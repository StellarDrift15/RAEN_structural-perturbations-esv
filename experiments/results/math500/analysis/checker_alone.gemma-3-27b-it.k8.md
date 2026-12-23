# Checker-alone baseline (google/gemma-3-27b-it, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **google/gemma-3-27b-it** | 434/488 (88.9%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + google/gemma-3-27b-it | 334/488 (68.4%) |
| Judge-select | gemma-3-4b-it + google/gemma-3-27b-it | 337/488 (69.1%) |
| checker alone, same instances | google/gemma-3-27b-it | 434/488 (88.9%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + google/gemma-3-27b-it | 461/488 (94.5%) |
| Judge-select | granite-4.2-8b + google/gemma-3-27b-it | 461/488 (94.5%) |
| checker alone, same instances | google/gemma-3-27b-it | 434/488 (88.9%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + google/gemma-3-27b-it | 236/488 (48.4%) |
| Judge-select | mistral-nemo + google/gemma-3-27b-it | 293/488 (60.0%) |
| checker alone, same instances | google/gemma-3-27b-it | 434/488 (88.9%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + google/gemma-3-27b-it | 404/488 (82.8%) |
| Judge-select | phi-4 + google/gemma-3-27b-it | 405/488 (83.0%) |
| checker alone, same instances | google/gemma-3-27b-it | 434/488 (88.9%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 218 | 94/218 (43.1%) | 19.5% | 81/94 (86.2%) | 7/124 (5.6%) |
| granite-4.2-8b | 66 | 32/66 (48.5%) | 27.6% | 28/32 (87.5%) | 13/34 (38.2%) |
| mistral-nemo | 343 | 226/343 (65.9%) | 15.4% | 219/226 (96.9%) | 7/117 (6.0%) |
| phi-4 | 144 | 78/144 (54.2%) | 23.4% | 66/78 (84.6%) | 12/66 (18.2%) |
