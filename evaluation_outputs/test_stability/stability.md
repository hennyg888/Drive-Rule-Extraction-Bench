# Stage 2 judge stability

**Question.** Does the semantic-match judge give the same labels when it judges the same extraction again?

**Method** (2026-12-08). 7 extractions spanning all 3 handbooks, topics and modalities and 6 model families were
judged twice more with the frozen stage 2 protocol (same judge, prompts, gold sets and scope notes; `--sync`),
into `run1/` and `run2/`. With the original judgement in `evaluation_outputs/`, each has 3 independent
judgements. `compare_runs.py` compares them (free).

```
python error_check_pipelines/candidate/run_match.py --sync --out-root evaluation_outputs/test_stability/run1 <7 files>
python error_check_pipelines/candidate/run_match.py --sync --out-root evaluation_outputs/test_stability/run2 <7 files>
python evaluation_outputs/test_stability/compare_runs.py
```

Run folders: `runs/20261208-142032-eval-match-7-extractions` ($1.69), `runs/20261208-142932-eval-match-7-extractions`
($1.67). Total **$3.36**; no request failed or hit the output cap.

## Results

| Extraction | Extractor | Gold | Extracted | Coverage (orig, r1, r2) | Range | Gold same x3 | Extracted same x3 |
|---|---|---:|---:|---|---:|---:|---:|
| tx_overtaking_no-images_2026_11_27 | anthropic\claude-opus-5.5 | 58 | 56 | 0.84, 0.84, 0.84 | 0.000 | 91.4% | 96.4% |
| tx_parking_no-handbook_2026_12_01 | google\gemma-4-31b-it\thinking | 59 | 13 | 0.13, 0.13, 0.12 | 0.008 | 98.3% | 84.6% |
| ca_parking_full-corpus_2026_12_01 | meta\muse-glimmer-30b\reasoning-high | 64 | 32 | 0.46, 0.45, 0.45 | 0.008 | 98.4% | 96.9% |
| tx_turning_no-handbook_2026_12_02 | openai\gpt-6.2-astra\reasoning-high | 60 | 67 | 0.59, 0.63, 0.67 | 0.075 | 81.7% | 91.0% |
| mto_overtaking_full-corpus_2026_11_23 | openai\gpt-6.2-sol\reasoning-medium | 77 | 77 | 0.86, 0.85, 0.86 | 0.013 | 96.1% | 97.4% |
| ca_turning_no-images_2026_12_02 | qwen\qwen3.8-27b\thinking-xhigh | 85 | 93 | 0.76, 0.77, 0.77 | 0.006 | 95.3% | 97.8% |
| mto_parking_no-images_2026_12_04 | z-ai\glm-4.6v-flash\no-thinking | 90 | 15 | 0.36, 0.36, 0.36 | 0.000 | 97.8% | 100.0% |

Gold rules: 493, same label in all 3 runs: 94.5%, Fleiss kappa 0.936
Extracted rules: 353, same label in all 3 runs: 95.8%, Fleiss kappa 0.922
Gold-rule disagreements by label set: {('missing', 'partial'): 7, ('covered', 'partial'): 17, ('covered', 'missing', 'partial'): 1, ('covered', 'missing'): 2}

- **Labels are stable:** 94.5% of gold-rule labels and 95.8% of extracted-rule labels are the same in all three
  judgements (Fleiss' κ 0.94 and 0.92).
- **Disagreements are almost all neighbouring labels:** 24 of 27 unstable gold rules move between partial and
  covered or partial and missing; only 3 move between covered and missing.
- **Coverage barely moves:** the range across the three judgements is at most 0.013 for 6 of the 7 extractions.
  The exception is GPT-6.2 Astra's closed-book TX turning extraction (0.59–0.67): 11 of its 60 gold rules change label,
  mostly between covered and partial. A likely reason (not verified) is that closed-book rules paraphrase the
  law in their own terms, which makes full versus partial matches harder to call.
