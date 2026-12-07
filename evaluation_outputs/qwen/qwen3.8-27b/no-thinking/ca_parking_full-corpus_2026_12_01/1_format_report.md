# Format check: ca_parking_full-corpus_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 25 · 6 |
| **Format validity** | **9 of 25 rules without a format error (36.0%)** |
| Errors | 16 (16 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 15 | 15 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (15)

- group code 'PROHIB' is not 2-5 capital letters: 13 rules (PRK-PROHIB-01 (rule 6), PRK-PROHIB-02 (rule 7), PRK-PROHIB-03 (rule 8), PRK-PROHIB-04 (rule 9), PRK-PROHIB-05 (rule 10), PRK-PROHIB-06 (rule 11), PRK-PROHIB-07 (rule 12), PRK-PROHIB-08 (rule 13), PRK-PROHIB-09 (rule 14), PRK-PROHIB-10 (rule 15), PRK-PROHIB-11 (rule 16), PRK-PROHIB-12 (rule 17), … (1 more))
- **PRK-FREEWAY-01 (rule 19)**: group code 'FREEWAY' is not 2-5 capital letters
- **PRK-PARALLEL-01 (rule 24)**: group code 'PARALLEL' is not 2-5 capital letters

## 5. Force/modal: the force allows the modal (1)

- **PRK-CURB-05 (rule 5)**: force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT)
