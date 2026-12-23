# Checker-alone baseline (qwen/qwen3-14b, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **qwen/qwen3-14b** | 466/488 (95.5%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + qwen/qwen3-14b | 363/488 (74.4%) |
| Judge-select | gemma-3-4b-it + qwen/qwen3-14b | 389/488 (79.7%) |
| checker alone, same instances | qwen/qwen3-14b | 466/488 (95.5%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + qwen/qwen3-14b | 471/488 (96.5%) |
| Judge-select | granite-4.2-8b + qwen/qwen3-14b | 471/488 (96.5%) |
| checker alone, same instances | qwen/qwen3-14b | 466/488 (95.5%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + qwen/qwen3-14b | 280/488 (57.4%) |
| Judge-select | mistral-nemo + qwen/qwen3-14b | 315/488 (64.5%) |
| checker alone, same instances | qwen/qwen3-14b | 466/488 (95.5%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + qwen/qwen3-14b | 427/488 (87.5%) |
| Judge-select | phi-4 + qwen/qwen3-14b | 438/488 (89.8%) |
| checker alone, same instances | qwen/qwen3-14b | 466/488 (95.5%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 166 | 132/166 (79.5%) | 22.9% | 130/132 (98.5%) | 3/34 (8.8%) |
| granite-4.2-8b | 58 | 44/58 (75.9%) | 39.0% | 43/44 (97.7%) | 2/14 (14.3%) |
| mistral-nemo | 265 | 243/265 (91.7%) | 21.7% | 240/243 (98.8%) | 3/22 (13.6%) |
| phi-4 | 132 | 110/132 (83.3%) | 27.0% | 109/110 (99.1%) | 4/22 (18.2%) |
