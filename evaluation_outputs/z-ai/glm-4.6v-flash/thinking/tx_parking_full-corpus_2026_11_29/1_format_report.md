# Format check: tx_parking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 15 · 10 |
| **Format validity** | **0 of 15 rules without a format error (0.0%)** |
| Errors | 30 (30 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:01 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 30 | 15 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (30)

- **PARK-PROHIBITED-01 (rule 1)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-01)
- group code 'PROHIBITED-SITUATIONS' is not 2-5 capital letters: 15 rules (PARK-PROHIBITED-01 (rule 1), PARK-PROHIBITED-02 (rule 2), PARK-PROHIBITED-03 (rule 3), PARK-PROHIBITED-04 (rule 4), PARK-PROHIBITED-05 (rule 5), PARK-PROHIBITED-06 (rule 6), PARK-PROHIBITED-07 (rule 7), PARK-PROHIBITED-08 (rule 8), PARK-PROHIBITED-09 (rule 9), PARK-PROHIBITED-10 (rule 10), PARK-PROHIBITED-11 (rule 11), PARK-PROHIBITED-12 (rule 12), … (3 more))
- **PARK-PROHIBITED-02 (rule 2)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-02)
- **PARK-PROHIBITED-03 (rule 3)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-03)
- **PARK-PROHIBITED-04 (rule 4)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-04)
- **PARK-PROHIBITED-05 (rule 5)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-05)
- **PARK-PROHIBITED-06 (rule 6)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-06)
- **PARK-PROHIBITED-07 (rule 7)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-07)
- **PARK-PROHIBITED-08 (rule 8)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-08)
- **PARK-PROHIBITED-09 (rule 9)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-09)
- **PARK-PROHIBITED-10 (rule 10)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-10)
- **PARK-PROHIBITED-11 (rule 11)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-11)
- **PARK-PROHIBITED-12 (rule 12)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-12)
- **PARK-PROHIBITED-13 (rule 13)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-13)
- **PARK-PROHIBITED-14 (rule 14)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-14)
- **PARK-PROHIBITED-15 (rule 15)**: id is not topic-group-number (PARK-PROHIBITED-SITUATIONS-15)
