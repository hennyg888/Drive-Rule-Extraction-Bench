# Format check: ca_parking_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 15 · 3 |
| **Format validity** | **0 of 15 rules without a format error (0.0%)** |
| Errors | 32 (30 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 32 | 15 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (32)

- **PARK-PROHIB-01 (rule 1)**: id is not topic-group-number (parking-PROHIB-01)
- group code 'PROHIB' is not 2-5 capital letters: 10 rules (PARK-PROHIB-01 (rule 1), PARK-PROHIB-02 (rule 2), PARK-PROHIB-03 (rule 3), PARK-PROHIB-04 (rule 4), PARK-PROHIB-05 (rule 5), PARK-PROHIB-06 (rule 6), PARK-PROHIB-07 (rule 7), PARK-PROHIB-08 (rule 8), PARK-PROHIB-09 (rule 9), PARK-PROHIB-10 (rule 10))
- **PARK-PROHIB-02 (rule 2)**: id is not topic-group-number (parking-PROHIB-02)
- **PARK-PROHIB-03 (rule 3)**: id is not topic-group-number (parking-PROHIB-03)
- **PARK-PROHIB-04 (rule 4)**: id is not topic-group-number (parking-PROHIB-04)
- **PARK-PROHIB-05 (rule 5)**: id is not topic-group-number (parking-PROHIB-05)
- **PARK-PROHIB-06 (rule 6)**: id is not topic-group-number (parking-PROHIB-06)
- **PARK-PROHIB-07 (rule 7)**: id is not topic-group-number (parking-PROHIB-07)
- **PARK-PROHIB-08 (rule 8)**: id is not topic-group-number (parking-PROHIB-08)
- **PARK-PROHIB-09 (rule 9)**: id is not topic-group-number (parking-PROHIB-09)
- **PARK-PROHIB-10 (rule 10)**: id is not topic-group-number (parking-PROHIB-10)
- **PARK-PERMIT-11 (rule 11)**: id is not topic-group-number (parking-PERMIT-11)
- **PARK-PERMIT-11 (rule 11)**: group code 'PERMIT' is not 2-5 capital letters
- **PARK-ADVICE-12 (rule 12)**: id is not topic-group-number (parking-ADVICE-12)
- group code 'ADVICE' is not 2-5 capital letters: 4 rules (PARK-ADVICE-12 (rule 12), PARK-ADVICE-13 (rule 13), PARK-ADVICE-14 (rule 14), PARK-ADVICE-15 (rule 15))
- **PARK-ADVICE-13 (rule 13)**: id is not topic-group-number (parking-ADVICE-13)
- **PARK-ADVICE-14 (rule 14)**: id is not topic-group-number (parking-ADVICE-14)
- **PARK-ADVICE-15 (rule 15)**: id is not topic-group-number (parking-ADVICE-15)
- group PERMIT: numbers 11 (expected 01)
- group ADVICE: numbers 12, 13, 14, 15 (expected 01, 02, 03, 04)
