# Format check: ca_parking_full-corpus_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 13 · 8 |
| **Format validity** | **0 of 13 rules without a format error (0.0%)** |
| Errors | 29 (29 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 3 | 3 | **fail** |
| 4. Ids | ids and numbering | 26 | 13 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (3)

- **PARK-ILLEGAL-07 (rule 7)**: dropped «unless driving a zero-emission vehicle,»
  - fields: `WHEN in a space designated for zero-emission vehicles, the DRIVER MUST NOT park or stop the vehicle unless driving a zero-emission vehicle, UNLESS driving a zero-emission vehicle.`
  - statement: `WHEN in a space designated for zero-emission vehicles, the DRIVER MUST NOT park or stop the vehicle UNLESS driving a zero-emission vehicle.`
- **PARK-ILLEGAL-08 (rule 8)**: dropped «unless permitted by signs,»
  - fields: `WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or stop the vehicle unless permitted by signs, UNLESS permitted by signs.`
  - statement: `WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or stop the vehicle UNLESS permitted by signs.`
- **PARK-ILLEGAL-13 (rule 13)**: «vehicle,» → «vehicle»
  - fields: `WHEN on the wrong side of the street or on a freeway, the DRIVER MUST NOT park or stop the vehicle, UNLESS in an emergency or when required by law enforcement.`
  - statement: `WHEN on the wrong side of the street or on a freeway, the DRIVER MUST NOT park or stop the vehicle UNLESS in an emergency or when required by law enforcement.`

## 4. Ids: ids and numbering (26)

- **PARK-ILLEGAL-01 (rule 1)**: id is not topic-group-number (parking-ILLEGAL-01)
- group code 'ILLEGAL' is not 2-5 capital letters: 13 rules (PARK-ILLEGAL-01 (rule 1), PARK-ILLEGAL-02 (rule 2), PARK-ILLEGAL-03 (rule 3), PARK-ILLEGAL-04 (rule 4), PARK-ILLEGAL-05 (rule 5), PARK-ILLEGAL-06 (rule 6), PARK-ILLEGAL-07 (rule 7), PARK-ILLEGAL-08 (rule 8), PARK-ILLEGAL-09 (rule 9), PARK-ILLEGAL-10 (rule 10), PARK-ILLEGAL-11 (rule 11), PARK-ILLEGAL-12 (rule 12), … (1 more))
- **PARK-ILLEGAL-02 (rule 2)**: id is not topic-group-number (parking-ILLEGAL-02)
- **PARK-ILLEGAL-03 (rule 3)**: id is not topic-group-number (parking-ILLEGAL-03)
- **PARK-ILLEGAL-04 (rule 4)**: id is not topic-group-number (parking-ILLEGAL-04)
- **PARK-ILLEGAL-05 (rule 5)**: id is not topic-group-number (parking-ILLEGAL-05)
- **PARK-ILLEGAL-06 (rule 6)**: id is not topic-group-number (parking-ILLEGAL-06)
- **PARK-ILLEGAL-07 (rule 7)**: id is not topic-group-number (parking-ILLEGAL-07)
- **PARK-ILLEGAL-08 (rule 8)**: id is not topic-group-number (parking-ILLEGAL-08)
- **PARK-ILLEGAL-09 (rule 9)**: id is not topic-group-number (parking-ILLEGAL-09)
- **PARK-ILLEGAL-10 (rule 10)**: id is not topic-group-number (parking-ILLEGAL-10)
- **PARK-ILLEGAL-11 (rule 11)**: id is not topic-group-number (parking-ILLEGAL-11)
- **PARK-ILLEGAL-12 (rule 12)**: id is not topic-group-number (parking-ILLEGAL-12)
- **PARK-ILLEGAL-13 (rule 13)**: id is not topic-group-number (parking-ILLEGAL-13)
