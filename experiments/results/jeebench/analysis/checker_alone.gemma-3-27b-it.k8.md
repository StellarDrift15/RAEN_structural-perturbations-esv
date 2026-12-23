# Checker-alone baseline (google/gemma-3-27b-it, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **google/gemma-3-27b-it** | 231/386 (59.8%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + google/gemma-3-27b-it | 127/386 (32.9%) |
| Judge-select | gemma-3-4b-it + google/gemma-3-27b-it | 119/386 (30.8%) |
| checker alone, same instances | google/gemma-3-27b-it | 231/386 (59.8%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + google/gemma-3-27b-it | 324/386 (83.9%) |
| Judge-select | granite-4.2-8b + google/gemma-3-27b-it | 309/386 (80.1%) |
| checker alone, same instances | google/gemma-3-27b-it | 231/386 (59.8%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + google/gemma-3-27b-it | 60/386 (15.5%) |
| Judge-select | mistral-nemo + google/gemma-3-27b-it | 75/386 (19.4%) |
| checker alone, same instances | google/gemma-3-27b-it | 231/386 (59.8%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + google/gemma-3-27b-it | 187/386 (48.4%) |
| Judge-select | phi-4 + google/gemma-3-27b-it | 178/386 (46.1%) |
| checker alone, same instances | google/gemma-3-27b-it | 231/386 (59.8%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 297 | 89/297 (30.0%) | 16.7% | 65/89 (73.0%) | 19/208 (9.1%) |
| granite-4.2-8b | 142 | 45/142 (31.7%) | 23.7% | 36/45 (80.0%) | 32/97 (33.0%) |
| mistral-nemo | 277 | 55/277 (19.9%) | 10.1% | 38/55 (69.1%) | 16/222 (7.2%) |
| phi-4 | 269 | 84/269 (31.2%) | 19.6% | 66/84 (78.6%) | 32/185 (17.3%) |
