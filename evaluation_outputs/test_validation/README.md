# Stage 3 validation with hand-made stage 2 matches

**Purpose.** Check that stage 3 (`error_check_pipelines/candidate/field_agreement.py`) works with stage 2's answer format across the three input modalities and across extractors of very different strength, before stage 2 exists. Output size (rule count) stands in for extractor strength.

**Method.** Claude (Opus 5.5) wrote the stage 2 matches by hand in place of the stage 2 judge (2026-12-05), reading each extraction's `1b_format_corrected.json` against its gold set and applying the plan's labels (`candidate_check_pipeline_plan.md`, Stage 2):

- a gold rule is `covered` when all of it is present (in one extracted rule or several together), `partial` when one dimension is off, `missing` otherwise;
- an extracted rule is `match`, `conflict`, `duplicate`, `out_of_scope` or `extra`.

These matches are one careful reader's judgment, not ground truth. Here they test the plumbing and the metrics. Once stage 2 exists, they also serve as fixed reference labels: the plan's validation step 3 compares the stage 2 judge's labels with them by script, with no human check.

**Files.** `make_matches.py` holds every judgment (with a reason for each partial, conflict and out-of-scope rule) and writes `<extractor>/<stem>/2_match.json`. `run_validation.py` runs stage 3 on them, writing `3_fields.md` / `.json` next to each match and `fields_summary.md` / `.csv` here. Nothing outside this folder is written.

```
python evaluation_outputs/test_validation/make_matches.py
python evaluation_outputs/test_validation/run_validation.py
```

## The seven extractions

Overtaking, which has the two smallest gold sets (TX 58 rules, CA 52). Coverage = (covered + 0.5 · partial) / gold rules.

| Modality | Gold | Extractor | Rules | Gold covered / partial / missing | Coverage | Extracted rules |
|---|---|---|---:|---|---:|---|
| full-corpus | TX | z-ai/glm-4.6v-flash/no-thinking | 6 | 2 / 10 / 46 | 0.12 | 5 match, 1 extra |
| full-corpus | TX | google/gemma-4-31b-it/thinking | 31 | 23 / 9 / 26 | 0.47 | 29 match, 1 extra, 1 out of scope |
| full-corpus | CA | openai/gpt-6.2-sol/reasoning-medium | 63 | 44 / 5 / 3 | 0.89 | 49 match, 12 extra, 1 duplicate, 1 out of scope |
| no-images | CA | qwen/qwen3.8-27b/no-thinking | 15 | 12 / 6 / 34 | 0.29 | 15 match |
| no-images | TX | meta/muse-glimmer-30b/reasoning-low | 25 | 12 / 10 / 36 | 0.29 | 24 match, 1 extra |
| no-handbook | CA | google/gemma-4-31b-it/no-thinking | 9 | 1 / 7 / 44 | 0.09 | 6 match, 1 conflict, 2 extra |
| no-handbook | TX | openai/gpt-6.2-astra/reasoning-high | 57 | 33 / 11 / 14 | 0.66 | 37 match, 18 extra, 1 conflict, 1 out of scope |

The matches cover every case stage 3 must handle:

- splits: a gold rule covered by several extracted rules, up to 3 (e.g. TX PASS-PROC-06 by Astra's C1, C30, C31);
- merges: one extracted rule covering several gold rules, up to 5 (GLM's C3, a whole passing procedure in one rule, which `score.py` will flag for fan-out above 3);
- conflicts, a duplicate, out-of-scope rules;
- a rule copied from the extraction prompt's Ontario example: GLM's pedestrian-crossover rule in a Texas extraction, labelled `extra`.

## Results

Field agreement per extraction is in `fields_summary.md`; the disagreements behind each number are in each `3_fields.md`.

- **The formats fit.** All seven runs completed with no warnings: every `Ck` and gold id stage 2 named resolved, splits pooled their evidence, and evidence was n/a for no-handbook as intended.
- **The numbers follow the extractors.** Evidence recall: GPT-6.2 Sol 83%, Gemma 72%, Qwen 72%, Muse 67%, GLM 16%. GLM's merged procedure cites a few blocks for five gold rules, so its block-level recall is low, but its section recall (71%) shows it is citing the right part of the handbook.
- **No-handbook can score well on meaning.** GPT-6.2 Astra with no handbook covers 66% of the TX gold set. Its 18 `extra` rules are mostly real Texas statutes the handbook doesn't state (ferry approaches, caravans, truck lane restrictions). The evaluation is autonomous, so they simply count as unmatched against precision, the same way for every extractor; the gold set is not revised.

## What the validation changed in stage 3

1. **Actor family added.** The head-term measure counted PASSER vs DRIVER as a mismatch, although the gold vocabulary defines PASSER as "the driver making a PASS". That made actor agreement mostly a vocabulary-naming metric (GPT-6.2 Sol 53%, Qwen 28%). Stage 3 now also reports **actor family**: a term is followed through its vocabulary definition to the actor it is a role of (PASSER → DRIVER; Gemma's BEING PASSED, "the driver who is being overtaken", → DRIVER). Different actors stay apart (CYCLIST, TRUCK, MOTORCYCLE). Family agreement is 100% in all seven runs, as expected when stage 2 only matches rules with the same actor; the head term is kept as the stricter measure.
2. **Modal differences split by stage 2's verdict.** Of the modal differences on pairs judged `covered`, all were rewordings with the same meaning, such as "MUST NOT move back UNLESS the front is visible" vs "MUST wait until the front is visible", or MAY ONLY vs MUST NOT otherwise. Astra has 12 such pairs and 4 on partial pairs. The report now counts differences on covered and partial pairs separately and shows the stage 2 verdict next to each difference, so a real strength error (partial, strength) is not confused with a rewording.

## Other observations

- **Force agreement is low for some extractors** (Gemma 12–24%) because they label every MUST rule REQUIREMENT where the gold sets mostly use INSTRUCTION. This is a real difference in labelling, not a bug.
- **Vague-term agreement is low everywhere** (0–50% recall). Extractors flag different vague terms from the gold set, or almost none (Muse 3%). It is noisy and should stay a minor secondary metric.
- **Vocabulary mapping share is low** (6–44%) because small extractions define few terms. It mostly measures how much vocabulary an extractor writes.
