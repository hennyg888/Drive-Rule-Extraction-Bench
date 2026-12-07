# Format check: tx_parking_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 11 · 9 |
| **Format validity** | **0 of 11 rules without a format error (0.0%)** |
| Errors | 15 (14 in rules, 1 in the set as a whole) |
| Checked | 2026-12-05T21:19:01 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 12 | 11 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 1 | 1 | **fail** |

## 3. Statement: statement is the fields filled into the grammar (2)

- **PARK-NO_PARKING_ZONES-06 (rule 6)**: dropped «AND»
  - fields: `WHEN within 30 feet of a SCHOOL BUILDING AND during school hours, the DRIVER MUST NOT stop or stand.`
  - statement: `WHEN within 30 feet of a SCHOOL BUILDING during school hours, the DRIVER MUST NOT stop or stand.`
- **PARK-NO_PARKING_ZONES-08 (rule 11)**: dropped «sign, UNLESS authorized by a»
  - fields: `WHEN on a HIGHWAY SHOULDER, the DRIVER MUST NOT stop or stand UNLESS authorized by a sign, UNLESS authorized by a sign.`
  - statement: `WHEN on a HIGHWAY SHOULDER, the DRIVER MUST NOT stop or stand UNLESS authorized by a sign.`

## 4. Ids: ids and numbering (12)

- group code 'NO_PARKING_ZONES' is not 2-5 capital letters: 8 rules (PARK-NO_PARKING_ZONES-01 (rule 1), PARK-NO_PARKING_ZONES-02 (rule 2), PARK-NO_PARKING_ZONES-03 (rule 3), PARK-NO_PARKING_ZONES-04 (rule 4), PARK-NO_PARKING_ZONES-05 (rule 5), PARK-NO_PARKING_ZONES-06 (rule 6), PARK-NO_PARKING_ZONES-07 (rule 7), PARK-NO_PARKING_ZONES-08 (rule 11))
- group code 'PAVEMENT_AND_ROAD_CONDITIONS' is not 2-5 capital letters: 2 rules (PARK-PAVEMENT_AND_ROAD_CONDITIONS-01 (rule 8), PARK-PAVEMENT_AND_ROAD_CONDITIONS-02 (rule 9))
- **PARK-SPECIAL_CASES-01 (rule 10)**: group code 'SPECIAL_CASES' is not 2-5 capital letters
- group NO_PARKING_ZONES is split into 2 separate runs (groups must be contiguous)

## 7. Vague terms: vague terms appear in the statement (1)

- **PARK-PAVEMENT_AND_ROAD_CONDITIONS-01 (rule 8)**: vague term 'positioned so that the front wheels are turned toward the curb' is not in the statement
