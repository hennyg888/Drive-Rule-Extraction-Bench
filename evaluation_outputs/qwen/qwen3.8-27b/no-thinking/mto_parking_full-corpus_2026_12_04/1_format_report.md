# Format check: mto_parking_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 28 · 3 |
| **Format validity** | **27 of 28 rules without a format error (96.4%)** |
| Errors | 1 (1 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PRK-PROH-03 (rule 4)**: dropped «crosswalk OR block a»
  - fields: `WHEN the vehicle is parked, the DRIVER SHOULD NOT park where it will block a vehicle already parked OR block a sidewalk OR block a crosswalk OR block a pedestrian crossing OR block a road entrance.`
  - statement: `WHEN the vehicle is parked, the DRIVER SHOULD NOT park where it will block a vehicle already parked OR block a sidewalk OR block a pedestrian crossing OR block a road entrance.`
