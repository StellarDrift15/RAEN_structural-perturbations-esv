# Checker-alone baseline (openai/gpt-oss-120b, math500)

Checker-alone instances scored: 488 of 488. Samples per instance: 1.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **openai/gpt-oss-120b** | 459/488 (94.1%) |
| CoT maj@8 | gemma-3-4b-it | 339/488 (69.5%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 405/488 (83.0%) |
| ESV v3 | gemma-3-4b-it + openai/gpt-oss-120b | 372/488 (76.2%) |
| Judge-select | gemma-3-4b-it + openai/gpt-oss-120b | 390/488 (79.9%) |
| checker alone, same instances | openai/gpt-oss-120b | 459/488 (94.1%) |
| CoT maj@8 | granite-4.2-8b | 482/488 (98.8%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 483/488 (99.0%) |
| ESV v3 | granite-4.2-8b + openai/gpt-oss-120b | 480/488 (98.4%) |
| Judge-select | granite-4.2-8b + openai/gpt-oss-120b | 481/488 (98.6%) |
| checker alone, same instances | openai/gpt-oss-120b | 459/488 (94.1%) |
| CoT maj@8 | mistral-nemo | 245/488 (50.2%) |
| CoT pass@8 (oracle) | mistral-nemo | 338/488 (69.3%) |
| ESV v3 | mistral-nemo + openai/gpt-oss-120b | 284/488 (58.2%) |
| Judge-select | mistral-nemo + openai/gpt-oss-120b | 317/488 (65.0%) |
| checker alone, same instances | openai/gpt-oss-120b | 459/488 (94.1%) |
| CoT maj@8 | phi-4 | 422/488 (86.5%) |
| CoT pass@8 (oracle) | phi-4 | 448/488 (91.8%) |
| ESV v3 | phi-4 + openai/gpt-oss-120b | 439/488 (90.0%) |
| Judge-select | phi-4 + openai/gpt-oss-120b | 445/488 (91.2%) |
| checker alone, same instances | openai/gpt-oss-120b | 459/488 (94.1%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 154 | 134/154 (87.0%) | 26.7% | 132/134 (98.5%) | 1/20 (5.0%) |
| granite-4.2-8b | 55 | 47/55 (85.5%) | 41.8% | 47/47 (100.0%) | 5/8 (62.5%) |
| mistral-nemo | 249 | 246/249 (98.8%) | 23.7% | 244/246 (99.2%) | 1/3 (33.3%) |
| phi-4 | 112 | 110/112 (98.2%) | 31.0% | 108/110 (98.2%) | 1/2 (50.0%) |
