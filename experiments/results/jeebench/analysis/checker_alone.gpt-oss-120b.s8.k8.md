# Checker-alone baseline (openai/gpt-oss-120b, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **openai/gpt-oss-120b** | 380/386 (98.4%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + openai/gpt-oss-120b | 168/386 (43.5%) |
| Judge-select | gemma-3-4b-it + openai/gpt-oss-120b | 223/386 (57.8%) |
| checker alone, same instances | openai/gpt-oss-120b | 380/386 (98.4%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + openai/gpt-oss-120b | 363/386 (94.0%) |
| Judge-select | granite-4.2-8b + openai/gpt-oss-120b | 370/386 (95.9%) |
| checker alone, same instances | openai/gpt-oss-120b | 380/386 (98.4%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + openai/gpt-oss-120b | 73/386 (18.9%) |
| Judge-select | mistral-nemo + openai/gpt-oss-120b | 132/386 (34.2%) |
| checker alone, same instances | openai/gpt-oss-120b | 380/386 (98.4%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + openai/gpt-oss-120b | 267/386 (69.2%) |
| Judge-select | phi-4 + openai/gpt-oss-120b | 302/386 (78.2%) |
| checker alone, same instances | openai/gpt-oss-120b | 380/386 (98.4%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 181 | 176/181 (97.2%) | 25.2% | 176/176 (100.0%) | 2/5 (40.0%) |
| granite-4.2-8b | 144 | 128/144 (88.9%) | 37.7% | 127/128 (99.2%) | 4/16 (25.0%) |
| mistral-nemo | 114 | 109/114 (95.6%) | 21.3% | 109/109 (100.0%) | 0/5 (0.0%) |
| phi-4 | 240 | 233/240 (97.1%) | 29.0% | 232/233 (99.6%) | 0/7 (0.0%) |
