# Field agreement summary

Stage 3 of the candidate check pipeline, run 2026-12-05 21:42, on 7 extractions with a stage 2 match. Each value is the mean over the cell's extractions (each extraction's own value is a mean over its matched gold rules). Secondary metrics: read them next to coverage. One row per extraction is in `fields_summary.csv`.

| Extractor | Modality | n | modal exact | modal polarity | force | actor family | evidence P | evidence R | section R | vague R | vocab mapped |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-31b-it/no-thinking | no-handbook | 1 | 75.0% | 87.5% | 12.5% | 100.0% | n/a | n/a | n/a | 0.0% | 12.5% |
| google/gemma-4-31b-it/thinking | full-corpus | 1 | 69.7% | 87.9% | 24.2% | 100.0% | 97.9% | 72.3% | 87.0% | 42.7% | 18.8% |
| meta/muse-glimmer-30b/reasoning-low | no-images | 1 | 80.0% | 96.0% | 44.0% | 100.0% | 90.9% | 67.3% | 81.8% | 3.0% | 18.8% |
| openai/gpt-6.2-astra/reasoning-high | no-handbook | 1 | 71.4% | 85.7% | 55.4% | 100.0% | n/a | n/a | n/a | 30.4% | 43.8% |
| openai/gpt-6.2-sol/reasoning-medium | full-corpus | 1 | 90.2% | 94.1% | 92.2% | 100.0% | 84.0% | 83.1% | 94.6% | 50.5% | 43.8% |
| qwen/qwen3.8-27b/no-thinking | no-images | 1 | 61.1% | 83.3% | 83.3% | 100.0% | 88.9% | 71.9% | 88.0% | 45.5% | 6.2% |
| z-ai/glm-4.6v-flash/no-thinking | full-corpus | 1 | 66.7% | 91.7% | 58.3% | 100.0% | 20.8% | 16.0% | 70.8% | 35.7% | 6.2% |
