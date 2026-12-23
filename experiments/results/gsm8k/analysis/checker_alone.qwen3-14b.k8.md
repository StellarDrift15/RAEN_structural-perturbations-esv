# Checker-alone baseline (qwen/qwen3-14b, gsm8k)

Checker-alone instances scored: 396 of 396. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **qwen/qwen3-14b** | 383/396 (96.7%) |
| CoT maj@8 | gemma-3-4b-it | 358/396 (90.4%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 381/396 (96.2%) |
| ESV v3 | gemma-3-4b-it + qwen/qwen3-14b | 366/396 (92.4%) |
| Judge-select | gemma-3-4b-it + qwen/qwen3-14b | 371/396 (93.7%) |
| checker alone, same instances | qwen/qwen3-14b | 383/396 (96.7%) |
| CoT maj@8 | granite-4.2-8b | 376/396 (94.9%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 384/396 (97.0%) |
| ESV v3 | granite-4.2-8b + qwen/qwen3-14b | 377/396 (95.2%) |
| Judge-select | granite-4.2-8b + qwen/qwen3-14b | 377/396 (95.2%) |
| checker alone, same instances | qwen/qwen3-14b | 383/396 (96.7%) |
| CoT maj@8 | mistral-nemo | 349/396 (88.1%) |
| CoT pass@8 (oracle) | mistral-nemo | 379/396 (95.7%) |
| ESV v3 | mistral-nemo + qwen/qwen3-14b | 363/396 (91.7%) |
| Judge-select | mistral-nemo + qwen/qwen3-14b | 367/396 (92.7%) |
| checker alone, same instances | qwen/qwen3-14b | 383/396 (96.7%) |
| CoT maj@8 | phi-4 | 378/396 (95.5%) |
| CoT pass@8 (oracle) | phi-4 | 388/396 (98.0%) |
| ESV v3 | phi-4 + qwen/qwen3-14b | 379/396 (95.7%) |
| Judge-select | phi-4 + qwen/qwen3-14b | 379/396 (95.7%) |
| checker alone, same instances | qwen/qwen3-14b | 383/396 (96.7%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 91 | 82/91 (90.1%) | 33.9% | 77/82 (93.9%) | 0/9 (0.0%) |
| granite-4.2-8b | 45 | 35/45 (77.8%) | 40.4% | 32/35 (91.4%) | 2/10 (20.0%) |
| mistral-nemo | 197 | 184/197 (93.4%) | 29.5% | 177/184 (96.2%) | 2/13 (15.4%) |
| phi-4 | 38 | 29/38 (76.3%) | 41.6% | 27/29 (93.1%) | 1/9 (11.1%) |
