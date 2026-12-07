# Field agreement summary

Stage 3 of the candidate check pipeline, run 2026-12-07 14:51, on 351 extractions with a stage 2 match. Each value is the mean over the cell's extractions (each extraction's own value is a mean over its matched gold rules). Secondary metrics: read them next to coverage. The last three columns are counts summed over the cell's extractions: *penalty kept* = matched gold rules with a penalty whose extracted rules kept one / matched gold rules with a penalty; *penalty added* = matches where the extracted rules have a penalty and the gold rule has none; *invented vocab* = extraction vocabulary terms with no gold equivalent in stage 2's `vocab_map`. One row per extraction is in `fields_summary.csv`.

| Extractor | Modality | n | modal exact | modal polarity | force | actor family | evidence P | evidence R | section R | vague R | vocab mapped | penalty kept | penalty added | invented vocab |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| anthropic/claude-opus-5.5 | full-corpus | 9 | 92.6% | 97.3% | 92.8% | 100.0% | 93.8% | 85.4% | 95.7% | 59.3% | 92.4% | 16/23 | 3 | 6 |
| anthropic/claude-opus-5.5 | no-images | 9 | 88.7% | 92.8% | 89.5% | 100.0% | 95.3% | 82.6% | 95.5% | 58.4% | 69.6% | 14/20 | 6 | 16 |
| anthropic/claude-opus-5.5 | no-handbook | 9 | 78.0% | 89.4% | 53.0% | 100.0% | n/a | n/a | n/a | 14.7% | 60.9% | 21/23 | 69 | 103 |
| google/gemma-4-31b-it/no-thinking | full-corpus | 9 | 86.8% | 93.2% | 60.6% | 100.0% | 97.4% | 59.7% | 87.8% | 22.9% | 17.3% | 0/4 | 2 | 10 |
| google/gemma-4-31b-it/no-thinking | no-images | 9 | 83.8% | 92.0% | 60.4% | 98.7% | 97.4% | 67.5% | 87.6% | 30.9% | 19.1% | 0/4 | 3 | 8 |
| google/gemma-4-31b-it/no-thinking | no-handbook | 9 | 86.5% | 93.7% | 47.6% | 100.0% | n/a | n/a | n/a | 20.4% | 19.1% | 2/9 | 17 | 15 |
| google/gemma-4-31b-it/thinking | full-corpus | 9 | 76.7% | 87.7% | 46.5% | 99.6% | 92.8% | 55.4% | 87.4% | 36.4% | 29.0% | 1/12 | 2 | 30 |
| google/gemma-4-31b-it/thinking | no-images | 9 | 74.0% | 89.7% | 54.2% | 100.0% | 92.9% | 62.5% | 87.0% | 29.0% | 25.2% | 1/8 | 4 | 13 |
| google/gemma-4-31b-it/thinking | no-handbook | 9 | 75.4% | 91.8% | 35.4% | 100.0% | n/a | n/a | n/a | 8.6% | 24.0% | 2/7 | 24 | 24 |
| meta/muse-glimmer-30b/reasoning-high | full-corpus | 9 | 83.9% | 92.3% | 62.6% | 100.0% | 97.7% | 56.3% | 84.9% | 26.4% | 21.0% | 1/11 | 2 | 19 |
| meta/muse-glimmer-30b/reasoning-high | no-images | 9 | 84.4% | 94.1% | 58.4% | 100.0% | 98.4% | 63.4% | 85.7% | 29.2% | 25.5% | 1/10 | 1 | 16 |
| meta/muse-glimmer-30b/reasoning-high | no-handbook | 9 | 91.0% | 97.0% | 41.8% | 100.0% | n/a | n/a | n/a | 10.5% | 27.3% | 0/10 | 2 | 70 |
| meta/muse-glimmer-30b/reasoning-low | full-corpus | 9 | 83.0% | 92.5% | 55.5% | 100.0% | 95.2% | 56.1% | 82.4% | 21.8% | 21.4% | 1/10 | 1 | 20 |
| meta/muse-glimmer-30b/reasoning-low | no-images | 9 | 85.3% | 94.0% | 60.0% | 100.0% | 95.2% | 58.8% | 80.8% | 9.8% | 15.5% | 1/12 | 1 | 13 |
| meta/muse-glimmer-30b/reasoning-low | no-handbook | 9 | 85.8% | 94.8% | 32.0% | 100.0% | n/a | n/a | n/a | 8.3% | 27.3% | 1/8 | 0 | 38 |
| openai/gpt-6.2-astra/reasoning-high | full-corpus | 9 | 88.2% | 93.4% | 91.1% | 99.9% | 70.1% | 90.3% | 96.8% | 64.4% | 69.5% | 27/28 | 29 | 24 |
| openai/gpt-6.2-astra/reasoning-high | no-images | 9 | 88.9% | 93.4% | 91.8% | 99.8% | 77.0% | 90.3% | 97.0% | 66.9% | 61.4% | 26/27 | 32 | 31 |
| openai/gpt-6.2-astra/reasoning-high | no-handbook | 9 | 80.7% | 90.6% | 66.0% | 99.7% | n/a | n/a | n/a | 31.3% | 50.4% | 12/25 | 13 | 60 |
| openai/gpt-6.2-astra/reasoning-medium | full-corpus | 9 | 88.8% | 93.2% | 92.6% | 100.0% | 74.0% | 89.5% | 97.0% | 60.3% | 52.1% | 24/27 | 37 | 17 |
| openai/gpt-6.2-astra/reasoning-medium | no-images | 9 | 87.6% | 92.8% | 90.0% | 99.8% | 78.5% | 87.8% | 96.3% | 62.5% | 55.8% | 24/26 | 38 | 23 |
| openai/gpt-6.2-astra/reasoning-medium | no-handbook | 9 | 77.1% | 86.2% | 60.3% | 99.7% | n/a | n/a | n/a | 23.0% | 40.7% | 4/23 | 3 | 32 |
| openai/gpt-6.2-sol/reasoning-high | full-corpus | 9 | 90.0% | 93.6% | 91.9% | 99.9% | 72.0% | 90.9% | 96.7% | 65.4% | 55.9% | 27/28 | 18 | 37 |
| openai/gpt-6.2-sol/reasoning-high | no-images | 9 | 87.9% | 93.0% | 89.2% | 99.9% | 78.9% | 90.2% | 96.6% | 70.1% | 55.3% | 24/26 | 20 | 21 |
| openai/gpt-6.2-sol/reasoning-high | no-handbook | 9 | 80.4% | 87.6% | 60.5% | 99.2% | n/a | n/a | n/a | 23.9% | 49.9% | 11/25 | 19 | 61 |
| openai/gpt-6.2-sol/reasoning-medium | full-corpus | 9 | 89.0% | 94.4% | 92.0% | 100.0% | 73.9% | 89.7% | 96.0% | 64.6% | 55.1% | 20/26 | 15 | 23 |
| openai/gpt-6.2-sol/reasoning-medium | no-images | 9 | 88.4% | 93.4% | 88.8% | 100.0% | 78.6% | 88.7% | 96.0% | 71.0% | 49.7% | 25/27 | 22 | 20 |
| openai/gpt-6.2-sol/reasoning-medium | no-handbook | 9 | 80.6% | 87.3% | 57.6% | 99.0% | n/a | n/a | n/a | 22.1% | 39.4% | 4/24 | 4 | 40 |
| qwen/qwen3.8-27b/no-thinking | full-corpus | 9 | 78.6% | 91.5% | 66.5% | 100.0% | 93.0% | 59.3% | 82.8% | 24.7% | 15.2% | 0/8 | 1 | 10 |
| qwen/qwen3.8-27b/no-thinking | no-images | 9 | 79.4% | 91.9% | 72.5% | 100.0% | 92.3% | 65.5% | 84.8% | 25.9% | 16.3% | 1/15 | 3 | 12 |
| qwen/qwen3.8-27b/no-thinking | no-handbook | 9 | 80.0% | 91.6% | 49.0% | 100.0% | n/a | n/a | n/a | 22.7% | 25.4% | 7/10 | 26 | 38 |
| qwen/qwen3.8-27b/thinking-xhigh | full-corpus | 9 | 85.3% | 92.5% | 84.0% | 99.7% | 95.6% | 72.7% | 90.4% | 40.1% | 38.9% | 7/17 | 11 | 44 |
| qwen/qwen3.8-27b/thinking-xhigh | no-images | 9 | 80.7% | 91.2% | 84.5% | 100.0% | 94.9% | 77.4% | 92.7% | 50.5% | 34.2% | 7/12 | 5 | 15 |
| qwen/qwen3.8-27b/thinking-xhigh | no-handbook | 9 | 84.9% | 91.5% | 49.6% | 100.0% | n/a | n/a | n/a | 10.7% | 24.7% | 1/18 | 0 | 97 |
| z-ai/glm-4.6v-flash/no-thinking | full-corpus | 9 | 68.9% | 94.2% | 62.9% | 99.7% | 51.0% | 38.2% | 73.9% | 14.5% | 12.7% | 1/6 | 1 | 19 |
| z-ai/glm-4.6v-flash/no-thinking | no-images | 9 | 83.7% | 92.2% | 61.4% | 88.9% | 59.5% | 36.6% | 79.1% | 9.9% | 11.0% | 1/11 | 0 | 34 |
| z-ai/glm-4.6v-flash/no-thinking | no-handbook | 9 | 54.0% | 72.7% | 55.4% | 100.0% | n/a | n/a | n/a | 2.9% | 5.0% | 6/11 | 19 | 11 |
| z-ai/glm-4.6v-flash/thinking | full-corpus | 9 | 81.6% | 96.1% | 54.2% | 97.8% | 53.3% | 41.0% | 81.0% | 5.6% | 15.1% | 1/4 | 0 | 29 |
| z-ai/glm-4.6v-flash/thinking | no-images | 9 | 90.1% | 97.7% | 61.5% | 96.8% | 63.1% | 45.4% | 78.7% | 5.0% | 11.9% | 1/5 | 1 | 22 |
| z-ai/glm-4.6v-flash/thinking | no-handbook | 9 | 78.6% | 83.9% | 51.7% | 96.6% | n/a | n/a | n/a | 11.1% | 10.9% | 4/9 | 19 | 36 |
