# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 38 covered, 7 partial, 13 missing |
| Extracted rules (47) | 40 match, 0 conflict, 1 duplicate, 3 out of scope, 3 extra |

## Partial gold rules (7)

- **PASS-GEN-01** (strength; strength): C2 says "SHOULD be patient and wait"; gold says "MUST be patient and wait".
  - gold: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
  - C2 (PASS-GEN-02): WHEN considering passing a vehicle, the DRIVER SHOULD be patient and wait until the time is right to pass.
- **PASS-GEN-09** (condition; conditions and exceptions): C26 applies "on a highway" broadly; gold applies "on a multi-lane FREEWAY".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C26 (PASS-SLOW-04): WHEN traveling faster than other traffic or passing other vehicles on a highway, the DRIVER MUST use the middle or left lane.
- **PASS-PROC-06** (exception; conditions and exceptions): C10 has no exception; gold adds "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C10 (PASS-PROC-03): WHEN passing a vehicle on a two-lane road, the PASSER MUST pass on the left and return to the right lane only after safely clearing the PASSED VEHICLE, when it can be seen in the rearview mirror.
- **PASS-USER-07** (condition; conditions and exceptions): C38 applies only "WHEN the TRUCK driver flashes the TRUCK's lights"; gold applies whenever "passing a TRUCK".
  - gold: WHEN passing a TRUCK, the PASSER MUST NOT move back into the lane in front of the TRUCK, UNLESS the entire front of the TRUCK can be seen in the rearview mirror.
  - C38 (PASS-TRUCK-05): WHEN the TRUCK driver flashes the TRUCK's lights after a pass, the PASSER MUST move back in front of the TRUCK only when the entire front of the TRUCK is visible in the rearview mirror.
- **PASS-USER-09** (condition; conditions and exceptions): C45 applies generally "approaching a TRUCK or bus ahead"; gold applies when "trying to reach an exit or turn, or a single-lane construction zone".
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C45 (PASS-TRUCK-12): WHEN approaching a TRUCK or bus ahead, the DRIVER MUST NOT cut in front of the TRUCK.
- **PASS-BEING-04** (strength; strength): C30 says "SHOULD make it as safe and easy as possible"; gold says "MUST make it as safe and easy".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
  - C30 (PASS-BEING-04): WHEN another vehicle is passing, the DRIVER SHOULD make it as safe and easy as possible for the other driver to pass.
- **PASS-BEING-09** (condition; conditions and exceptions): C32 applies "on a highway" broadly; gold applies "on a FREEWAY".
  - gold: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
  - C32 (PASS-BEING-06): WHEN on a highway in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.

## Conflicting extracted rules (0)


## Missing gold rules (13)

- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.

## Duplicates (1)

- C41 (PASS-TRUCK-08): WHEN a TRUCK is passing, the DRIVER MUST NOT speed up. — repeats C27 for the truck case, which gold folds into the general rule

## Out of scope (3)

- C19 (PASS-MARK-08): WHEN there is a pavement marking of double solid white lines, the DRIVER MUST NOT cross the double solid white lines. — double white lines ban crossing without mentioning passing; scope notes exclude it
- C23 (PASS-SLOW-01): WHEN driving slower than other vehicles on the road, the DRIVER MUST keep in the right-hand lane. — lane choice by speed without mentioning passing
- C25 (PASS-SLOW-03): WHEN driving at the minimum posted speed limit or below the normal flow of traffic on a highway, the DRIVER MUST use the right lane. — lane choice by speed without mentioning passing

## Extra (no gold equivalent) (3)

- C14 (PASS-MARK-03): WHEN driving on a two-lane road with two-way traffic, the DRIVER MUST keep to the right of the yellow center line.
- C24 (PASS-SLOW-02): WHEN on a roadway with more than one lane with vehicles traveling in the same direction AND driving slower than other traffic, the DRIVER SHOULD travel in a lane other than the farthest left lane, which is for passing only.
- C33 (PASS-BEING-07): WHEN following another vehicle on the highway, the DRIVER MUST stay out of the other driver's BLIND SPOT by staying behind or going around the vehicle, not by following to the side.

## Covered gold rules (38)

- PASS-GEN-02 ← C3
- PASS-GEN-03 ← C4
- PASS-GEN-04 ← C5
- PASS-GEN-05 ← C6
- PASS-GEN-06 ← C31
- PASS-GEN-07 ← C1
- PASS-PROC-01 ← C8
- PASS-PROC-02 ← C8
- PASS-PROC-03 ← C8
- PASS-PROC-04 ← C9
- PASS-PROC-05 ← C9
- PASS-PROC-07 ← C11
- PASS-LOC-01 ← C7
- PASS-LOC-02 ← C7
- PASS-LOC-03 ← C7
- PASS-LOC-04 ← C7
- PASS-MARK-01 ← C15, C18
- PASS-MARK-02 ← C16, C18
- PASS-MARK-03 ← C17
- PASS-SIGN-01 ← C12, C13
- PASS-SIDE-01 ← C20
- PASS-SIDE-02 ← C20
- PASS-SIDE-03 ← C21
- PASS-USER-04 ← C34
- PASS-USER-05 ← C35
- PASS-USER-06 ← C37
- PASS-USER-08 ← C39
- PASS-USER-10 ← C22
- PASS-USER-11 ← C44
- PASS-USER-13 ← C46, C47
- PASS-USER-17 ← C44
- PASS-BEING-01 ← C27
- PASS-BEING-02 ← C28
- PASS-BEING-03 ← C29
- PASS-BEING-05 ← C40
- PASS-BEING-06 ← C42
- PASS-BEING-07 ← C36
- PASS-BEING-10 ← C43

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| BLIND SPOT | BLIND SPOT |
| TRUCK | TRUCK |
