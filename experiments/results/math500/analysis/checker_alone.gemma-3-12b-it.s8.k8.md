# Checker-alone baseline (google/gemma-3-12b-it, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **google/gemma-3-12b-it** | 418/488 (85.7%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + google/gemma-3-12b-it | 333/488 (68.2%) |
| Judge-select | gemma-3-4b-it + google/gemma-3-12b-it | 345/488 (70.7%) |
| checker alone, same instances | google/gemma-3-12b-it | 418/488 (85.7%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + google/gemma-3-12b-it | 470/488 (96.3%) |
| Judge-select | granite-4.2-8b + google/gemma-3-12b-it | 462/488 (94.7%) |
| checker alone, same instances | google/gemma-3-12b-it | 418/488 (85.7%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + google/gemma-3-12b-it | 233/488 (47.7%) |
| Judge-select | mistral-nemo + google/gemma-3-12b-it | 283/488 (58.0%) |
| checker alone, same instances | google/gemma-3-12b-it | 418/488 (85.7%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + google/gemma-3-12b-it | 416/488 (85.2%) |
| Judge-select | phi-4 + google/gemma-3-12b-it | 404/488 (82.8%) |
| checker alone, same instances | google/gemma-3-12b-it | 418/488 (85.7%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 220 | 106/220 (48.2%) | 20.2% | 90/106 (84.9%) | 4/114 (3.5%) |
| granite-4.2-8b | 66 | 30/66 (45.5%) | 25.2% | 27/30 (90.0%) | 15/36 (41.7%) |
| mistral-nemo | 322 | 228/322 (70.8%) | 17.7% | 210/228 (92.1%) | 2/94 (2.1%) |
| phi-4 | 131 | 72/131 (55.0%) | 24.9% | 61/72 (84.7%) | 10/59 (16.9%) |
