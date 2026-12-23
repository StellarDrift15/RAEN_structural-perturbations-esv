# Checker-alone baseline (google/gemma-3-27b-it, gsm8k)

Checker-alone instances scored: 396 of 396. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **google/gemma-3-27b-it** | 380/396 (96.0%) |
| CoT maj@8 | gemma-3-4b-it | 358/396 (90.4%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 381/396 (96.2%) |
| ESV v3 | gemma-3-4b-it + google/gemma-3-27b-it | 359/396 (90.7%) |
| Judge-select | gemma-3-4b-it + google/gemma-3-27b-it | 361/396 (91.2%) |
| checker alone, same instances | google/gemma-3-27b-it | 380/396 (96.0%) |
| CoT maj@8 | granite-4.2-8b | 376/396 (94.9%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 384/396 (97.0%) |
| ESV v3 | granite-4.2-8b + google/gemma-3-27b-it | 374/396 (94.4%) |
| Judge-select | granite-4.2-8b + google/gemma-3-27b-it | 373/396 (94.2%) |
| checker alone, same instances | google/gemma-3-27b-it | 380/396 (96.0%) |
| CoT maj@8 | mistral-nemo | 349/396 (88.1%) |
| CoT pass@8 (oracle) | mistral-nemo | 379/396 (95.7%) |
| ESV v3 | mistral-nemo + google/gemma-3-27b-it | 333/396 (84.1%) |
| Judge-select | mistral-nemo + google/gemma-3-27b-it | 352/396 (88.9%) |
| checker alone, same instances | google/gemma-3-27b-it | 380/396 (96.0%) |
| CoT maj@8 | phi-4 | 378/396 (95.5%) |
| CoT pass@8 (oracle) | phi-4 | 388/396 (98.0%) |
| ESV v3 | phi-4 + google/gemma-3-27b-it | 374/396 (94.4%) |
| Judge-select | phi-4 + google/gemma-3-27b-it | 378/396 (95.5%) |
| checker alone, same instances | google/gemma-3-27b-it | 380/396 (96.0%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 94 | 67/94 (71.3%) | 32.5% | 62/67 (92.5%) | 5/27 (18.5%) |
| granite-4.2-8b | 44 | 27/44 (61.4%) | 37.3% | 25/27 (92.6%) | 4/17 (23.5%) |
| mistral-nemo | 197 | 160/197 (81.2%) | 28.4% | 157/160 (98.1%) | 7/37 (18.9%) |
| phi-4 | 41 | 26/41 (63.4%) | 39.2% | 24/26 (92.3%) | 5/15 (33.3%) |
