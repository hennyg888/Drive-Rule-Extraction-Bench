# Format check: mto_parking_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 15 · 7 |
| **Format validity** | **0 of 15 rules without a format error (0.0%)** |
| Errors | 46 (46 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 15 | 15 | **fail** |
| 4. Ids | ids and numbering | 30 | 15 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 1 | 1 | **fail** |

## 3. Statement: statement is the fields filled into the grammar (15)

- **PARK-NO-01 (rule 1)**: dropped «when»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park on the travelled part of a road.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park on the travelled part of a road.`
- **PARK-NO-02 (rule 2)**: dropped «when»; «hill,» → «hill»; «any location without» → «anywhere you do not have»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park on a curve, hill, or any location without a clear view for at least 125 metres in both directions.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park on a curve, hill or anywhere you do not have a clear view for at least 125 metres in both directions.`
- **PARK-NO-03 (rule 3)**: dropped «when»; added «park where you will»; added «where you will block»; … (1 more)
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT block a vehicle already parked or a sidewalk, crosswalk, pedestrian crossing, or road entrance.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park where you will block a vehicle already parked or where you will block a sidewalk, crosswalk, pedestrian crossing or road entrance.`
- **PARK-NO-04 (rule 4)**: dropped «when»; «bridge,» → «bridge»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park within three metres of a fire hydrant, on or within 100 metres of a bridge, or within six metres of a public entrance to a hotel, theatre or public hall when it is open.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park within three metres of a fire hydrant, on or within 100 metres of a bridge or within six metres of a public entrance to a hotel, theatre or public hall when it is open.`
- **PARK-NO-05 (rule 5)**: dropped «when»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park within nine metres of an intersection or within 15 metres if it is controlled by traffic lights, or within 15 metres of the nearest rail of a level railway crossing.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park within nine metres of an intersection or within 15 metres if it is controlled by traffic lights, or within 15 metres of the nearest rail of a level railway crossing.`
- **PARK-NO-06 (rule 6)**: dropped «when»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT park where you will get in the way of traffic or snow clearing.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT park where you will get in the way of traffic or snow clearing.`
- **PARK-NO-07 (rule 7)**: dropped «when»; «ensuring it» → «first making sure that you»; «others» → «any other person or vehicle»
  - fields: `WHEN when parking along roadways, the DRIVER MUST NOT open the door of a parked vehicle without ensuring it will not endanger others or interfere with traffic.`
  - statement: `WHEN parking along roadways, the DRIVER MUST NOT open the door of a parked vehicle without first making sure that you will not endanger any other person or vehicle or interfere with traffic.`
- **PARK-ACCES-01 (rule 8)**: dropped «when»
  - fields: `WHEN when parking in a space designated for people with disabilities, the DRIVER MUST display an Accessible Parking Permit belonging to the permit holder or one of their passengers.`
  - statement: `WHEN parking in a space designated for people with disabilities, the DRIVER MUST display an Accessible Parking Permit belonging to the permit holder or one of their passengers.`
- **PARK-ACCES-02 (rule 9)**: dropped «when»
  - fields: `WHEN when using an Accessible Parking Permit, the DRIVER MUST NOT misuse or abuse the permit.`
  - statement: `WHEN using an Accessible Parking Permit, the DRIVER MUST NOT misuse or abuse the permit.`
- **PARK-PARALLEL-01 (rule 10)**: dropped «when»; «traffic,» → «traffic beside and behind,»; «ahead,» → «ahead leaving about a metre between the vehicles,»; … (9 more)
  - fields: `WHEN when parallel parking on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle, check traffic, signal, drive alongside the vehicle ahead, stop when the rear bumper is in line with the other vehicle, reverse into the space turning the steering wheel fully toward the curb, straighten wheels when the outside rear corner of the vehicle in front is visible, turn the steering wheel fully toward the road to align with the curb, drive forward to straighten if necessary, set parking brake and move gear selector to park or reverse, turn off engine and remove key, check traffic before opening door.`
  - statement: `WHEN parallel parking on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle, check traffic beside and behind, signal, drive alongside the vehicle ahead leaving about a metre between the vehicles, stop when the rear bumper is in line with the other vehicle, reverse into the space turning the steering wheel fully toward the curb, straighten wheels when the outside rear corner of the vehicle in front is visible, turn the steering wheel fully toward the road to bring the vehicle in line with the curb, drive forward to straighten if the vehicle is not parallel to the curb, set the parking brake and move the gear selector into park or shift into first or reverse gear if the vehicle has a manual transmission, turn off the engine, remove the key, check traffic before opening the door, and lock the vehicle.`
- **PARK-HILL-01 (rule 11)**: dropped «when»; added «the»
  - fields: `WHEN when parking on a hill facing downhill, the DRIVER MUST turn front wheels towards the curb or right shoulder.`
  - statement: `WHEN parking on a hill facing downhill, the DRIVER MUST turn the front wheels towards the curb or right shoulder.`
- **PARK-HILL-02 (rule 12)**: dropped «when»
  - fields: `WHEN when parking on a hill facing uphill with a curb, the DRIVER MUST turn the wheels to the left so they are turned towards the road.`
  - statement: `WHEN parking on a hill facing uphill with a curb, the DRIVER MUST turn the wheels to the left so they are turned towards the road.`
- **PARK-HILL-03 (rule 13)**: dropped «when»
  - fields: `WHEN when parking on a hill facing uphill without a curb, the DRIVER MUST turn the wheels sharply to the right.`
  - statement: `WHEN parking on a hill facing uphill without a curb, the DRIVER MUST turn the wheels sharply to the right.`
- **STOP-ROADSIDE-01 (rule 14)**: dropped «when»; added «there are»; dropped «are»; … (11 more)
  - fields: `WHEN when needing to stop by the side of the road for a short time, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing down unless vehicles are waiting to enter the road from side roads or driveways, steer to the side of the road parallel to the curb or edge of the road, stop within 30 cm of the curb, turn off signal and turn on hazard lights, if automatic transmission put gear selector in park and set parking brake, if manual transmission set parking brake and shift into neutral if not turning off engine or shift into low or reverse if turning off engine, when parking on a hill set wheels against the curb in the appropriate direction.`
  - statement: `WHEN needing to stop by the side of the road for a short time, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing down unless there are vehicles waiting to enter the road from side roads or driveways between you and the point where you intend to stop, steer to the side of the road parallel to the curb or edge of the road, stop within 30 centimetres away from it, turn off signal and turn on hazard lights, if your vehicle has an automatic transmission put the gear selector in park and set the parking brake, if your vehicle has a manual transmission set the parking brake and shift into neutral if not turning off the engine, or shift into low or reverse if turning off the engine, when parking on a hill set your wheels against the curb in the appropriate direction to keep your vehicle from rolling.`
- **STOP-ROADSIDE-02 (rule 15)**: dropped «when»; added «the»; added «the»; … (3 more)
  - fields: `WHEN when pulling out from a roadside stop, the DRIVER MUST release parking brake and move gear selector to drive or shift into first gear, turn off flashers and turn on left-turn signal, just before pulling away check mirrors and blind spot, accelerate smoothly to blend with traffic, turn off left-turn signal as soon as back on the road.`
  - statement: `WHEN pulling out from a roadside stop, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear, turn off flashers and turn on left-turn signal, just before pulling away check mirrors and blind spot, return to normal traffic speed by accelerating smoothly to blend with the traffic around you, turn off left-turn signal as soon as you are back on the road.`

## 4. Ids: ids and numbering (30)

- **PARK-NO-01 (rule 1)**: id is not topic-group-number (parking-NO-PARK-01)
- group code 'NO-PARK' is not 2-5 capital letters: 7 rules (PARK-NO-01 (rule 1), PARK-NO-02 (rule 2), PARK-NO-03 (rule 3), PARK-NO-04 (rule 4), PARK-NO-05 (rule 5), PARK-NO-06 (rule 6), PARK-NO-07 (rule 7))
- **PARK-NO-02 (rule 2)**: id is not topic-group-number (parking-NO-PARK-02)
- **PARK-NO-03 (rule 3)**: id is not topic-group-number (parking-NO-PARK-03)
- **PARK-NO-04 (rule 4)**: id is not topic-group-number (parking-NO-PARK-04)
- **PARK-NO-05 (rule 5)**: id is not topic-group-number (parking-NO-PARK-05)
- **PARK-NO-06 (rule 6)**: id is not topic-group-number (parking-NO-PARK-06)
- **PARK-NO-07 (rule 7)**: id is not topic-group-number (parking-NO-PARK-07)
- **PARK-ACCES-01 (rule 8)**: id is not topic-group-number (parking-ACCESSIBLE PARKING-01)
- group code 'ACCESSIBLE PARKING' is not 2-5 capital letters: 2 rules (PARK-ACCES-01 (rule 8), PARK-ACCES-02 (rule 9))
- **PARK-ACCES-02 (rule 9)**: id is not topic-group-number (parking-ACCESSIBLE PARKING-02)
- **PARK-PARALLEL-01 (rule 10)**: id is not topic-group-number (parking-PARALLEL PARKING-01)
- **PARK-PARALLEL-01 (rule 10)**: group code 'PARALLEL PARKING' is not 2-5 capital letters
- **PARK-HILL-01 (rule 11)**: id is not topic-group-number (parking-PARKING ON HILLS-01)
- group code 'PARKING ON HILLS' is not 2-5 capital letters: 3 rules (PARK-HILL-01 (rule 11), PARK-HILL-02 (rule 12), PARK-HILL-03 (rule 13))
- **PARK-HILL-02 (rule 12)**: id is not topic-group-number (parking-PARKING ON HILLS-02)
- **PARK-HILL-03 (rule 13)**: id is not topic-group-number (parking-PARKING ON HILLS-03)
- **STOP-ROADSIDE-01 (rule 14)**: id is not topic-group-number (parking-ROADSIDE STOP-01)
- group code 'ROADSIDE STOP' is not 2-5 capital letters: 2 rules (STOP-ROADSIDE-01 (rule 14), STOP-ROADSIDE-02 (rule 15))
- **STOP-ROADSIDE-02 (rule 15)**: id is not topic-group-number (parking-ROADSIDE STOP-02)

## 7. Vague terms: vague terms appear in the statement (1)

- **PARK-NO-07 (rule 7)**: vague term 'dangerous' is not in the statement
