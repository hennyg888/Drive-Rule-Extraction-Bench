# Format check: tx_parking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 19 · 16 |
| **Format validity** | **0 of 19 rules without a format error (0.0%)** |
| Errors | 40 (40 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 38 | 19 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **PARK-NO-PARK-18 (rule 18)**: «vehicle,» → «vehicle»
  - fields: `WHEN in a parking space designated as disabled parking, the DRIVER OF A VEHICLE MUST NOT park, stop, or stand a vehicle, UNLESS the vehicle has a disabled license plate or state issued removable windshield identification card.`
  - statement: `WHEN in a parking space designated as disabled parking, the DRIVER OF A VEHICLE MUST NOT park, stop, or stand a vehicle UNLESS the vehicle has a disabled license plate or state issued removable windshield identification card.`
- **PARK-NO-PARK-19 (rule 19)**: «unattended,» → «unattended»; «vehicle..» → «vehicle.»
  - fields: `WHEN permitting their car to stand idling unattended without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake; and when standing on any grade, without turning the front wheels to the curb or side of the road, the DRIVER OF A VEHICLE MUST NOT allow a vehicle to stand idling unattended, UNLESS the driver starts the engine by using a remote starter or other similar device that remotely starts the engine without the key in the ignition. Before the vehicle can be operated, the key must be placed in the ignition or must be physically present in the vehicle..`
  - statement: `WHEN permitting their car to stand idling unattended without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake; and when standing on any grade, without turning the front wheels to the curb or side of the road, the DRIVER OF A VEHICLE MUST NOT allow a vehicle to stand idling unattended UNLESS the driver starts the engine by using a remote starter or other similar device that remotely starts the engine without the key in the ignition. Before the vehicle can be operated, the key must be placed in the ignition or must be physically present in the vehicle.`

## 4. Ids: ids and numbering (38)

- **PARK-NO-PARK-01 (rule 1)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-01)
- group code 'NO-PARK' is not 2-5 capital letters: 19 rules (PARK-NO-PARK-01 (rule 1), PARK-NO-PARK-02 (rule 2), PARK-NO-PARK-03 (rule 3), PARK-NO-PARK-04 (rule 4), PARK-NO-PARK-05 (rule 5), PARK-NO-PARK-06 (rule 6), PARK-NO-PARK-07 (rule 7), PARK-NO-PARK-08 (rule 8), PARK-NO-PARK-09 (rule 9), PARK-NO-PARK-10 (rule 10), PARK-NO-PARK-11 (rule 11), PARK-NO-PARK-12 (rule 12), … (7 more))
- **PARK-NO-PARK-02 (rule 2)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-02)
- **PARK-NO-PARK-03 (rule 3)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-03)
- **PARK-NO-PARK-04 (rule 4)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-04)
- **PARK-NO-PARK-05 (rule 5)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-05)
- **PARK-NO-PARK-06 (rule 6)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-06)
- **PARK-NO-PARK-07 (rule 7)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-07)
- **PARK-NO-PARK-08 (rule 8)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-08)
- **PARK-NO-PARK-09 (rule 9)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-09)
- **PARK-NO-PARK-10 (rule 10)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-10)
- **PARK-NO-PARK-11 (rule 11)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-11)
- **PARK-NO-PARK-12 (rule 12)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-12)
- **PARK-NO-PARK-13 (rule 13)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-13)
- **PARK-NO-PARK-14 (rule 14)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-14)
- **PARK-NO-PARK-15 (rule 15)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-15)
- **PARK-NO-PARK-16 (rule 16)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-16)
- **PARK-NO-PARK-17 (rule 17)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-17)
- **PARK-NO-PARK-18 (rule 18)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-18)
- **PARK-NO-PARK-19 (rule 19)**: id is not topic-group-number (parking, stopping, and standing-NO-PARK-19)
