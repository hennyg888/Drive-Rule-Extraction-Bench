# Format check: mto_parking_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 7 · 6 |
| **Format validity** | **0 of 7 rules without a format error (0.0%)** |
| Errors | 11 (11 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 9 | 7 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **PARK-HILL-01 (rule 4)**: «park,» → «park»
  - fields: `WHEN on a SLOPE OR HILL, the DRIVER MUST NOT park, UNLESS using a properly secured wheel chock.`
  - statement: `WHEN on a SLOPE OR HILL, the DRIVER MUST NOT park UNLESS using a properly secured wheel chock.`
- **PARK-SHOULDER-01 (rule 6)**: «park,» → «park»; added «it is»
  - fields: `WHEN on the shoulder of a highway or road, the DRIVER MUST NOT park, UNLESS an emergency situation.`
  - statement: `WHEN on the shoulder of a highway or road, the DRIVER MUST NOT park UNLESS it is an emergency situation.`

## 4. Ids: ids and numbering (9)

- **PARK-FIRE-01 (rule 1)**: id is not topic-group-number (parking-FIRE-01)
- **PARK-RAIL-01 (rule 2)**: id is not topic-group-number (parking-RAIL-01)
- **PARK-INT-01 (rule 3)**: id is not topic-group-number (parking-INTER-01)
- **PARK-HILL-01 (rule 4)**: id is not topic-group-number (parking-HILL-01)
- **PARK-CURB-01 (rule 5)**: id is not topic-group-number (parking-CURB-01)
- **PARK-SHOULDER-01 (rule 6)**: id is not topic-group-number (parking-SHOULDER-01)
- **PARK-SHOULDER-01 (rule 6)**: group code 'SHOULDER' is not 2-5 capital letters
- **PARK-NO-PARK-01 (rule 7)**: id is not topic-group-number (parking-RESTRICTED-01)
- **PARK-NO-PARK-01 (rule 7)**: group code 'RESTRICTED' is not 2-5 capital letters
