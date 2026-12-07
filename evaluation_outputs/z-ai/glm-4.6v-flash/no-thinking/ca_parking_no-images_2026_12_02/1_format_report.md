# Format check: ca_parking_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 24 · 2 |
| **Format validity** | **0 of 24 rules without a format error (0.0%)** |
| Errors | 54 (54 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 6 | 6 | **fail** |
| 4. Ids | ids and numbering | 48 | 24 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (6)

- **PARK-ILLEGAL-07 (rule 7)**: «park,» → «park»
  - fields: `WHEN in a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT stop or park, UNLESS driving a zero-emission vehicle.`
  - statement: `WHEN in a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT stop or park UNLESS driving a zero-emission vehicle.`
- **PARK-ILLEGAL-08 (rule 8)**: «park,» → «park»
  - fields: `WHEN in a tunnel or on a bridge, the DRIVER MUST NOT stop or park, UNLESS permitted by signs.`
  - statement: `WHEN in a tunnel or on a bridge, the DRIVER MUST NOT stop or park UNLESS permitted by signs.`
- **PARK-ILLEGAL-13 (rule 13)**: «park,» → «park»
  - fields: `WHEN on the wrong side of the street or on a freeway, the DRIVER MUST NOT stop or park, UNLESS an emergency, a law enforcement officer requiring a stop, or where a stop is specifically permitted.`
  - statement: `WHEN on the wrong side of the street or on a freeway, the DRIVER MUST NOT stop or park UNLESS an emergency, a law enforcement officer requiring a stop, or where a stop is specifically permitted.`
- **PARK-ILLEGAL-17 (rule 17)**: «park,» → «park»
  - fields: `WHEN in a space designated for disabled parking, the DRIVER MUST NOT stop or park, UNLESS driving a disabled person with a special placard or special license plate.`
  - statement: `WHEN in a space designated for disabled parking, the DRIVER MUST NOT stop or park UNLESS driving a disabled person with a special placard or special license plate.`
- **PARK-ILLEGAL-18 (rule 18)**: «park,» → «park»
  - fields: `WHEN on a NEV route, the DRIVER MUST NOT stop or park, UNLESS driving a NEV.`
  - statement: `WHEN on a NEV route, the DRIVER MUST NOT stop or park UNLESS driving a NEV.`
- **PARK-ALLOWED-01 (rule 20)**: «freight,» → «freight»; added «the»; added «is»; … (3 more)
  - fields: `WHEN in a yellow zone, the DRIVER MUST load and unload passengers and freight, UNLESS time posted exceeded or noncommercial vehicle without staying with vehicle.`
  - statement: `WHEN in a yellow zone, the DRIVER MUST load and unload passengers and freight UNLESS the time posted is exceeded or the vehicle is noncommercial and the driver does not stay with the vehicle.`

## 4. Ids: ids and numbering (48)

- **PARK-ILLEGAL-01 (rule 1)**: id is not topic-group-number (parking-ILLEGAL-01)
- group code 'ILLEGAL' is not 2-5 capital letters: 19 rules (PARK-ILLEGAL-01 (rule 1), PARK-ILLEGAL-02 (rule 2), PARK-ILLEGAL-03 (rule 3), PARK-ILLEGAL-04 (rule 4), PARK-ILLEGAL-05 (rule 5), PARK-ILLEGAL-06 (rule 6), PARK-ILLEGAL-07 (rule 7), PARK-ILLEGAL-08 (rule 8), PARK-ILLEGAL-09 (rule 9), PARK-ILLEGAL-10 (rule 10), PARK-ILLEGAL-11 (rule 11), PARK-ILLEGAL-12 (rule 12), … (7 more))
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
- **PARK-ILLEGAL-14 (rule 14)**: id is not topic-group-number (parking-ILLEGAL-14)
- **PARK-ILLEGAL-15 (rule 15)**: id is not topic-group-number (parking-ILLEGAL-15)
- **PARK-ILLEGAL-16 (rule 16)**: id is not topic-group-number (parking-ILLEGAL-16)
- **PARK-ILLEGAL-17 (rule 17)**: id is not topic-group-number (parking-ILLEGAL-17)
- **PARK-ILLEGAL-18 (rule 18)**: id is not topic-group-number (parking-ILLEGAL-18)
- **PARK-ILLEGAL-19 (rule 19)**: id is not topic-group-number (parking-ILLEGAL-19)
- **PARK-ALLOWED-01 (rule 20)**: id is not topic-group-number (parking-ALLOWED-01)
- group code 'ALLOWED' is not 2-5 capital letters: 5 rules (PARK-ALLOWED-01 (rule 20), PARK-ALLOWED-02 (rule 21), PARK-ALLOWED-03 (rule 22), PARK-ALLOWED-04 (rule 23), PARK-ALLOWED-05 (rule 24))
- **PARK-ALLOWED-02 (rule 21)**: id is not topic-group-number (parking-ALLOWED-02)
- **PARK-ALLOWED-03 (rule 22)**: id is not topic-group-number (parking-ALLOWED-03)
- **PARK-ALLOWED-04 (rule 23)**: id is not topic-group-number (parking-ALLOWED-04)
- **PARK-ALLOWED-05 (rule 24)**: id is not topic-group-number (parking-ALLOWED-05)
