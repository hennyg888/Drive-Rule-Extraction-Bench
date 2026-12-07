# Format check: tx_parking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 21 · 2 |
| **Format validity** | **0 of 21 rules without a format error (0.0%)** |
| Errors | 51 (49 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 5 | 5 | **fail** |
| 4. Ids | ids and numbering | 44 | 21 | **fail** |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (5)

- **PARK-NO-PARKING-01 (rule 16)**: «vehicle,» → «vehicle»
  - fields: `WHEN in a parking space designated as disabled parking, the DRIVER MUST NOT park, stand, or stop a vehicle, UNLESS transporting the disabled person to whom the disabled license plate or windshield identification card was issued.`
  - statement: `WHEN in a parking space designated as disabled parking, the DRIVER MUST NOT park, stand, or stop a vehicle UNLESS transporting the disabled person to whom the disabled license plate or windshield identification card was issued.`
- **PARK-NO-PARKING-02 (rule 17)**: «road,» → «road»
  - fields: `WHEN permitting an unattended vehicle to stand idling, the DRIVER MUST NOT allow the vehicle to stand idling unattended without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake; and when standing on any grade, without turning the front wheels to the curb or side of the road, UNLESS starting the engine by using a remote starter or similar device that remotely starts the engine without the key in the ignition, and the key is placed in the ignition or physically present in the vehicle.`
  - statement: `WHEN permitting an unattended vehicle to stand idling, the DRIVER MUST NOT allow the vehicle to stand idling unattended without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake; and when standing on any grade, without turning the front wheels to the curb or side of the road UNLESS starting the engine by using a remote starter or similar device that remotely starts the engine without the key in the ignition, and the key is placed in the ignition or physically present in the vehicle.`
- **PARK-NO-PARKING-03 (rule 18)**: «traffic,» → «traffic then»; added «your»; added «your»; … (3 more)
  - fields: `WHEN choosing a space for parallel parking, the DRIVER SHOULD choose a space large enough for the car to fit, signal, stop even with the front of the car about two feet out from the space, make sure not to interfere with oncoming traffic, turn front wheels all the way to the right and back slowly toward the curb, when front seat is opposite the rear bumper of the car ahead, turn steering wheel all the way to the left, back slowly toward the car behind you without touching it, be about six inches from the curb, do not park more than 18 inches from the curb or edge of the road, straighten front wheels and pull into the final parking position, center the car in the space.`
  - statement: `WHEN choosing a space for parallel parking, the DRIVER SHOULD choose a space large enough for the car to fit, signal, stop even with the front of the car about two feet out from the space, make sure not to interfere with oncoming traffic then turn your front wheels all the way to the right and back slowly toward the curb, when your front seat is opposite the rear bumper of the car ahead, turn your steering wheel all the way to the left, back slowly toward the car behind you without touching it, be about six inches from the curb, do not park more than 18 inches from the curb or edge of the road, straighten your front wheels and pull into the final parking position, center your car in the space.`
- **PARK-NO-PARKING-05 (rule 20)**: «mirrors,» → «of your mirrors to»; «the» → «your»; added «you’re»; … (2 more)
  - fields: `WHEN leaving any parking space, the DRIVER SHOULD use caution, check all mirrors, make sure nothing is obstructing the vehicle’s path, especially pedestrians or children, look back before and while backing up, use signal to notify other drivers you are leaving your current parking spot.`
  - statement: `WHEN leaving any parking space, the DRIVER SHOULD use caution, check all of your mirrors to make sure nothing is obstructing your vehicle’s path, especially pedestrians or children, look back before and while you’re backing up, be sure to use your signal to notify other drivers you are leaving your current parking spot.`
- **PARK-NO-PARKING-06 (rule 21)**: «coast on a downgrade with the gears or transmission in neutral.» → «coast.»
  - fields: `WHEN coasting on a downgrade with the gears or transmission in neutral, the DRIVER MUST NOT coast on a downgrade with the gears or transmission in neutral.`
  - statement: `WHEN coasting on a downgrade with the gears or transmission in neutral, the DRIVER MUST NOT coast.`

## 4. Ids: ids and numbering (44)

- more than one topic: parking (15 rules), stopping and standing (6 rules)
- **PARK-NO-PARK-01 (rule 1)**: id is not topic-group-number (parking-NO-PARK-01)
- group code 'NO-PARK' is not 2-5 capital letters: 9 rules (PARK-NO-PARK-01 (rule 1), PARK-NO-PARK-02 (rule 2), PARK-NO-PARK-03 (rule 3), PARK-NO-PARK-04 (rule 4), PARK-NO-PARK-05 (rule 5), PARK-NO-PARK-06 (rule 6), PARK-NO-PARK-07 (rule 7), PARK-NO-PARK-08 (rule 14), PARK-NO-PARK-09 (rule 15))
- **PARK-NO-PARK-02 (rule 2)**: id is not topic-group-number (parking-NO-PARK-02)
- **PARK-NO-PARK-03 (rule 3)**: id is not topic-group-number (parking-NO-PARK-03)
- **PARK-NO-PARK-04 (rule 4)**: id is not topic-group-number (parking-NO-PARK-04)
- **PARK-NO-PARK-05 (rule 5)**: id is not topic-group-number (parking-NO-PARK-05)
- **PARK-NO-PARK-06 (rule 6)**: id is not topic-group-number (parking-NO-PARK-06)
- **PARK-NO-PARK-07 (rule 7)**: id is not topic-group-number (parking-NO-PARK-07)
- **PARK-NO-STAND-01 (rule 8)**: id is not topic-group-number (stopping and standing-NO-STAND-01)
- group code 'NO-STAND' is not 2-5 capital letters: 6 rules (PARK-NO-STAND-01 (rule 8), PARK-NO-STAND-02 (rule 9), PARK-NO-STAND-03 (rule 10), PARK-NO-STAND-04 (rule 11), PARK-NO-STAND-05 (rule 12), PARK-NO-STAND-06 (rule 13))
- **PARK-NO-STAND-02 (rule 9)**: id is not topic-group-number (stopping and standing-NO-STAND-02)
- **PARK-NO-STAND-03 (rule 10)**: id is not topic-group-number (stopping and standing-NO-STAND-03)
- **PARK-NO-STAND-04 (rule 11)**: id is not topic-group-number (stopping and standing-NO-STAND-04)
- **PARK-NO-STAND-05 (rule 12)**: id is not topic-group-number (stopping and standing-NO-STAND-05)
- **PARK-NO-STAND-06 (rule 13)**: id is not topic-group-number (stopping and standing-NO-STAND-06)
- **PARK-NO-PARK-08 (rule 14)**: id is not topic-group-number (parking-NO-PARK-08)
- **PARK-NO-PARK-09 (rule 15)**: id is not topic-group-number (parking-NO-PARK-09)
- **PARK-NO-PARKING-01 (rule 16)**: id is not topic-group-number (parking-NO-PARKING-01)
- group code 'NO-PARKING' is not 2-5 capital letters: 6 rules (PARK-NO-PARKING-01 (rule 16), PARK-NO-PARKING-02 (rule 17), PARK-NO-PARKING-03 (rule 18), PARK-NO-PARKING-04 (rule 19), PARK-NO-PARKING-05 (rule 20), PARK-NO-PARKING-06 (rule 21))
- **PARK-NO-PARKING-02 (rule 17)**: id is not topic-group-number (parking-NO-PARKING-02)
- **PARK-NO-PARKING-03 (rule 18)**: id is not topic-group-number (parking-NO-PARKING-03)
- **PARK-NO-PARKING-04 (rule 19)**: id is not topic-group-number (parking-NO-PARKING-04)
- **PARK-NO-PARKING-05 (rule 20)**: id is not topic-group-number (parking-NO-PARKING-05)
- **PARK-NO-PARKING-06 (rule 21)**: id is not topic-group-number (parking-NO-PARKING-06)
- group NO-PARK is split into 2 separate runs (groups must be contiguous)

## 5. Force/modal: the force allows the modal (2)

- force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT): 2 rules (PARK-NO-PARKING-03 (rule 18), PARK-NO-PARKING-04 (rule 19))
