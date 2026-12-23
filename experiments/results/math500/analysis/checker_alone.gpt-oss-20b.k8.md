# Checker-alone baseline (openai/gpt-oss-20b, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **openai/gpt-oss-20b** | 465/488 (95.3%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + openai/gpt-oss-20b | 366/488 (75.0%) |
| Judge-select | gemma-3-4b-it + openai/gpt-oss-20b | 385/488 (78.9%) |
| checker alone, same instances | openai/gpt-oss-20b | 465/488 (95.3%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + openai/gpt-oss-20b | 477/488 (97.7%) |
| Judge-select | granite-4.2-8b + openai/gpt-oss-20b | 477/488 (97.7%) |
| checker alone, same instances | openai/gpt-oss-20b | 465/488 (95.3%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + openai/gpt-oss-20b | 286/488 (58.6%) |
| Judge-select | mistral-nemo + openai/gpt-oss-20b | 324/488 (66.4%) |
| checker alone, same instances | openai/gpt-oss-20b | 465/488 (95.3%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + openai/gpt-oss-20b | 437/488 (89.5%) |
| Judge-select | phi-4 + openai/gpt-oss-20b | 443/488 (90.8%) |
| checker alone, same instances | openai/gpt-oss-20b | 465/488 (95.3%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 159 | 132/159 (83.0%) | 25.1% | 129/132 (97.7%) | 4/27 (14.8%) |
| granite-4.2-8b | 65 | 56/65 (86.2%) | 39.7% | 52/56 (92.9%) | 5/9 (55.6%) |
| mistral-nemo | 263 | 250/263 (95.1%) | 22.4% | 249/250 (99.6%) | 6/13 (46.2%) |
| phi-4 | 127 | 114/127 (89.8%) | 28.1% | 110/114 (96.5%) | 8/13 (61.5%) |
