# Format check: mto_overtaking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 22 · 5 |
| **Format validity** | **20 of 22 rules without a format error (90.9%)** |
| Errors | 4 (2 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 4 | 2 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (4)

- **PASS-NIGHT-01 (rule 15)**: id is not topic-group-number (PASS-PROC-04)
- **PASS-NIGHT-02 (rule 16)**: id is not topic-group-number (PASS-PROC-05)
- group PROC is split into 2 separate runs (groups must be contiguous)
- group PROC: numbers 01, 02, 03, 04, 04, 05 (expected 01, 02, 03, 04, 05, 06)
