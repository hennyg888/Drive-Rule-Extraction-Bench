# Format check: mto_parking_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 21 · 2 |
| **Format validity** | **0 of 21 rules without a format error (0.0%)** |
| Errors | 44 (44 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 16 | 16 | **fail** |
| 4. Ids | ids and numbering | 26 | 21 | **fail** |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (16)

- **PARK-GEN-01 (rule 1)**: dropped «when»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park on the travelled part of a road.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park on the travelled part of a road.`
- **PARK-GEN-02 (rule 2)**: dropped «when»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park on a curve, hill or anywhere without a clear view for at least 125 metres in both directions.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park on a curve, hill or anywhere without a clear view for at least 125 metres in both directions.`
- **PARK-GEN-03 (rule 3)**: dropped «when»; added «park where you will»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT block a vehicle already parked or where you will block a sidewalk, crosswalk, pedestrian crossing or road entrance.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park where you will block a vehicle already parked or where you will block a sidewalk, crosswalk, pedestrian crossing or road entrance.`
- **PARK-GEN-04 (rule 4)**: dropped «when»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park within three metres of a fire hydrant, on or within 100 metres of a bridge, within six metres of a public entrance to a building when open, within nine metres of an intersection or within 15 metres if controlled by traffic lights, or within 15 metres of the nearest rail of a level railway crossing.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park within three metres of a fire hydrant, on or within 100 metres of a bridge, within six metres of a public entrance to a building when open, within nine metres of an intersection or within 15 metres if controlled by traffic lights, or within 15 metres of the nearest rail of a level railway crossing.`
- **PARK-GEN-05 (rule 5)**: dropped «when»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park where you will get in the way of traffic or snow clearing.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park where you will get in the way of traffic or snow clearing.`
- **PARK-GEN-06 (rule 6)**: «WHEN after» → «AFTER»
  - fields: `WHEN after parking a vehicle, the DRIVER MUST NOT open the door without first making sure that you will not endanger any other person or vehicle or interfere with traffic.`
  - statement: `AFTER parking a vehicle, the DRIVER MUST NOT open the door without first making sure that you will not endanger any other person or vehicle or interfere with traffic.`
- **PAR-PROC-01 (rule 8)**: dropped «when»
  - fields: `WHEN when parallel parking on a road where parking is allowed, the DRIVER MUST park parallel to the curb on the right side of the road in the direction of traffic.`
  - statement: `WHEN parallel parking on a road where parking is allowed, the DRIVER MUST park parallel to the curb on the right side of the road in the direction of traffic.`
- **STOP-PROC-01 (rule 13)**: dropped «when»
  - fields: `WHEN when needing to stop by the side of the road, the DRIVER SHOULD check mirrors and blind spot to see when the way is clear.`
  - statement: `WHEN needing to stop by the side of the road, the DRIVER SHOULD check mirrors and blind spot to see when the way is clear.`
- **STOP-PROC-02 (rule 14)**: dropped «when»; «down,» → «down»; dropped «unless»
  - fields: `WHEN when needing to stop by the side of the road, the DRIVER SHOULD turn on your signal before slowing down, UNLESS unless there are vehicles waiting to enter the road from side roads or driveways between you and the point where you intend to stop.`
  - statement: `WHEN needing to stop by the side of the road, the DRIVER SHOULD turn on your signal before slowing down UNLESS there are vehicles waiting to enter the road from side roads or driveways between you and the point where you intend to stop.`
- **STOP-PROC-03 (rule 15)**: dropped «when»
  - fields: `WHEN when needing to stop by the side of the road, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres away from it.`
  - statement: `WHEN needing to stop by the side of the road, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres away from it.`
- **STOP-PROC-04 (rule 16)**: «WHEN after» → «AFTER»
  - fields: `WHEN after stopping by the side of the road, the DRIVER MUST turn off your signal and turn on your hazard lights.`
  - statement: `AFTER stopping by the side of the road, the DRIVER MUST turn off your signal and turn on your hazard lights.`
- **RESUME-PROC-01 (rule 17)**: dropped «when»
  - fields: `WHEN when pulling out from a roadside stop, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.`
  - statement: `WHEN pulling out from a roadside stop, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.`
- **RESUME-PROC-02 (rule 18)**: dropped «when»
  - fields: `WHEN when pulling out from a roadside stop, the DRIVER MUST turn off your flashers and turn on your left-turn signal.`
  - statement: `WHEN pulling out from a roadside stop, the DRIVER MUST turn off your flashers and turn on your left-turn signal.`
- **RESUME-PROC-03 (rule 19)**: «WHEN just before» → «JUST BEFORE»
  - fields: `WHEN just before pulling away from a roadside stop, the DRIVER MUST check mirrors and blind spot to make sure the way is clear of vehicles and cyclists.`
  - statement: `JUST BEFORE pulling away from a roadside stop, the DRIVER MUST check mirrors and blind spot to make sure the way is clear of vehicles and cyclists.`
- **RESUME-PROC-04 (rule 20)**: dropped «when»
  - fields: `WHEN when pulling out from a roadside stop, the DRIVER MUST accelerate smoothly to blend with the traffic around you.`
  - statement: `WHEN pulling out from a roadside stop, the DRIVER MUST accelerate smoothly to blend with the traffic around you.`
- **RESUME-PROC-05 (rule 21)**: «WHEN after» → «AFTER»
  - fields: `WHEN after returning to normal traffic speed, the DRIVER MUST turn off your left-turn signal.`
  - statement: `AFTER returning to normal traffic speed, the DRIVER MUST turn off your left-turn signal.`

## 4. Ids: ids and numbering (26)

- **PARK-GEN-01 (rule 1)**: id is not topic-group-number (parking and stopping-GEN-01)
- **PARK-GEN-02 (rule 2)**: id is not topic-group-number (parking and stopping-GEN-02)
- **PARK-GEN-03 (rule 3)**: id is not topic-group-number (parking and stopping-GEN-03)
- **PARK-GEN-04 (rule 4)**: id is not topic-group-number (parking and stopping-GEN-04)
- **PARK-GEN-05 (rule 5)**: id is not topic-group-number (parking and stopping-GEN-05)
- **PARK-GEN-06 (rule 6)**: id is not topic-group-number (parking and stopping-GEN-06)
- **PARK-PWD-01 (rule 7)**: id is not topic-group-number (parking and stopping-PWD-01)
- **PAR-PROC-01 (rule 8)**: id is not topic-group-number (parking and stopping-PAR-01)
- **PAR-PROC-02 (rule 9)**: id is not topic-group-number (parking and stopping-PAR-02)
- **HILL-PROC-01 (rule 10)**: id is not topic-group-number (parking and stopping-HILL-01)
- **HILL-PROC-02 (rule 11)**: id is not topic-group-number (parking and stopping-HILL-02)
- **HILL-PROC-03 (rule 12)**: id is not topic-group-number (parking and stopping-HILL-03)
- **STOP-PROC-01 (rule 13)**: id is not topic-group-number (parking and stopping-STOP-01)
- **STOP-PROC-02 (rule 14)**: id is not topic-group-number (parking and stopping-STOP-02)
- **STOP-PROC-03 (rule 15)**: id is not topic-group-number (parking and stopping-STOP-03)
- **STOP-PROC-04 (rule 16)**: id is not topic-group-number (parking and stopping-STOP-04)
- **RESUME-PROC-01 (rule 17)**: id is not topic-group-number (parking and stopping-RESUME-01)
- group code 'RESUME' is not 2-5 capital letters: 5 rules (RESUME-PROC-01 (rule 17), RESUME-PROC-02 (rule 18), RESUME-PROC-03 (rule 19), RESUME-PROC-04 (rule 20), RESUME-PROC-05 (rule 21))
- **RESUME-PROC-02 (rule 18)**: id is not topic-group-number (parking and stopping-RESUME-02)
- **RESUME-PROC-03 (rule 19)**: id is not topic-group-number (parking and stopping-RESUME-03)
- **RESUME-PROC-04 (rule 20)**: id is not topic-group-number (parking and stopping-RESUME-04)
- **RESUME-PROC-05 (rule 21)**: id is not topic-group-number (parking and stopping-RESUME-05)

## 5. Force/modal: the force allows the modal (2)

- force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT): 2 rules (STOP-PROC-01 (rule 13), STOP-PROC-02 (rule 14))
