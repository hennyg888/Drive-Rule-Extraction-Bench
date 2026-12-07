# Semantic match: ca_parking_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_parking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 48 covered, 12 partial, 4 missing |
| Extracted rules (60) | 59 match, 0 conflict, 0 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (12)

- **PARK-PAR-06** (condition; conditions and exceptions): C4 applies "WHEN the vehicle has been parked" generally; gold applies after finishing "the steps to PARALLEL PARK".
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C4 (PARK-GEN-04): WHEN the vehicle has been parked, the DRIVER MUST turn off the vehicle and set the parking brake.
- **PARK-PAR-07** (strength; strength): C12 puts the final position under "MUST"; gold says "SHOULD end with the vehicle parallel to and within 18 inches".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C12 (PARK-PAR-06): WHEN backing into a parallel parking space AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb, pulling forward and backward as needed, so the vehicle ends parallel to and within 18 inches of the curb.
- **PARK-HILL-06** (strength; strength): C16 makes the wheel touching the curb part of a "MUST"; gold says "SHOULD let the front wheel gently touch the curb".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C16 (PARK-HILL-04): WHEN parking headed uphill next to a curb, the DRIVER MUST turn the front wheels away from the curb (left, towards the center of the road) and let the vehicle roll back a few inches so the wheel gently touches the curb.
- **PARK-CURB-06** (condition; conditions and exceptions): C23 covers only "a blue painted curb"; gold adds "OR a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C23 (PARK-CURB-06): WHEN at a blue painted curb, the DRIVER MUST NOT park, UNLESS the DRIVER is a disabled person OR is driving a disabled person, AND the vehicle displays a special placard or special license plate.
- **PARK-CURB-07** (exception; conditions and exceptions): C22 extends the bus exception to standing and parking; gold "MUST NOT stand or park" has no exception.
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stand or park.
  - C22 (PARK-CURB-05): WHEN at a red painted curb, the DRIVER MUST NOT stop, stand, or park, UNLESS the vehicle is a bus AND the red zone is marked for buses only.
- **PARK-PROH-10** (condition; conditions and exceptions): C34 bans parking "within 20 feet" of any crosswalk; gold limits 20 feet to "where no curb extension is present".
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C34 (PARK-PROH-11): WHEN within 20 feet of a marked or unmarked CROSSWALK, the DRIVER MUST NOT park or leave the vehicle.
  - C35 (PARK-PROH-12): WHEN within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
- **PARK-EMER-01** (exception; conditions and exceptions): C46 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C46 (PARK-EMER-01): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers.
- **PARK-EMER-07** (exception; conditions and exceptions): C51 and C54 require staying inside with no exception; gold adds "UNLESS there is not enough space on the shoulder OR there is a guardrail...".
  - gold: WHEN the vehicle is stopped on a freeway because of an emergency or vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C51 (PARK-EMER-06): WHEN the DRIVER must stop on a freeway, the DRIVER MUST park completely off the pavement and stay in the vehicle with the doors locked until help arrives.
  - C54 (PARK-EMER-09): WHEN the vehicle is disabled on a freeway shoulder, the DRIVER MUST stay inside the vehicle with the seat belt on until help arrives.
- **PARK-EMER-10** (action; faithfulness): C57 omits the signal; gold requires "MUST turn on the right turn signal" before moving onto the right shoulder.
  - gold: WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.
  - C57 (PARK-EMER-12): WHEN stopped by a law enforcement officer, the DRIVER MUST move completely onto the right shoulder, even if in the HOV LANE, and stop in a well-lit area when possible.
- **PARK-EMER-12** (exception; conditions and exceptions): C50 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
  - C50 (PARK-EMER-05): WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST call for emergency roadside assistance and stay in the vehicle until help arrives.
- **PARK-EMER-13** (strength; strength): C58 says "SHOULD consider ... activating the emergency flashers"; gold says "MUST activate the emergency flashers and wait".
  - gold: WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve.
  - C58 (PARK-EMER-13): WHEN fog becomes too thick to drive safely, the DRIVER SHOULD consider pulling off the road, activating the emergency flashers and waiting for conditions to improve.
- **PARK-EMER-15** (exception; conditions and exceptions): C53 requires returning with no exception; gold adds "UNLESS there is not enough space on the shoulder OR there is a guardrail...".
  - gold: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C53 (PARK-EMER-08): WHEN the vehicle is disabled on a freeway shoulder AND the DRIVER must get out of the vehicle, the DRIVER MUST exit and re-enter the vehicle on the right side away from traffic, and return to the vehicle as soon as possible.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-14: WHEN driving in high winds, the DRIVER SHOULD pull over and wait for the storm to pass when it is safer to do so.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (1)

- C6 (PARK-GEN-06): WHEN parking where parking is permitted next to a BICYCLE LANE, the DRIVER MAY drive in the BICYCLE LANE.

## Covered gold rules (48)

- PARK-GEN-02 ← C40
- PARK-GEN-03 ← C1
- PARK-GEN-04 ← C3
- PARK-GEN-05 ← C2
- PARK-GEN-06 ← C5
- PARK-GEN-07 ← C59
- PARK-GEN-08 ← C60
- PARK-PAR-01 ← C7, C8
- PARK-PAR-02 ← C9, C8
- PARK-PAR-03 ← C10
- PARK-PAR-04 ← C11
- PARK-PAR-05 ← C12
- PARK-HILL-01 ← C13
- PARK-HILL-02 ← C14
- PARK-HILL-03 ← C15
- PARK-HILL-04 ← C16
- PARK-HILL-05 ← C17
- PARK-CURB-01 ← C18
- PARK-CURB-02 ← C19
- PARK-CURB-03 ← C20
- PARK-CURB-04 ← C21
- PARK-CURB-05 ← C22
- PARK-PROH-01 ← C24
- PARK-PROH-02 ← C25
- PARK-PROH-03 ← C26, C27
- PARK-PROH-04 ← C28
- PARK-PROH-05 ← C29
- PARK-PROH-06 ← C30
- PARK-PROH-07 ← C31
- PARK-PROH-08 ← C32
- PARK-PROH-09 ← C33
- PARK-PROH-11 ← C36
- PARK-PROH-12 ← C37
- PARK-PROH-13 ← C38, C39
- PARK-NOSTP-01 ← C42
- PARK-NOSTP-02 ← C43
- PARK-NOSTP-03 ← C41
- PARK-NOSTP-04 ← C45
- PARK-NOSTP-05 ← C44
- PARK-EMER-02 ← C47
- PARK-EMER-03 ← C48
- PARK-EMER-04 ← C49
- PARK-EMER-05 ← C52
- PARK-EMER-06 ← C51
- PARK-EMER-08 ← C53
- PARK-EMER-09 ← C55
- PARK-EMER-11 ← C58
- PARK-EMER-16 ← C56

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| BICYCLE LANE | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
| HOV LANE | (no gold equivalent) |
| NO PARKING sign | (no gold equivalent) |
