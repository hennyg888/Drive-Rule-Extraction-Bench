# Format check: ca_turning_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 9 · 11 |
| **Format validity** | **0 of 9 rules without a format error (0.0%)** |
| Errors | 20 (18 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 9 | 9 | **fail** |
| 4. Ids | ids and numbering | 11 | 9 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (9)

- **TURN-RT-BAS-01 (rule 1)**: «MUST» → «must»
  - fields: `WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road, use a designated right turn lane if available, watch for pedestrians, bicyclists, or motorcyclists between the vehicle and the curb, start signaling approximately 100 feet before the turn, look over the right shoulder and reduce speed, stop behind the limit line (or before the crosswalk/intersection if no limit line), look both ways (left-right-left) and turn when it is safe, and complete the turn in the right lane without turning wide.`
  - statement: `WHEN making a right turn, the DRIVER must drive close to the right edge of the road, use a designated right turn lane if available, watch for pedestrians, bicyclists, or motorcyclists between the vehicle and the curb, start signaling approximately 100 feet before the turn, look over the right shoulder and reduce speed, stop behind the limit line (or before the crosswalk/intersection if no limit line), look both ways (left-right-left) and turn when it is safe, and complete the turn in the right lane without turning wide.`
- **TURN-RT-RED-02 (rule 2)**: «MAY» → «may»
  - fields: `WHEN turning right at a red traffic signal light, the DRIVER MAY turn after a complete stop unless there is a "No Turn on Red" sign posted.`
  - statement: `WHEN turning right at a red traffic signal light, the DRIVER may turn after a complete stop unless there is a "No Turn on Red" sign posted.`
- **TURN-RT-ARROW-03 (rule 3)**: dropped «do not»
  - fields: `WHEN turning right at a red arrow traffic signal light, the DRIVER MUST NOT do not turn.`
  - statement: `WHEN turning right at a red arrow traffic signal light, the DRIVER MUST NOT turn.`
- **TURN-RT-BUSLANE-04 (rule 4)**: dropped «do not»
  - fields: `WHEN turning right at a public transit bus lane, the DRIVER MUST NOT do not drive, stop, park, or leave a vehicle in the bus lane, but may cross the bus lane to make the right turn.`
  - statement: `WHEN turning right at a public transit bus lane, the DRIVER MUST NOT drive, stop, park, or leave a vehicle in the bus lane, but may cross the bus lane to make the right turn.`
- **TURN-RT-DEDICATED-05 (rule 5)**: dropped «MAY»
  - fields: `WHEN turning right onto a road with a dedicated right turn lane, the DRIVER MAY may make the turn even if there is a red light for vehicles going straight, must obey the traffic light/sign on the right curb of the right turn lane, and must yield to pedestrians in the crosswalk.`
  - statement: `WHEN turning right onto a road with a dedicated right turn lane, the DRIVER may make the turn even if there is a red light for vehicles going straight, must obey the traffic light/sign on the right curb of the right turn lane, and must yield to pedestrians in the crosswalk.`
- **TURN-LT-BAS-06 (rule 6)**: «MUST» → «must»
  - fields: `WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, enter a designated left turn lane at the opening without crossing a solid line, enter a two-way center left turn lane within 200 feet respecting right-of-way and yielding to pedestrians, start signaling 100 feet before the turn, look over the left shoulder and reduce speed, stop behind the limit line (or before the crosswalk/intersection if no limit line), look both ways and begin the turn when it is safe, proceed into the intersection while turning to complete the turn in the left lane, keep the steering wheel straight until it is safe to start the turn, accelerate smoothly during and after the turn, and allow the steering wheel to straighten in the new lane.`
  - statement: `WHEN making a left turn, the DRIVER must drive close to the center divider or into the left turn lane, enter a designated left turn lane at the opening without crossing a solid line, enter a two-way center left turn lane within 200 feet respecting right-of-way and yielding to pedestrians, start signaling 100 feet before the turn, look over the left shoulder and reduce speed, stop behind the limit line (or before the crosswalk/intersection if no limit line), look both ways and begin the turn when it is safe, proceed into the intersection while turning to complete the turn in the left lane, keep the steering wheel straight until it is safe to start the turn, accelerate smoothly during and after the turn, and allow the steering wheel to straighten in the new lane.`
- **TURN-LT-RED-07 (rule 7)**: dropped «MAY»
  - fields: `WHEN turning left at a red traffic signal light from a one-way street onto a one-way street, the DRIVER MAY may turn, must yield to other vehicles, pedestrians, or bicyclists with a green light, and look both ways before turning.`
  - statement: `WHEN turning left at a red traffic signal light from a one-way street onto a one-way street, the DRIVER may turn, must yield to other vehicles, pedestrians, or bicyclists with a green light, and look both ways before turning.`
- **TURN-UT-ALLOW-08 (rule 8)**: dropped «MAY»
  - fields: `WHEN making a U-turn, the DRIVER MAY may turn across a double yellow line, in a residential district if no vehicles are approaching within 200 feet, at an intersection on a green traffic light or green arrow unless a "NO U-TURN" sign is posted, on a divided highway if a center divider opening is provided.`
  - statement: `WHEN making a U-turn, the DRIVER may turn across a double yellow line, in a residential district if no vehicles are approaching within 200 feet, at an intersection on a green traffic light or green arrow unless a "NO U-TURN" sign is posted, on a divided highway if a center divider opening is provided.`
- **TURN-UT-PROHIB-09 (rule 9)**: dropped «do not»
  - fields: `WHEN making a U-turn, the DRIVER MUST NOT do not turn where a "NO U-TURN" sign is posted, at or on a railroad crossing, on a divided highway by crossing a dividing section, curb, strip of land, or two sets of double yellow lines, when unable to see clearly for 200 feet in each direction, on a one-way street, in front of a fire station, in business districts except at an intersection or on a divided highway with an opening provided.`
  - statement: `WHEN making a U-turn, the DRIVER MUST NOT turn where a "NO U-TURN" sign is posted, at or on a railroad crossing, on a divided highway by crossing a dividing section, curb, strip of land, or two sets of double yellow lines, when unable to see clearly for 200 feet in each direction, on a one-way street, in front of a fire station, in business districts except at an intersection or on a divided highway with an opening provided.`

## 4. Ids: ids and numbering (11)

- **TURN-RT-BAS-01 (rule 1)**: id is not topic-group-number (turning-RT-01)
- **TURN-RT-RED-02 (rule 2)**: id is not topic-group-number (turning-RT-02)
- **TURN-RT-ARROW-03 (rule 3)**: id is not topic-group-number (turning-RT-03)
- **TURN-RT-BUSLANE-04 (rule 4)**: id is not topic-group-number (turning-RT-04)
- **TURN-RT-DEDICATED-05 (rule 5)**: id is not topic-group-number (turning-RT-05)
- **TURN-LT-BAS-06 (rule 6)**: id is not topic-group-number (turning-LT-06)
- **TURN-LT-RED-07 (rule 7)**: id is not topic-group-number (turning-LT-07)
- **TURN-UT-ALLOW-08 (rule 8)**: id is not topic-group-number (turning-UT-08)
- **TURN-UT-PROHIB-09 (rule 9)**: id is not topic-group-number (turning-UT-09)
- group LT: numbers 06, 07 (expected 01, 02)
- group UT: numbers 08, 09 (expected 01, 02)
