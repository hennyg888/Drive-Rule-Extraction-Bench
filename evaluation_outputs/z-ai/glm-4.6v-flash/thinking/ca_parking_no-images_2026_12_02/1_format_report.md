# Format check: ca_parking_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 19 · 8 |
| **Format validity** | **0 of 19 rules without a format error (0.0%)** |
| Errors | 43 (43 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 6 | 6 | **fail** |
| 4. Ids | ids and numbering | 37 | 19 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (6)

- **PARK-ILLEGAL-07 (rule 7)**: «vehicle,» → «vehicle»
  - fields: `WHEN in a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT park or leave a vehicle, UNLESS driving a zero-emission vehicle.`
  - statement: `WHEN in a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT park or leave a vehicle UNLESS driving a zero-emission vehicle.`
- **PARK-ILLEGAL-08 (rule 8)**: «vehicle,» → «vehicle»
  - fields: `WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave a vehicle, UNLESS permitted by signs.`
  - statement: `WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave a vehicle UNLESS permitted by signs.`
- **PARK-ILLEGAL-13 (rule 13)**: «vehicle,» → «vehicle»
  - fields: `WHEN on the wrong side of the street or on a freeway, the DRIVER MUST NOT park or leave a vehicle, UNLESS in an emergency, law enforcement requires a stop, or specifically permitted.`
  - statement: `WHEN on the wrong side of the street or on a freeway, the DRIVER MUST NOT park or leave a vehicle UNLESS in an emergency, law enforcement requires a stop, or specifically permitted.`
- **PARK-CURB-04 (rule 17)**: «park,» → «park»
  - fields: `WHEN at a RED curb, the DRIVER MUST NOT stop, stand, or park, UNLESS it is a red zone marked for buses only.`
  - statement: `WHEN at a RED curb, the DRIVER MUST NOT stop, stand, or park UNLESS it is a red zone marked for buses only.`
- **PARK-CURB-05 (rule 18)**: «park,» → «park»
  - fields: `WHEN at a BLUE curb, the DRIVER MUST NOT park, UNLESS they have a special placard or license plate authorizing disabled parking.`
  - statement: `WHEN at a BLUE curb, the DRIVER MUST NOT park UNLESS they have a special placard or license plate authorizing disabled parking.`
- **PARK-HILL-01 (rule 19)**: «park/manual gear,» → «park, or in gear for manual transmission,»
  - fields: `WHEN parking on a hill, the DRIVER MUST set the parking brake and leave the vehicle in park/manual gear, with wheels positioned appropriately based on direction (downhill, uphill, no curb).`
  - statement: `WHEN parking on a hill, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for manual transmission, with wheels positioned appropriately based on direction (downhill, uphill, no curb).`

## 4. Ids: ids and numbering (37)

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
- **PARK-CURB-01 (rule 14)**: id is not topic-group-number (parking-CURB-RULES-01)
- group code 'CURB-RULES' is not 2-5 capital letters: 5 rules (PARK-CURB-01 (rule 14), PARK-CURB-02 (rule 15), PARK-CURB-03 (rule 16), PARK-CURB-04 (rule 17), PARK-CURB-05 (rule 18))
- **PARK-CURB-02 (rule 15)**: id is not topic-group-number (parking-CURB-RULES-02)
- **PARK-CURB-03 (rule 16)**: id is not topic-group-number (parking-CURB-RULES-03)
- **PARK-CURB-04 (rule 17)**: id is not topic-group-number (parking-CURB-RULES-04)
- **PARK-CURB-05 (rule 18)**: id is not topic-group-number (parking-CURB-RULES-05)
- **PARK-HILL-01 (rule 19)**: id is not topic-group-number (parking-HILLS-01)
