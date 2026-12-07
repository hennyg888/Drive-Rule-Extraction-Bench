# Format check: tx_parking_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 12 · 4 |
| **Format validity** | **11 of 12 rules without a format error (91.7%)** |
| Errors | 1 (1 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:53 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 1 | 1 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (1)

- **STOP-GEN-01 (rule 10)**: id is not topic-group-number (PARK-STOP-01)
