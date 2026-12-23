# Checker-alone baseline (openai/gpt-oss-20b, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **openai/gpt-oss-20b** | 366/386 (94.8%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + openai/gpt-oss-20b | 164/386 (42.5%) |
| Judge-select | gemma-3-4b-it + openai/gpt-oss-20b | 215/386 (55.7%) |
| checker alone, same instances | openai/gpt-oss-20b | 366/386 (94.8%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + openai/gpt-oss-20b | 358/386 (92.7%) |
| Judge-select | granite-4.2-8b + openai/gpt-oss-20b | 361/386 (93.5%) |
| checker alone, same instances | openai/gpt-oss-20b | 366/386 (94.8%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + openai/gpt-oss-20b | 78/386 (20.2%) |
| Judge-select | mistral-nemo + openai/gpt-oss-20b | 137/386 (35.5%) |
| checker alone, same instances | openai/gpt-oss-20b | 366/386 (94.8%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + openai/gpt-oss-20b | 252/386 (65.3%) |
| Judge-select | phi-4 + openai/gpt-oss-20b | 292/386 (75.6%) |
| checker alone, same instances | openai/gpt-oss-20b | 366/386 (94.8%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 194 | 174/194 (89.7%) | 24.4% | 171/174 (98.3%) | 4/20 (20.0%) |
| granite-4.2-8b | 142 | 114/142 (80.3%) | 37.9% | 112/114 (98.2%) | 11/28 (39.3%) |
| mistral-nemo | 127 | 113/127 (89.0%) | 20.2% | 113/113 (100.0%) | 1/14 (7.1%) |
| phi-4 | 236 | 218/236 (92.4%) | 29.0% | 214/218 (98.2%) | 4/18 (22.2%) |
