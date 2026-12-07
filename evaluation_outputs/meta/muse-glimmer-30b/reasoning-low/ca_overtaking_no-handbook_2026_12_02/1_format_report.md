# Format check: ca_overtaking_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 16 · 8 |
| **Format validity** | **15 of 16 rules without a format error (93.8%)** |
| Errors | 2 (1 in rules, 1 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 1 | 0 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PASS-GEN-03 (rule 16)**: «right-hand» → «left-hand»
  - fields: `WHEN driving slower than the normal speed of traffic on a highway, the DRIVER SHOULD NOT drive in the right-hand lane to allow faster traffic to PASS.`
  - statement: `WHEN driving slower than the normal speed of traffic on a highway, the DRIVER SHOULD NOT drive in the left-hand lane to allow faster traffic to PASS.`

## 4. Ids: ids and numbering (1)

- group GEN is split into 2 separate runs (groups must be contiguous)
