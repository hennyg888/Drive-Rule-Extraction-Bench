# Format check: ca_turning_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 14 · 9 |
| **Format validity** | **0 of 14 rules without a format error (0.0%)** |
| Errors | 36 (35 in rules, 1 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 11 | 11 | **fail** |
| 4. Ids | ids and numbering | 22 | 14 | **fail** |
| 5. Force/modal | the force allows the modal | 3 | 3 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (11)

- **TURN-RIGHT-02 (rule 2)**: «stop, unless a NO TURN ON RED sign is posted,» → «stop»
  - fields: `WHEN stopped at a red light, wanting to turn right, the DRIVER MAY ONLY turn right after a complete stop, unless a NO TURN ON RED sign is posted, UNLESS there is a NO TURN ON RED sign posted.`
  - statement: `WHEN stopped at a red light, wanting to turn right, the DRIVER MAY ONLY turn right after a complete stop UNLESS there is a NO TURN ON RED sign posted.`
- **TURN-RIGHT-03 (rule 3)**: dropped «do not»
  - fields: `WHEN stopped at a red arrow light, wanting to turn right, the DRIVER MUST NOT do not turn right.`
  - statement: `WHEN stopped at a red arrow light, wanting to turn right, the DRIVER MUST NOT turn right.`
- **TURN-LEFT-02 (rule 6)**: «safe,» → «safe»
  - fields: `WHEN turning from a one-way street onto a one-way street, the DRIVER MAY ONLY turn left against a red light, make sure there is no sign prohibiting the turn, yield to other vehicles, pedestrians, or bicyclists who have a green light, look both ways and turn when it is safe, UNLESS there is a sign prohibiting the turn.`
  - statement: `WHEN turning from a one-way street onto a one-way street, the DRIVER MAY ONLY turn left against a red light, make sure there is no sign prohibiting the turn, yield to other vehicles, pedestrians, or bicyclists who have a green light, look both ways and turn when it is safe UNLESS there is a sign prohibiting the turn.`
- **UTURN-01 (rule 7)**: «unless» → «UNLESS»; «provided,» → «provided»
  - fields: `WHEN wanting to make a U-turn, the DRIVER MAY ONLY signal and use the left turn lane or far-left lane, may make a U-turn across a double yellow line, in a residential district if no vehicles are approaching within 200 feet, at an intersection on a green traffic light or green arrow unless a NO U-TURN sign is posted, on a divided highway if a center divider opening is provided, UNLESS a NO U-TURN sign is posted, at or on a railroad crossing, on a divided highway by crossing a dividing section, curb, strip of land, or two sets of double yellow lines, cannot see clearly for 200 feet in each direction, on a one-way street, in front of a fire station.`
  - statement: `WHEN wanting to make a U-turn, the DRIVER MAY ONLY signal and use the left turn lane or far-left lane, may make a U-turn across a double yellow line, in a residential district if no vehicles are approaching within 200 feet, at an intersection on a green traffic light or green arrow UNLESS a NO U-TURN sign is posted, on a divided highway if a center divider opening is provided UNLESS a NO U-TURN sign is posted, at or on a railroad crossing, on a divided highway by crossing a dividing section, curb, strip of land, or two sets of double yellow lines, cannot see clearly for 200 feet in each direction, on a one-way street, in front of a fire station.`
- **TURN-EXAMPLE-01 (rule 8)**: «street,» → «street and»
  - fields: `WHEN starting a left turn from a two-way street, the DRIVER SHOULD start the turn in the left lane closest to the middle of the street, end the turn in the left lane closest to the middle of the street going in the vehicle’s direction.`
  - statement: `WHEN starting a left turn from a two-way street, the DRIVER SHOULD start the turn in the left lane closest to the middle of the street and end the turn in the left lane closest to the middle of the street going in the vehicle’s direction.`
- **TURN-EXAMPLE-02 (rule 9)**: «road,» → «road and»
  - fields: `WHEN making a right turn, the DRIVER SHOULD begin and end the turn in the lane closest to the right edge of the road, do not swing wide into another lane of traffic.`
  - statement: `WHEN making a right turn, the DRIVER SHOULD begin and end the turn in the lane closest to the right edge of the road and do not swing wide into another lane of traffic.`
- **TURN-EXAMPLE-03 (rule 10)**: «lane),» → «lane) and»
  - fields: `WHEN starting a left turn from a two-way street onto a one-way street, the DRIVER SHOULD start the turn from the lane closest to the middle of the street (far-left lane), if there are three or more lanes in the direction of travel, may end the turn in any lane that is open.`
  - statement: `WHEN starting a left turn from a two-way street onto a one-way street, the DRIVER SHOULD start the turn from the lane closest to the middle of the street (far-left lane) and if there are three or more lanes in the direction of travel, may end the turn in any lane that is open.`
- **TURN-EXAMPLE-04 (rule 11)**: «lane,» → «lane and»
  - fields: `WHEN starting a left turn from a one-way street onto a two-way street, the DRIVER SHOULD start the turn from the far-left lane, to reduce the risk of collision, end the turn in the left lane closest to the middle of the street going in the vehicle’s direction.`
  - statement: `WHEN starting a left turn from a one-way street onto a two-way street, the DRIVER SHOULD start the turn from the far-left lane and to reduce the risk of collision, end the turn in the left lane closest to the middle of the street going in the vehicle’s direction.`
- **TURN-EXAMPLE-05 (rule 12)**: «turns,» → «turns and»
  - fields: `WHEN starting a left turn from a one-way street onto a one-way street, the DRIVER SHOULD start the turn from the far-left lane, bicyclists can legally use the left turn lane for their left turns, if there are three or more lanes in the direction of travel, may end the turn in any lane that is open.`
  - statement: `WHEN starting a left turn from a one-way street onto a one-way street, the DRIVER SHOULD start the turn from the far-left lane, bicyclists can legally use the left turn lane for their left turns and if there are three or more lanes in the direction of travel, may end the turn in any lane that is open.`
- **TURN-EXAMPLE-06 (rule 13)**: «lane,» → «lane and»
  - fields: `WHEN starting a right turn from a one-way street onto a one-way street, the DRIVER SHOULD start the turn in the far-right lane, if safe, may end the turn in any lane.`
  - statement: `WHEN starting a right turn from a one-way street onto a one-way street, the DRIVER SHOULD start the turn in the far-right lane and if safe, may end the turn in any lane.`
- **TURN-EXAMPLE-07 (rule 14)**: added «follow that»; «right-of-way,» → «right-of-way and»
  - fields: `WHEN turning at a 'T' intersection from a one-way street onto a two-way street, the DRIVER SHOULD traffic going straight through the intersection has the right-of-way, may turn either right or left from the center lane.`
  - statement: `WHEN turning at a 'T' intersection from a one-way street onto a two-way street, the DRIVER SHOULD follow that traffic going straight through the intersection has the right-of-way and may turn either right or left from the center lane.`

## 4. Ids: ids and numbering (22)

- id is not topic-group-number (turning-PROC-01): 3 rules (TURN-RIGHT-01 (rule 1), TURN-LEFT-01 (rule 5), UTURN-01 (rule 7))
- id is not topic-group-number (turning-PROC-02): 2 rules (TURN-RIGHT-02 (rule 2), TURN-LEFT-02 (rule 6))
- **TURN-RIGHT-03 (rule 3)**: id is not topic-group-number (turning-PROC-03)
- **TURN-RIGHT-04 (rule 4)**: id is not topic-group-number (turning-PROC-04)
- **TURN-EXAMPLE-01 (rule 8)**: id is not topic-group-number (turning-EXAMPLE-01)
- group code 'EXAMPLE' is not 2-5 capital letters: 7 rules (TURN-EXAMPLE-01 (rule 8), TURN-EXAMPLE-02 (rule 9), TURN-EXAMPLE-03 (rule 10), TURN-EXAMPLE-04 (rule 11), TURN-EXAMPLE-05 (rule 12), TURN-EXAMPLE-06 (rule 13), TURN-EXAMPLE-07 (rule 14))
- **TURN-EXAMPLE-02 (rule 9)**: id is not topic-group-number (turning-EXAMPLE-02)
- **TURN-EXAMPLE-03 (rule 10)**: id is not topic-group-number (turning-EXAMPLE-03)
- **TURN-EXAMPLE-04 (rule 11)**: id is not topic-group-number (turning-EXAMPLE-04)
- **TURN-EXAMPLE-05 (rule 12)**: id is not topic-group-number (turning-EXAMPLE-05)
- **TURN-EXAMPLE-06 (rule 13)**: id is not topic-group-number (turning-EXAMPLE-06)
- **TURN-EXAMPLE-07 (rule 14)**: id is not topic-group-number (turning-EXAMPLE-07)
- group PROC: numbers 01, 02, 03, 04, 01, 02, 01 (expected 01, 02, 03, 04, 05, 06, 07)

## 5. Force/modal: the force allows the modal (3)

- force INSTRUCTION does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 2 rules (TURN-RIGHT-02 (rule 2), UTURN-01 (rule 7))
- **TURN-RIGHT-04 (rule 4)**: force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT)
