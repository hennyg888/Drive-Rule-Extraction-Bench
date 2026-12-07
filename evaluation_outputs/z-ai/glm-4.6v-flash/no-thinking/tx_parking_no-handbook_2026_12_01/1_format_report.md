# Format check: tx_parking_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 17 · 2 |
| **Format validity** | **0 of 17 rules without a format error (0.0%)** |
| Errors | 38 (38 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 4 | 4 | **fail** |
| 4. Ids | ids and numbering | 34 | 17 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (4)

- **PARK-NOT-ALLOWED-09 (rule 9)**: «or» → «OR»
  - fields: `WHEN in a LOADING ZONE without displaying a permit or having a passenger, the DRIVER MUST NOT stop or park the vehicle.`
  - statement: `WHEN in a LOADING ZONE without displaying a permit OR having a passenger, the DRIVER MUST NOT stop or park the vehicle.`
- **PARK-NOT-ALLOWED-15 (rule 15)**: «or» → «OR»
  - fields: `WHEN in a RESTRICTED ZONE marked by signs or pavement markings, the DRIVER MUST NOT stop or park the vehicle.`
  - statement: `WHEN in a RESTRICTED ZONE marked by signs OR pavement markings, the DRIVER MUST NOT stop or park the vehicle.`
- **PARK-ADVISORY-01 (rule 16)**: dropped «WHEN ,»; «vehicle.» → «vehicle in areas where visibility is limited.»
  - fields: `WHEN , the DRIVER SHOULD NOT stop or park the vehicle.`
  - statement: `the DRIVER SHOULD NOT stop or park the vehicle in areas where visibility is limited.`
- **PARK-ADVISORY-02 (rule 17)**: dropped «WHEN ,»; «vehicle.» → «vehicle in areas where it may obstruct emergency vehicles.»
  - fields: `WHEN , the DRIVER SHOULD NOT stop or park the vehicle.`
  - statement: `the DRIVER SHOULD NOT stop or park the vehicle in areas where it may obstruct emergency vehicles.`

## 4. Ids: ids and numbering (34)

- **PARK-NOT-ALLOWED-01 (rule 1)**: id is not topic-group-number (parking-NOT_ALLOWED-01)
- group code 'NOT_ALLOWED' is not 2-5 capital letters: 15 rules (PARK-NOT-ALLOWED-01 (rule 1), PARK-NOT-ALLOWED-02 (rule 2), PARK-NOT-ALLOWED-03 (rule 3), PARK-NOT-ALLOWED-04 (rule 4), PARK-NOT-ALLOWED-05 (rule 5), PARK-NOT-ALLOWED-06 (rule 6), PARK-NOT-ALLOWED-07 (rule 7), PARK-NOT-ALLOWED-08 (rule 8), PARK-NOT-ALLOWED-09 (rule 9), PARK-NOT-ALLOWED-10 (rule 10), PARK-NOT-ALLOWED-11 (rule 11), PARK-NOT-ALLOWED-12 (rule 12), … (3 more))
- **PARK-NOT-ALLOWED-02 (rule 2)**: id is not topic-group-number (parking-NOT_ALLOWED-02)
- **PARK-NOT-ALLOWED-03 (rule 3)**: id is not topic-group-number (parking-NOT_ALLOWED-03)
- **PARK-NOT-ALLOWED-04 (rule 4)**: id is not topic-group-number (parking-NOT_ALLOWED-04)
- **PARK-NOT-ALLOWED-05 (rule 5)**: id is not topic-group-number (parking-NOT_ALLOWED-05)
- **PARK-NOT-ALLOWED-06 (rule 6)**: id is not topic-group-number (parking-NOT_ALLOWED-06)
- **PARK-NOT-ALLOWED-07 (rule 7)**: id is not topic-group-number (parking-NOT_ALLOWED-07)
- **PARK-NOT-ALLOWED-08 (rule 8)**: id is not topic-group-number (parking-NOT_ALLOWED-08)
- **PARK-NOT-ALLOWED-09 (rule 9)**: id is not topic-group-number (parking-NOT_ALLOWED-09)
- **PARK-NOT-ALLOWED-10 (rule 10)**: id is not topic-group-number (parking-NOT_ALLOWED-10)
- **PARK-NOT-ALLOWED-11 (rule 11)**: id is not topic-group-number (parking-NOT_ALLOWED-11)
- **PARK-NOT-ALLOWED-12 (rule 12)**: id is not topic-group-number (parking-NOT_ALLOWED-12)
- **PARK-NOT-ALLOWED-13 (rule 13)**: id is not topic-group-number (parking-NOT_ALLOWED-13)
- **PARK-NOT-ALLOWED-14 (rule 14)**: id is not topic-group-number (parking-NOT_ALLOWED-14)
- **PARK-NOT-ALLOWED-15 (rule 15)**: id is not topic-group-number (parking-NOT_ALLOWED-15)
- **PARK-ADVISORY-01 (rule 16)**: id is not topic-group-number (parking-ADVISORY-01)
- group code 'ADVISORY' is not 2-5 capital letters: 2 rules (PARK-ADVISORY-01 (rule 16), PARK-ADVISORY-02 (rule 17))
- **PARK-ADVISORY-02 (rule 17)**: id is not topic-group-number (parking-ADVISORY-02)
