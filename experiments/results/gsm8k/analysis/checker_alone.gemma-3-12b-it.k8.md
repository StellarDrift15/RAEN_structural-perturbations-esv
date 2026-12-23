# Checker-alone baseline (google/gemma-3-12b-it, gsm8k)

Checker-alone instances scored: 396 of 396. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **google/gemma-3-12b-it** | 369/396 (93.2%) |
| CoT maj@8 | gemma-3-4b-it | 358/396 (90.4%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 381/396 (96.2%) |
| ESV v3 | gemma-3-4b-it + google/gemma-3-12b-it | 353/396 (89.1%) |
| Judge-select | gemma-3-4b-it + google/gemma-3-12b-it | 358/396 (90.4%) |
| checker alone, same instances | google/gemma-3-12b-it | 369/396 (93.2%) |
| CoT maj@8 | granite-4.2-8b | 376/396 (94.9%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 384/396 (97.0%) |
| ESV v3 | granite-4.2-8b + google/gemma-3-12b-it | 372/396 (93.9%) |
| Judge-select | granite-4.2-8b + google/gemma-3-12b-it | 371/396 (93.7%) |
| checker alone, same instances | google/gemma-3-12b-it | 369/396 (93.2%) |
| CoT maj@8 | mistral-nemo | 349/396 (88.1%) |
| CoT pass@8 (oracle) | mistral-nemo | 379/396 (95.7%) |
| ESV v3 | mistral-nemo + google/gemma-3-12b-it | 337/396 (85.1%) |
| Judge-select | mistral-nemo + google/gemma-3-12b-it | 343/396 (86.6%) |
| checker alone, same instances | google/gemma-3-12b-it | 369/396 (93.2%) |
| CoT maj@8 | phi-4 | 378/396 (95.5%) |
| CoT pass@8 (oracle) | phi-4 | 388/396 (98.0%) |
| ESV v3 | phi-4 + google/gemma-3-12b-it | 375/396 (94.7%) |
| Judge-select | phi-4 + google/gemma-3-12b-it | 370/396 (93.4%) |
| checker alone, same instances | google/gemma-3-12b-it | 369/396 (93.2%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 88 | 62/88 (70.5%) | 34.8% | 56/62 (90.3%) | 8/26 (30.8%) |
| granite-4.2-8b | 44 | 26/44 (59.1%) | 39.4% | 24/26 (92.3%) | 4/18 (22.2%) |
| mistral-nemo | 198 | 153/198 (77.3%) | 28.3% | 145/153 (94.8%) | 7/45 (15.6%) |
| phi-4 | 39 | 25/39 (64.1%) | 41.4% | 18/25 (72.0%) | 2/14 (14.3%) |
