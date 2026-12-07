# Format check: ca_turning_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 7 · 6 |
| **Format validity** | **0 of 7 rules without a format error (0.0%)** |
| Errors | 20 (19 in rules, 1 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 7 | 7 | **fail** |
| 4. Ids | ids and numbering | 8 | 7 | **fail** |
| 5. Force/modal | the force allows the modal | 4 | 4 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 1 | 1 | **fail** |

## 3. Statement: statement is the fields filled into the grammar (7)

- **TURN-RIGHT-01 (rule 1)**: «pedestrians/bicyclists/motorcyclists,» → «pedestrians, bicyclists, or motorcyclists between the vehicle and the curb,»; «line or» → «line. If there is no limit line, stop»; added «you enter»; … (4 more)
  - fields: `WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road, watch for pedestrians/bicyclists/motorcyclists, start signaling about 100 feet before the turn, look over the right shoulder and reduce speed, stop behind the limit line or before the crosswalk/intersection, look both ways and turn when safe, complete the turn in the right lane.`
  - statement: `WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road, watch for pedestrians, bicyclists, or motorcyclists between the vehicle and the curb, start signaling about 100 feet before the turn, look over the right shoulder and reduce speed, stop behind the limit line. If there is no limit line, stop before you enter the crosswalk. If there is no crosswalk, stop before you enter the intersection, look both ways (left-right-left) and turn when it is safe, complete your turn in the right lane.`
- **TURN-RIGHT-02 (rule 2)**: dropped «unless there is a 'No Turn on Red' sign,»
  - fields: `WHEN stopped at a red light for a right turn, the DRIVER MAY ONLY turn right after a complete stop, unless there is a 'No Turn on Red' sign, UNLESS there is a 'No Turn on Red' sign posted.`
  - statement: `WHEN stopped at a red light for a right turn, the DRIVER MAY ONLY turn right after a complete stop, UNLESS there is a 'No Turn on Red' sign posted.`
- **TURN-RIGHT-03 (rule 3)**: dropped «do not»
  - fields: `WHEN stopped at a red arrow light for a right turn, the DRIVER MUST NOT do not turn right.`
  - statement: `WHEN stopped at a red arrow light for a right turn, the DRIVER MUST NOT turn right.`
- **TURN-RIGHT-04 (rule 4)**: «straight,» → «straight through the intersection,»; added «and»
  - fields: `WHEN making a right turn onto a road with a dedicated right turn lane, the DRIVER MAY ONLY make the turn even if there is a red light for vehicles going straight, obey the traffic light or sign on the right curb of the right turn lane, yield to pedestrians in a crosswalk.`
  - statement: `WHEN making a right turn onto a road with a dedicated right turn lane, the DRIVER MAY ONLY make the turn even if there is a red light for vehicles going straight through the intersection, obey the traffic light or sign on the right curb of the right turn lane, and yield to pedestrians in a crosswalk.`
- **TURN-LEFT-01 (rule 5)**: «line or» → «line. If there is no limit line, stop»; added «you enter»; «crosswalk/intersection,» → «crosswalk. If there is no crosswalk, stop before you enter the intersection,»; … (6 more)
  - fields: `WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, start signaling 100 feet before the turn, look over the left shoulder and reduce speed, stop behind the limit line or before the crosswalk/intersection, look both ways and begin the turn when safe, proceed into the intersection while turning to complete the turn in the left lane, keep wheels pointed straight ahead until it is safe to start the turn, accelerate smoothly during and after the turn, allow the steering wheel to straighten in the new lane.`
  - statement: `WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, start signaling 100 feet before the turn, look over the left shoulder and reduce speed, stop behind the limit line. If there is no limit line, stop before you enter the crosswalk. If there is no crosswalk, stop before you enter the intersection, look both ways (left-right-left) and begin your turn when it is safe, proceed into the intersection while turning to complete your turn in the left lane, keep your wheels pointed straight ahead until it is safe to start your turn, accelerate smoothly during and after the turn, allow the steering wheel to straighten in the new lane.`
- **TURN-LEFT-02 (rule 6)**: «vehicles/pedestrians/bicyclists,» → «vehicles, pedestrians, or bicyclists who have a green light,»; added «it is»
  - fields: `WHEN turning from a one-way street onto a one-way street, the DRIVER MAY ONLY turn left after a complete stop, yield to other vehicles/pedestrians/bicyclists, look both ways and turn when safe, UNLESS there is a sign prohibiting the turn.`
  - statement: `WHEN turning from a one-way street onto a one-way street, the DRIVER MAY ONLY turn left after a complete stop, yield to other vehicles, pedestrians, or bicyclists who have a green light, look both ways and turn when it is safe, UNLESS there is a sign prohibiting the turn.`
- **TURN-U-TURN-01 (rule 7)**: dropped «may»; added «you»; «unless» → «UNLESS»
  - fields: `WHEN making a U-turn, the DRIVER MAY ONLY signal and use the left turn lane or far-left lane, may make a U-turn across a double yellow line, in a residential district if no vehicles are approaching within 200 feet, at an intersection on a green traffic light or green arrow unless a 'NO U-TURN' sign is posted, on a divided highway if a center divider opening is provided, UNLESS a 'NO U-TURN' sign is posted, at or on a railroad crossing, on a divided highway by crossing a dividing section, curb, strip of land, or two sets of double yellow lines, when you cannot see clearly for 200 feet in each direction, on a one-way street, in front of a fire station.`
  - statement: `WHEN making a U-turn, the DRIVER MAY ONLY signal and use the left turn lane or far-left lane, make a U-turn across a double yellow line, in a residential district if no vehicles are approaching you within 200 feet, at an intersection on a green traffic light or green arrow UNLESS a 'NO U-TURN' sign is posted, on a divided highway if a center divider opening is provided, UNLESS a 'NO U-TURN' sign is posted, at or on a railroad crossing, on a divided highway by crossing a dividing section, curb, strip of land, or two sets of double yellow lines, when you cannot see clearly for 200 feet in each direction, on a one-way street, in front of a fire station.`

## 4. Ids: ids and numbering (8)

- id is not topic-group-number (turning-PROC-01): 3 rules (TURN-RIGHT-01 (rule 1), TURN-LEFT-01 (rule 5), TURN-U-TURN-01 (rule 7))
- id is not topic-group-number (turning-PROC-02): 2 rules (TURN-RIGHT-02 (rule 2), TURN-LEFT-02 (rule 6))
- **TURN-RIGHT-03 (rule 3)**: id is not topic-group-number (turning-PROC-03)
- **TURN-RIGHT-04 (rule 4)**: id is not topic-group-number (turning-PROC-04)
- group PROC: numbers 01, 02, 03, 04, 01, 02, 01 (expected 01, 02, 03, 04, 05, 06, 07)

## 5. Force/modal: the force allows the modal (4)

- force INSTRUCTION does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 4 rules (TURN-RIGHT-02 (rule 2), TURN-RIGHT-04 (rule 4), TURN-LEFT-02 (rule 6), TURN-U-TURN-01 (rule 7))

## 7. Vague terms: vague terms appear in the statement (1)

- **TURN-LEFT-01 (rule 5)**: vague term 'about 100 feet' is not in the statement
