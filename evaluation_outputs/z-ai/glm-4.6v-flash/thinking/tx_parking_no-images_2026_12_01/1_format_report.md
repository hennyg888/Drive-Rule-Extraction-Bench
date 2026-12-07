# Format check: tx_parking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 16 · 3 |
| **Format validity** | **0 of 16 rules without a format error (0.0%)** |
| Errors | 16 (16 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:01 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 16 | 16 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (16)

- **PARKING_GEN-01 (rule 1)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-01)
- **PARKING_GEN-02 (rule 2)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-02)
- **PARKING_GEN-03 (rule 3)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-03)
- **PARKING_GEN-04 (rule 4)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-04)
- **PARKING_GEN-05 (rule 5)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-05)
- **PARKING_GEN-06 (rule 6)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-06)
- **PARKING_GEN-07 (rule 7)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-07)
- **PARKING_GEN-08 (rule 8)**: id is not topic-group-number (parking_stopping_standing_prohibitions-GEN-08)
- **PARKING_SPEC-01 (rule 9)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-01)
- **PARKING_SPEC-02 (rule 10)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-02)
- **PARKING_SPEC-03 (rule 11)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-03)
- **PARKING_SPEC-04 (rule 12)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-04)
- **PARKING_SPEC-05 (rule 13)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-05)
- **PARKING_SPEC-06 (rule 14)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-06)
- **PARKING_SPEC-07 (rule 15)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-07)
- **PARKING_SPEC-08 (rule 16)**: id is not topic-group-number (parking_stopping_standing_prohibitions-SPEC-08)
