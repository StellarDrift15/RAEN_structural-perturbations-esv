# Checker-alone baseline (openai/gpt-oss-120b, gsm8k)

Checker-alone instances scored: 396 of 396. Samples per instance: 8.

## 1. Accuracy: is selection doing any work?

If `checker alone` matches or beats `ESV v3` and `judge-select` on the same instances, the verification arms are not buying anything that solving unaided does not already buy.

| arm | model(s) | accuracy |
|---|---|---|
| **checker alone (no candidates)** | **openai/gpt-oss-120b** | 387/396 (97.7%) |
| CoT maj@8 | gemma-3-4b-it | 358/396 (90.4%) |
| CoT pass@8 (oracle) | gemma-3-4b-it | 381/396 (96.2%) |
| ESV v3 | gemma-3-4b-it + openai/gpt-oss-120b | 371/396 (93.7%) |
| Judge-select | gemma-3-4b-it + openai/gpt-oss-120b | 376/396 (94.9%) |
| checker alone, same instances | openai/gpt-oss-120b | 387/396 (97.7%) |
| CoT maj@8 | granite-4.2-8b | 376/396 (94.9%) |
| CoT pass@8 (oracle) | granite-4.2-8b | 384/396 (97.0%) |
| ESV v3 | granite-4.2-8b + openai/gpt-oss-120b | 376/396 (94.9%) |
| Judge-select | granite-4.2-8b + openai/gpt-oss-120b | 377/396 (95.2%) |
| checker alone, same instances | openai/gpt-oss-120b | 387/396 (97.7%) |
| CoT maj@8 | mistral-nemo | 349/396 (88.1%) |
| CoT pass@8 (oracle) | mistral-nemo | 379/396 (95.7%) |
| ESV v3 | mistral-nemo + openai/gpt-oss-120b | 367/396 (92.7%) |
| Judge-select | mistral-nemo + openai/gpt-oss-120b | 367/396 (92.7%) |
| checker alone, same instances | openai/gpt-oss-120b | 387/396 (97.7%) |
| CoT maj@8 | phi-4 | 378/396 (95.5%) |
| CoT pass@8 (oracle) | phi-4 | 388/396 (98.0%) |
| ESV v3 | phi-4 + openai/gpt-oss-120b | 381/396 (96.2%) |
| Judge-select | phi-4 + openai/gpt-oss-120b | 382/396 (96.5%) |
| checker alone, same instances | openai/gpt-oss-120b | 387/396 (97.7%) |

## 2. Solve-then-match: did the selector solve rather than select?

`chance agreement` is the share of all candidates that happen to carry the checker's blind answer, which is what a selector ignoring its own opinion would hit. A commit rate far above it means the pick is being driven by the checker's own solution.

| solver | judge committed | pick == checker's blind answer | chance agreement | of those, blind answer right | where they DIFFER, judge still right |
|---|---|---|---|---|---|
| gemma-3-4b-it | 88 | 84/88 (95.5%) | 35.5% | 81/84 (96.4%) | 0/4 (0.0%) |
| granite-4.2-8b | 45 | 38/45 (84.4%) | 42.3% | 34/38 (89.5%) | 0/7 (0.0%) |
| mistral-nemo | 192 | 187/192 (97.4%) | 30.5% | 181/187 (96.8%) | 0/5 (0.0%) |
| phi-4 | 41 | 36/41 (87.8%) | 41.2% | 33/36 (91.7%) | 0/5 (0.0%) |
