# Checker-alone baseline (mistralai/mistral-small-3.2-24b-instruct, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **mistralai/mistral-small-3.2-24b-instruct** | 195/386 (50.5%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + mistralai/mistral-small-3.2-24b-instruct | 128/386 (33.2%) |
| Judge-select | gemma-3-4b-it + mistralai/mistral-small-3.2-24b-instruct | 126/386 (32.6%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 195/386 (50.5%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + mistralai/mistral-small-3.2-24b-instruct | 331/386 (85.8%) |
| Judge-select | granite-4.2-8b + mistralai/mistral-small-3.2-24b-instruct | 310/386 (80.3%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 195/386 (50.5%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + mistralai/mistral-small-3.2-24b-instruct | 62/386 (16.1%) |
| Judge-select | mistral-nemo + mistralai/mistral-small-3.2-24b-instruct | 63/386 (16.3%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 195/386 (50.5%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + mistralai/mistral-small-3.2-24b-instruct | 205/386 (53.1%) |
| Judge-select | phi-4 + mistralai/mistral-small-3.2-24b-instruct | 199/386 (51.6%) |
| checker alone, same instances | mistralai/mistral-small-3.2-24b-instruct | 195/386 (50.5%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 311 | 92/311 (29.6%) | 15.5% | 68/92 (73.9%) | 21/219 (9.6%) |
| granite-4.2-8b | 148 | 33/148 (22.3%) | 19.8% | 28/33 (84.8%) | 45/115 (39.1%) |
| mistral-nemo | 305 | 60/305 (19.7%) | 10.9% | 37/60 (61.7%) | 16/245 (6.5%) |
| phi-4 | 293 | 96/293 (32.8%) | 18.9% | 72/96 (75.0%) | 57/197 (28.9%) |
