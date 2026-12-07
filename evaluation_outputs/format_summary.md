# Format check summary

Stages 1 and 1b of the candidate check pipeline, run 2026-12-05 21:19. Per-extraction reports are in each extraction's folder (`1_format_report.md`, `1b_format_corrections.md`); one row per extraction is in `format_summary.csv`.

| | |
|---|---|
| Extractions | 351 (0 did not parse as JSON) |
| Rules | 14599 (936 with at least one format error) |
| Format validity, all rules | 93.6% |
| Rules dropped by the correction | 0 |

## Format validity by extractor and modality

Share of rules with no format error, mean over the handbook × topic extractions in each cell.

| Extractor | full-corpus | no-images | no-handbook | all |
|---|---:|---:|---:|---:|
| anthropic/claude-opus-5.5 | 99.0% | 98.2% | 98.0% | 98.4% |
| google/gemma-4-31b-it/no-thinking | 97.0% | 97.4% | 96.7% | 97.0% |
| google/gemma-4-31b-it/thinking | 97.8% | 95.0% | 100.0% | 97.6% |
| meta/muse-glimmer-30b/reasoning-high | 72.1% | 76.9% | 100.0% | 83.0% |
| meta/muse-glimmer-30b/reasoning-low | 62.8% | 73.4% | 82.9% | 73.0% |
| openai/gpt-6.2-astra/reasoning-high | 100.0% | 100.0% | 100.0% | 100.0% |
| openai/gpt-6.2-astra/reasoning-medium | 100.0% | 100.0% | 100.0% | 100.0% |
| openai/gpt-6.2-sol/reasoning-high | 99.9% | 100.0% | 100.0% | 100.0% |
| openai/gpt-6.2-sol/reasoning-medium | 99.7% | 100.0% | 100.0% | 99.9% |
| qwen/qwen3.8-27b/no-thinking | 86.2% | 86.4% | 82.3% | 85.0% |
| qwen/qwen3.8-27b/thinking-xhigh | 95.9% | 95.7% | 93.3% | 95.0% |
| z-ai/glm-4.6v-flash/no-thinking | 24.5% | 21.9% | 39.1% | 28.5% |
| z-ai/glm-4.6v-flash/thinking | 25.3% | 28.4% | 36.2% | 30.0% |
| **all** | 81.6% | 82.6% | 86.8% | 83.6% |

## Errors by check

Total errors per check, summed over each extractor's extractions (n/a: the check doesn't apply, e.g. evidence for no-handbook).

| Extractor | 1. JSON | 2. Schema | 3. Statement | 4. Ids | 5. Force/modal | 6. Evidence | 7. Vague terms |
|---|---:|---:|---:|---:|---:|---:|---:|
| anthropic/claude-opus-5.5 | 0 | 0 | 0 | 10 | 12 | 1 | 1 |
| google/gemma-4-31b-it/no-thinking | 0 | 0 | 2 | 5 | 9 | 1 | 0 |
| google/gemma-4-31b-it/thinking | 0 | 0 | 2 | 26 | 5 | 0 | 0 |
| meta/muse-glimmer-30b/reasoning-high | 0 | 0 | 3 | 143 | 1 | 1 | 2 |
| meta/muse-glimmer-30b/reasoning-low | 0 | 2 | 7 | 170 | 11 | 0 | 3 |
| openai/gpt-6.2-astra/reasoning-high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| openai/gpt-6.2-astra/reasoning-medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| openai/gpt-6.2-sol/reasoning-high | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| openai/gpt-6.2-sol/reasoning-medium | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| qwen/qwen3.8-27b/no-thinking | 0 | 0 | 52 | 23 | 9 | 0 | 2 |
| qwen/qwen3.8-27b/thinking-xhigh | 0 | 0 | 24 | 17 | 7 | 0 | 3 |
| z-ai/glm-4.6v-flash/no-thinking | 0 | 0 | 117 | 415 | 29 | 0 | 8 |
| z-ai/glm-4.6v-flash/thinking | 0 | 0 | 73 | 292 | 6 | 4 | 1 |
| **all** | 0 | 2 | 282 | 1101 | 90 | 7 | 20 |

## Corrections (stage 1b)

No extraction needed a structural correction; the corrected copies have the same content as the extractions.
