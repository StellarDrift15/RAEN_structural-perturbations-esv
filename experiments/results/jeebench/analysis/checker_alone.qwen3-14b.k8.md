# Checker-alone baseline (qwen/qwen3-14b, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **qwen/qwen3-14b** | 337/386 (87.3%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + qwen/qwen3-14b | 154/386 (39.9%) |
| Judge-select | gemma-3-4b-it + qwen/qwen3-14b | 187/386 (48.4%) |
| checker alone, same instances | qwen/qwen3-14b | 337/386 (87.3%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + qwen/qwen3-14b | 343/386 (88.9%) |
| Judge-select | granite-4.2-8b + qwen/qwen3-14b | 340/386 (88.1%) |
| checker alone, same instances | qwen/qwen3-14b | 337/386 (87.3%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + qwen/qwen3-14b | 72/386 (18.7%) |
| Judge-select | mistral-nemo + qwen/qwen3-14b | 106/386 (27.5%) |
| checker alone, same instances | qwen/qwen3-14b | 337/386 (87.3%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + qwen/qwen3-14b | 233/386 (60.4%) |
| Judge-select | phi-4 + qwen/qwen3-14b | 250/386 (64.8%) |
| checker alone, same instances | qwen/qwen3-14b | 337/386 (87.3%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 227 | 148/227 (65.2%) | 20.6% | 142/148 (95.9%) | 6/79 (7.6%) |
| granite-4.2-8b | 140 | 92/140 (65.7%) | 36.9% | 85/92 (92.4%) | 15/48 (31.2%) |
| mistral-nemo | 139 | 85/139 (61.2%) | 17.8% | 80/85 (94.1%) | 3/54 (5.6%) |
| phi-4 | 257 | 174/257 (67.7%) | 24.8% | 167/174 (96.0%) | 7/83 (8.4%) |
