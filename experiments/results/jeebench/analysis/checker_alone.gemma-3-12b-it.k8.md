# Checker-alone baseline (google/gemma-3-12b-it, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **google/gemma-3-12b-it** | 169/386 (43.8%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + google/gemma-3-12b-it | 123/386 (31.9%) |
| Judge-select | gemma-3-4b-it + google/gemma-3-12b-it | 127/386 (32.9%) |
| checker alone, same instances | google/gemma-3-12b-it | 169/386 (43.8%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + google/gemma-3-12b-it | 331/386 (85.8%) |
| Judge-select | granite-4.2-8b + google/gemma-3-12b-it | 316/386 (81.9%) |
| checker alone, same instances | google/gemma-3-12b-it | 169/386 (43.8%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + google/gemma-3-12b-it | 69/386 (17.9%) |
| Judge-select | mistral-nemo + google/gemma-3-12b-it | 73/386 (18.9%) |
| checker alone, same instances | google/gemma-3-12b-it | 169/386 (43.8%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + google/gemma-3-12b-it | 196/386 (50.8%) |
| Judge-select | phi-4 + google/gemma-3-12b-it | 183/386 (47.4%) |
| checker alone, same instances | google/gemma-3-12b-it | 169/386 (43.8%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 273 | 88/273 (32.2%) | 16.8% | 57/88 (64.8%) | 28/185 (15.1%) |
| granite-4.2-8b | 138 | 36/138 (26.1%) | 20.4% | 27/36 (75.0%) | 46/102 (45.1%) |
| mistral-nemo | 235 | 52/235 (22.1%) | 12.2% | 33/52 (63.5%) | 22/183 (12.0%) |
| phi-4 | 259 | 66/259 (25.5%) | 17.3% | 49/66 (74.2%) | 54/193 (28.0%) |
