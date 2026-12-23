# Checker-alone baseline (meta-llama/llama-3.3-70b-instruct, jeebench)

Checker-alone instances scored: 386 of 386. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **meta-llama/llama-3.3-70b-instruct** | 183/386 (47.4%) |
| CoT maj@8 | gemma-3-4b-it | 131/386 (33.9%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 242/386 (62.7%) |
| ESV v3 | gemma-3-4b-it + meta-llama/llama-3.3-70b-instruct | 120/386 (31.1%) |
| Judge-select | gemma-3-4b-it + meta-llama/llama-3.3-70b-instruct | 130/386 (33.7%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 183/386 (47.4%) |
| CoT maj@8 | granite-4.2-8b | 363/386 (94.0%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 378/386 (97.9%) |
| ESV v3 | granite-4.2-8b + meta-llama/llama-3.3-70b-instruct | 314/386 (81.3%) |
| Judge-select | granite-4.2-8b + meta-llama/llama-3.3-70b-instruct | 303/386 (78.5%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 183/386 (47.4%) |
| CoT maj@8 | mistral-nemo | 68/386 (17.6%) |
| CoT pass@8 (oracle) | mistral-nemo | 180/386 (46.6%) |
| ESV v3 | mistral-nemo + meta-llama/llama-3.3-70b-instruct | 65/386 (16.8%) |
| Judge-select | mistral-nemo + meta-llama/llama-3.3-70b-instruct | 60/386 (15.5%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 183/386 (47.4%) |
| CoT maj@8 | phi-4 | 210/386 (54.4%) |
| CoT pass@8 (oracle) | phi-4 | 315/386 (81.6%) |
| ESV v3 | phi-4 + meta-llama/llama-3.3-70b-instruct | 190/386 (49.2%) |
| Judge-select | phi-4 + meta-llama/llama-3.3-70b-instruct | 205/386 (53.1%) |
| checker alone, same instances | meta-llama/llama-3.3-70b-instruct | 183/386 (47.4%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 299 | 100/299 (33.4%) | 17.0% | 68/100 (68.0%) | 26/199 (13.1%) |
| granite-4.2-8b | 146 | 28/146 (19.2%) | 17.4% | 20/28 (71.4%) | 45/118 (38.1%) |
| mistral-nemo | 291 | 54/291 (18.6%) | 11.5% | 32/54 (59.3%) | 13/237 (5.5%) |
| phi-4 | 291 | 94/291 (32.3%) | 18.6% | 63/94 (67.0%) | 70/197 (35.5%) |
