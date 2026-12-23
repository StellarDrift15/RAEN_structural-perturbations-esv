# Checker-alone baseline (openai/gpt-oss-120b, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **openai/gpt-oss-120b** | 344/386 (89.1%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + openai/gpt-oss-120b | 168/386 (43.5%) |
| Judge-select | gemma-3-4b-it + openai/gpt-oss-120b | 223/386 (57.8%) |
| checker alone, same instances | openai/gpt-oss-120b | 344/386 (89.1%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + openai/gpt-oss-120b | 363/386 (94.0%) |
| Judge-select | granite-4.2-8b + openai/gpt-oss-120b | 370/386 (95.9%) |
| checker alone, same instances | openai/gpt-oss-120b | 344/386 (89.1%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + openai/gpt-oss-120b | 73/386 (18.9%) |
| Judge-select | mistral-nemo + openai/gpt-oss-120b | 132/386 (34.2%) |
| checker alone, same instances | openai/gpt-oss-120b | 344/386 (89.1%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + openai/gpt-oss-120b | 267/386 (69.2%) |
| Judge-select | phi-4 + openai/gpt-oss-120b | 302/386 (78.2%) |
| checker alone, same instances | openai/gpt-oss-120b | 344/386 (89.1%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 168 | 163/168 (97.0%) | 25.0% | 162/163 (99.4%) | 4/5 (80.0%) |
| granite-4.2-8b | 137 | 119/137 (86.9%) | 37.0% | 115/119 (96.6%) | 9/18 (50.0%) |
| mistral-nemo | 105 | 100/105 (95.2%) | 21.0% | 98/100 (98.0%) | 2/5 (40.0%) |
| phi-4 | 224 | 210/224 (93.8%) | 27.7% | 209/210 (99.5%) | 7/14 (50.0%) |
