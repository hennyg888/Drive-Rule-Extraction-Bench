# Candidate evaluation: stage 3 summary (field agreement)

Stage 3 of the candidate evaluation pipeline was run on 2026-12-07 on all 351 candidate extractions. It took 13 seconds, made no LLM calls and produced no warnings: no match id from stage 2 was missing from its extraction. The full protocol is in `candidate_check_pipeline_plan.md` (§Stage 3); the stage 2 run that it builds on is in the same file (§Stage 2, Full run).

## What stage 3 measures

Stage 3 compares the fields of each **matched** gold rule (status `covered` or `partial` in stage 2) with the extracted rules in its `by` list. It reads the stage 1b corrected copy and maps vocabulary through stage 2's `vocab_map`.

| Field | Metric |
|---|---|
| modal | exact agreement; same polarity (positive vs NOT); differences split by stage 2's verdict (`covered`: usually a rewording with the same meaning; `partial`: a real strength error) |
| force | exact agreement |
| actor | **actor family** (the actor the term is a role of, e.g. PASSER → DRIVER), head term, whole actor |
| evidence | block-level precision and recall against the gold citations (pooled over a split), plus section-level recall. n/a for no-handbook. For no-images, figure ids are removed from the gold citations first |
| vague terms | share of the gold rule's vague terms found among the extracted rule's (fuzzy match), and the reverse |
| penalty | gold penalties kept; penalties added where the gold rule has none |
| vocabulary | share of gold terms mapped; extraction terms with no gold equivalent ("invented") |

These are **secondary metrics**: they average over matched pairs only, so an extraction that matches 5 rules can score high on them. Always read them next to coverage, which is the stage 2 recall.

## How to generate it

Stage 3 needs each extraction's `2_match.json` (stage 2) and `1b_format_corrected.json` (stage 1b). Both already exist for all 351 extractions.

```
python error_check_pipelines/candidate/field_agreement.py --all
```

- `--all`: every extraction with a stage 2 match. It writes each extraction's report and the two summary files, and skips extractions with no `2_match.json`.
- `field_agreement.py <extraction json> ...`: just those extractions, with no summary.
- `--match <file>` and `--out-dir <dir>` (one extraction only): use another stage 2 answer, or write the reports elsewhere (as in `evaluation_outputs/test_validation/`).

The earlier stages, for reference:

| Stage | Command | Cost |
|---|---|---|
| 1 and 1b: format check and correction | `python error_check_pipelines/candidate/run_format.py --all` | free, ~1 min |
| 2: semantic match | `python error_check_pipelines/candidate/run_match.py --all` (OpenRouter batch; `--dry-run` estimates the cost; `--resume runs/<folder>` collects an interrupted batch; extractions with a `2_match.json` are skipped unless `--force`) | ~$33 for all, paid |
| 3: field agreement | `python error_check_pipelines/candidate/field_agreement.py --all` | free, ~15 s |

## Where to read the results

```
evaluation_outputs/
  format_summary.md / .csv          stage 1: format validity by extractor × modality, errors by check
  fields_summary.md                 stage 3: extractor × modality means, plus the penalty and vocabulary counts
  fields_summary.csv                stage 3: one row per extraction, every stage 3 metric
  <provider>/<model>[/<mode>]/<extraction stem>/
    1_format_report.md / .json      stage 1, on the extraction as written
    1b_format_corrected.json        stage 1b's corrected copy, read by stages 2 and 3
    1b_format_corrections.md / .json
    2_match.json / .md              stage 2: label per gold rule and per extracted rule, vocab_map, reasons
    3_fields.json / .md             stage 3: summary table, then every disagreement (modal, force, actor,
                                    evidence with no block in common, vague terms not found, penalties)
runs/<time>-eval-match-*/           stage 2 run folders: meta.json (model, prompt hashes, batch ids,
                                    per-call usage and cost), requests, raw responses, truncated.md
```

Precision, F1 and the conflict rate (§Metrics in the plan) are not computed yet: `score.py` and `report.py` are still to be built. Until then, stage 2 recall can be read from the label counts at the top of each `2_match.md`.

## Results

### By modality (mean over the 117 extractions of each modality, all extractors)

| Modality | matched pairs | modal exact | modal polarity | force | actor family | evidence P | evidence R | section R | vague R | vocab mapped | penalty kept | penalty added | invented vocab |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| full-corpus | 5,271 | 84.1% | 93.2% | 73.3% | 99.7% | 81.5% | 68.0% | 88.7% | 38.9% | 38.1% | 126/204 | 122 | 288 |
| no-images | 5,386 | 84.9% | 92.9% | 74.0% | 98.8% | 84.8% | 70.5% | 89.1% | 39.9% | 34.7% | 126/203 | 136 | 244 |
| no-handbook | 2,907 | 79.5% | 89.1% | 50.8% | 99.6% | n/a | n/a | n/a | 16.7% | 31.2% | 75/202 | 215 | 625 |

The counts (the last three columns) are sums over the modality's extractions.

### By extractor, full-corpus

| Extractor | modal exact | force | evidence P | evidence R | section R | vague R | vocab mapped | penalty kept | penalty added | invented vocab |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gpt-6.2-astra reasoning-high | 88.2% | 91.1% | 70.1% | 90.3% | 96.8% | 64.4% | 69.5% | 27/28 | 29 | 24 |
| gpt-6.2-astra reasoning-medium | 88.8% | 92.6% | 74.0% | 89.5% | 97.0% | 60.3% | 52.1% | 24/27 | 37 | 17 |
| gpt-6.2-sol reasoning-high | 90.0% | 91.9% | 72.0% | 90.9% | 96.7% | 65.4% | 55.9% | 27/28 | 18 | 37 |
| gpt-6.2-sol reasoning-medium | 89.0% | 92.0% | 73.9% | 89.7% | 96.0% | 64.6% | 55.1% | 20/26 | 15 | 23 |
| claude-opus-5.5 | 92.6% | 92.8% | 93.8% | 85.4% | 95.7% | 59.3% | 92.4% | 16/23 | 3 | 6 |
| qwen3.8-27b thinking-xhigh | 85.3% | 84.0% | 95.6% | 72.7% | 90.4% | 40.1% | 38.9% | 7/17 | 11 | 44 |
| gemma-4-31b thinking | 76.7% | 46.5% | 92.8% | 55.4% | 87.4% | 36.4% | 29.0% | 1/12 | 2 | 30 |
| gemma-4-31b no-thinking | 86.8% | 60.6% | 97.4% | 59.7% | 87.8% | 22.9% | 17.3% | 0/4 | 2 | 10 |
| muse-glimmer-30b reasoning-high | 83.9% | 62.6% | 97.7% | 56.3% | 84.9% | 26.4% | 21.0% | 1/11 | 2 | 19 |
| muse-glimmer-30b reasoning-low | 83.0% | 55.5% | 95.2% | 56.1% | 82.4% | 21.8% | 21.4% | 1/10 | 1 | 20 |
| qwen3.8-27b no-thinking | 78.6% | 66.5% | 93.0% | 59.3% | 82.8% | 24.7% | 15.2% | 0/8 | 1 | 10 |
| glm-4.6v-flash thinking | 81.6% | 54.2% | 53.3% | 41.0% | 81.0% | 5.6% | 15.1% | 1/4 | 0 | 29 |
| glm-4.6v-flash no-thinking | 68.9% | 62.9% | 51.0% | 38.2% | 73.9% | 14.5% | 12.7% | 1/6 | 1 | 19 |

The no-images and no-handbook rows are in `evaluation_outputs/fields_summary.md`.

### Findings

- **Evidence:**
  - GPT-6.2 cites the most: recall about 90%, precision only 70–79%.
  - The small models (Gemma, Muse, Qwen) cite carefully but miss a lot: precision 93–98%, recall 55–73%.
  - Opus is the most balanced (93.8% precision, 85.4% recall).
  - GLM is low on both: about 40% recall, 51–63% precision.
  - At section level, recall is 74–97% throughout, so most misses are a nearby block in the right section.
- **Force:** it separates the models clearly.
  - About 90% for GPT and Opus, 84% for Qwen thinking, 46–72% for the small models.
  - Without the handbook it falls to 32–66% for everyone (mean 73% → 51%), so the force label comes largely from the handbook's own wording.
- **Vague terms:** they also follow model strength: 60–71% for GPT and Opus, 5–50% for the others. They fall sharply without the handbook (mean 39% → 17%), since vague wording is copied from the text.
- **Modal:**
  - Exact agreement is 74–93% almost everywhere and separates the models little.
  - Of 2,040 modal differences, 1,093 are on `covered` pairs, mostly rewordings with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x"). Modal exact is therefore a weak signal; stage 2's strength judgements carry the meaning.
- **Actor family:** about 100% everywhere, so no signal. The one dip is GLM no-thinking no-images (88.9%).
- **Penalties:**
  - Of the 609 matched gold rules with a penalty, the extracted rules kept it in 327 (54%). Extractions also added a penalty in 473 matches where the gold rule has none.
  - With the handbook, GPT-6.2 nearly always keeps the gold penalty (20–27 of 26–28) but also adds the most (15–38 per cell). Opus keeps 14–16 of 20–23 and adds few (3–6).
  - The small models rarely keep one (mostly 0–1 of 4–15) and add few. Qwen thinking-xhigh is the exception, keeping 7 of 12–17.
  - Without the handbook, GPT drops to 4–12 kept. Opus keeps 21 of 23 and adds 69, which suggests it supplies penalties from prior knowledge.
- **Vocabulary:**
  - Opus full-corpus maps 92% of the gold terms and invents only 6. This is the known bias: the gold vocabularies were built from those drafts.
  - Opus without images maps 70%, GPT 40–70%, the small models 5–39%.
  - Invented terms are highest without the handbook (Opus 103, Qwen thinking 97, Muse high 70, GPT 32–61), where no handbook wording anchors the terms.
  - Invented-vocab counts are raw totals, so they grow with the size of an extraction's vocabulary. They are not normalized across models.
- **Modality:**
  - No-images is close to full-corpus on every field.
  - GPT's evidence precision rises in no-images (70 → 77%). This is partly mechanical: figure ids are removed from the gold citations, so there is less to cite.
  - No-handbook mainly hurts force, vague terms and penalties. Modal and actor barely change.

### Context: stage 2 recall

Recall = (covered + 0.5 × partial) / gold rules, averaged over the 9 gold sets; from the stage 2 run of 2026-12-06/07:

| Extractor | Full-corpus | No-images | No-handbook |
|---|---:|---:|---:|
| gpt-6.2-astra reasoning-high | 0.92 | 0.89 | 0.56 |
| gpt-6.2-sol reasoning-high | 0.91 | 0.87 | 0.47 |
| gpt-6.2-astra reasoning-medium | 0.90 | 0.88 | 0.42 |
| gpt-6.2-sol reasoning-medium | 0.88 | 0.86 | 0.42 |
| claude-opus-5.5 | 0.84 | 0.82 | 0.38 |
| qwen3.8-27b thinking-xhigh | 0.62 | 0.63 | 0.16 |
| gemma-4-31b thinking | 0.39 | 0.42 | 0.11 |
| muse-glimmer-30b reasoning-high | 0.32 | 0.32 | 0.11 |
| qwen3.8-27b no-thinking | 0.30 | 0.33 | 0.11 |
| gemma-4-31b no-thinking | 0.30 | 0.30 | 0.09 |
| muse-glimmer-30b reasoning-low | 0.27 | 0.27 | 0.09 |
| glm-4.6v-flash thinking | 0.19 | 0.18 | 0.05 |
| glm-4.6v-flash no-thinking | 0.18 | 0.24 | 0.06 |

The low-recall extractors' stage 3 numbers rest on few matched pairs (e.g. GLM no-handbook: 4–7 matched gold rules per extraction), so their field-agreement values are noisy.
