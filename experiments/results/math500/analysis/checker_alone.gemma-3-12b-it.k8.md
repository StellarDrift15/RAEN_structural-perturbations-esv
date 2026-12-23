# Checker-alone baseline (google/gemma-3-12b-it, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **google/gemma-3-12b-it** | 399/488 (81.8%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + google/gemma-3-12b-it | 333/488 (68.2%) |
| Judge-select | gemma-3-4b-it + google/gemma-3-12b-it | 345/488 (70.7%) |
| checker alone, same instances | google/gemma-3-12b-it | 399/488 (81.8%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + google/gemma-3-12b-it | 470/488 (96.3%) |
| Judge-select | granite-4.2-8b + google/gemma-3-12b-it | 462/488 (94.7%) |
| checker alone, same instances | google/gemma-3-12b-it | 399/488 (81.8%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + google/gemma-3-12b-it | 233/488 (47.7%) |
| Judge-select | mistral-nemo + google/gemma-3-12b-it | 283/488 (58.0%) |
| checker alone, same instances | google/gemma-3-12b-it | 399/488 (81.8%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + google/gemma-3-12b-it | 416/488 (85.2%) |
| Judge-select | phi-4 + google/gemma-3-12b-it | 404/488 (82.8%) |
| checker alone, same instances | google/gemma-3-12b-it | 399/488 (81.8%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 219 | 106/219 (48.4%) | 19.4% | 86/106 (81.1%) | 8/113 (7.1%) |
| granite-4.2-8b | 65 | 26/65 (40.0%) | 23.3% | 24/26 (92.3%) | 18/39 (46.2%) |
| mistral-nemo | 322 | 221/322 (68.6%) | 17.6% | 207/221 (93.7%) | 5/101 (5.0%) |
| phi-4 | 131 | 59/131 (45.0%) | 20.9% | 54/59 (91.5%) | 17/72 (23.6%) |
