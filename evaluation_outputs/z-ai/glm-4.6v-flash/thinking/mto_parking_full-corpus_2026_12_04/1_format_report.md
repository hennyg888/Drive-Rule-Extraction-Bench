# Format check: mto_parking_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 12 · 8 |
| **Format validity** | **0 of 12 rules without a format error (0.0%)** |
| Errors | 25 (22 in rules, 3 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 10 | 10 | **fail** |
| 4. Ids | ids and numbering | 15 | 12 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (10)

- **PARK-PROHIBITED-03 (rule 3)**: dropped «when»; added «park where you will»
  - fields: `WHEN when parking, the DRIVER MUST NOT block a vehicle already parked or where you will block a sidewalk, crosswalk, pedestrian crossing or road entrance.`
  - statement: `WHEN parking, the DRIVER MUST NOT park where you will block a vehicle already parked or where you will block a sidewalk, crosswalk, pedestrian crossing or road entrance.`
- **PARK-PROHIBITED-04 (rule 4)**: dropped «when»
  - fields: `WHEN when parking, the DRIVER MUST NOT park within three metres of a fire hydrant, on or within 100 metres of a bridge or within six metres of a public entrance to a hotel, theatre or public hall when it is open to the public.`
  - statement: `WHEN parking, the DRIVER MUST NOT park within three metres of a fire hydrant, on or within 100 metres of a bridge or within six metres of a public entrance to a hotel, theatre or public hall when it is open to the public.`
- **PARK-PROHIBITED-05 (rule 5)**: dropped «when»
  - fields: `WHEN when parking, the DRIVER MUST NOT park within nine metres of an intersection or within 15 metres if it is controlled by traffic lights.`
  - statement: `WHEN parking, the DRIVER MUST NOT park within nine metres of an intersection or within 15 metres if it is controlled by traffic lights.`
- **PARK-PROHIBITED-06 (rule 6)**: dropped «when»
  - fields: `WHEN when parking, the DRIVER MUST NOT park within 15 metres of the nearest rail of a level railway crossing.`
  - statement: `WHEN parking, the DRIVER MUST NOT park within 15 metres of the nearest rail of a level railway crossing.`
- **PARK-PROHIBITED-07 (rule 7)**: dropped «when»
  - fields: `WHEN when parking, the DRIVER MUST NOT park where you will get in the way of traffic or snow clearing.`
  - statement: `WHEN parking, the DRIVER MUST NOT park where you will get in the way of traffic or snow clearing.`
- **PARK-PROHIBITED-08 (rule 8)**: dropped «when»
  - fields: `WHEN when opening the driver's door next to traffic, the DRIVER MUST NOT open the door in the path of a cyclist.`
  - statement: `WHEN opening the driver's door next to traffic, the DRIVER MUST NOT open the door in the path of a cyclist.`
- **PARK-PERMITTED-09 (rule 9)**: added «parking»
  - fields: `WHEN in a space designated for people with disabilities, the DRIVER MUST display an Accessible Parking Permit in the windshield of the vehicle.`
  - statement: `WHEN parking in a space designated for people with disabilities, the DRIVER MUST display an Accessible Parking Permit in the windshield of the vehicle.`
- **PARK-PROCEDURE-10 (rule 10)**: «traffic,» → «traffic beside and behind,»; «parallel,» → «alongside the vehicle ahead leaving about a metre,»; «aligns,» → «is in line,»; … (5 more)
  - fields: `WHEN attempting to parallel park on the right-hand side of the road, the DRIVER MUST find a space approximately one and one-half times longer than the vehicle, check traffic, signal, drive parallel, stop when rear bumper aligns, reverse into space with steering toward curb, straighten wheels when visible, adjust if needed, set parking brake, turn off engine, remove key, check traffic before opening door.`
  - statement: `WHEN attempting to parallel park on the right-hand side of the road, the DRIVER MUST find a space approximately one and one-half times longer than the vehicle, check traffic beside and behind, signal, drive alongside the vehicle ahead leaving about a metre, stop when rear bumper is in line, reverse into space turning steering fully toward curb, straighten wheels when outside rear corner is visible, turn steering fully toward road to align with curb, drive forward to straighten if needed, set parking brake and move gear selector into park or reverse, turn off engine, remove key, check traffic before opening door.`
- **PARK-PROCEDURE-11 (rule 11)**: dropped «facing downhill:»; added «the»; «toward curb/right shoulder;» → «towards the curb or right shoulder when facing downhill, turn the wheels towards the road when»; … (6 more)
  - fields: `WHEN parking on a hill, the DRIVER MUST facing downhill: turn front wheels toward curb/right shoulder; facing uphill with curb: turn wheels toward road/left; no curb: turn wheels sharply right; set parking brake and move gear selector accordingly.`
  - statement: `WHEN parking on a hill, the DRIVER MUST turn the front wheels towards the curb or right shoulder when facing downhill, turn the wheels towards the road when facing uphill with a curb, turn the wheels sharply to the right when facing uphill without a curb, and set the parking brake and move the gear selector into park or reverse as appropriate.`
- **STOP-PROCEDURE-12 (rule 12)**: «needing to stop» → «stopping»; «signal,» → «turn on signal before slowing,»; «parallel,» → «parallel to it,»; … (4 more)
  - fields: `WHEN needing to stop by the side of the road, the DRIVER MUST check mirrors and blind spot, signal, steer to the curb, stop parallel, turn off signal and turn on hazard lights, set parking brake and move gear selector; when resuming, release parking brake, select gear, signal left, check mirrors, accelerate smoothly.`
  - statement: `WHEN stopping by the side of the road, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing, steer to the curb, stop parallel to it, turn off signal and turn on hazard lights, set parking brake and move gear selector into park or neutral; when resuming, release parking brake, select gear, turn off hazard lights and turn on left-turn signal, check mirrors and blind spot, accelerate smoothly to blend with traffic.`

## 4. Ids: ids and numbering (15)

- more than one topic: PARK (11 rules), STOP (1 rules)
- group code 'PROHIBITED' is not 2-5 capital letters: 8 rules (PARK-PROHIBITED-01 (rule 1), PARK-PROHIBITED-02 (rule 2), PARK-PROHIBITED-03 (rule 3), PARK-PROHIBITED-04 (rule 4), PARK-PROHIBITED-05 (rule 5), PARK-PROHIBITED-06 (rule 6), PARK-PROHIBITED-07 (rule 7), PARK-PROHIBITED-08 (rule 8))
- **PARK-PERMITTED-09 (rule 9)**: group code 'PERMITTED' is not 2-5 capital letters
- group code 'PROCEDURE' is not 2-5 capital letters: 3 rules (PARK-PROCEDURE-10 (rule 10), PARK-PROCEDURE-11 (rule 11), STOP-PROCEDURE-12 (rule 12))
- group PERMITTED: numbers 09 (expected 01)
- group PROCEDURE: numbers 10, 11, 12 (expected 01, 02, 03)
