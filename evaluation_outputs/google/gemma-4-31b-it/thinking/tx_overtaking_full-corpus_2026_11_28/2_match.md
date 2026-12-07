# Semantic match: tx_overtaking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-144612-eval-match-tx_overtaking_full-corpus_2026_11_28` |
| Gold rules | 23 covered, 7 partial, 28 missing |
| Extracted rules (31) | 27 match, 0 conflict, 0 duplicate, 3 out of scope, 1 extra |

## Partial gold rules (7)

- **PASS-GEN-04** (strength; strength): C11 says "MAY tap the horn when necessary"; gold says "MUST tap the horn".
  - gold: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
  - C11 (PASS-PROC-03): WHEN passing another vehicle, the PASSER MAY tap the horn when necessary to avoid surprising the driver ahead.
- **PASS-PROC-06** (exception; conditions and exceptions): C15 has no exception; gold adds "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C15 (PASS-PROC-07): WHEN passing on a TWO-LANE ROAD, the PASSER MUST pass on the left AND not return to the right lane until the overtaken vehicle is safely cleared AND the overtaken vehicle is visible in the rearview mirror.
- **PASS-PROC-07** (exception; conditions and exceptions): C16 has no exception; gold adds "UNLESS the PASSER passed on a paved shoulder" a slowing, disabled or left-turning vehicle.
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C16 (PASS-PROC-08): WHEN returning to the right lane after a PASS on a TWO-LANE ROAD, the PASSER MUST turn on the right turn signal AND return to the right lane AND turn off the signal after completion.
- **PASS-SIDE-01** (strength; strength): C18/C19 say "MAY pass on the right"; gold says "MAY ONLY pass on the right in a traffic lane".
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C18 (PASS-SIDE-01): WHEN the road is clear of parked vehicles or other lane obstructions AND the road is wide enough for two or more lanes in each direction, the PASSER MAY pass on the right.
  - C19 (PASS-SIDE-02): WHEN driving on a ONE-WAY ROAD, the PASSER MAY pass on the right.
- **PASS-SIDE-02** (strength; strength): C20 says "MAY pass on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C20 (PASS-SIDE-03): WHEN the vehicle being passed is slowing OR stopped on the main traveled portion of the highway OR disabled OR preparing to make a left turn, the PASSER MAY pass on a paved shoulder.
- **PASS-BEING-04** (strength; strength): C25 says "SHOULD make it as safe and easy"; gold says "MUST make it as safe and easy".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
  - C25 (PASS-BEING-04): WHEN another vehicle is passing, the BEING PASSED SHOULD make it as safe and easy as possible for the other driver to pass.
- **PASS-BEING-05** (strength; strength): C29 says "SHOULD keep to the far side of the lane"; gold says "MUST keep to the side" farther from the truck.
  - gold: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
  - C29 (PASS-BEING-05): WHEN a truck is passing, the BEING PASSED SHOULD keep to the far side of the lane AND slightly reduce speed AND not speed up.

## Conflicting extracted rules (0)


## Missing gold rules (28)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-MARK-01: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
- PASS-MARK-02: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
- PASS-MARK-03: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
- PASS-SIGN-01: WHEN in a NO-PASSING ZONE marked for the DRIVER's direction by a 'No Passing Zone' pennant sign or a 'Do Not Pass' sign, the DRIVER MUST NOT pass other vehicles.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-08: WHEN having passed a TRUCK, the PASSER MUST maintain speed.
- PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
- PASS-USER-10: WHEN there is a possibility a TRUCK ahead might make a right turn, the DRIVER MUST NOT pass the TRUCK on the right.
- PASS-USER-11: WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to pass.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-13: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (0)

None.

## Out of scope (3)

- C2 (PASS-GEN-02): WHEN driving slower than other vehicles on the road, the DRIVER MUST stay in the right-hand lane. — lane choice by speed without mention of passing
- C3 (PASS-GEN-03): WHEN driving slower than other vehicles on a roadway with more than one lane in the same direction, the DRIVER MUST travel in a lane other than the farthest left lane. — lane choice by speed for slower traffic, not tied to passing
- C30 (PASS-USER-04): WHEN meeting a truck coming from the opposite direction, the DRIVER SHOULD keep as far to the side as possible to avoid a sideswipe crash and reduce wind turbulence. — about meeting an oncoming truck, not passing or being passed

## Extra (no gold equivalent) (1)

- C4 (PASS-LOC-01): WHEN pavement markings or signs prohibit driving on the left, the DRIVER MUST NOT drive on the left side of the road.

## Covered gold rules (23)

- PASS-GEN-02 ← C9
- PASS-GEN-03 ← C10
- PASS-GEN-05 ← C12
- PASS-GEN-06 ← C17
- PASS-GEN-07 ← C1
- PASS-PROC-02 ← C13
- PASS-PROC-03 ← C13
- PASS-PROC-04 ← C14
- PASS-PROC-05 ← C14
- PASS-LOC-01 ← C5
- PASS-LOC-02 ← C6
- PASS-LOC-03 ← C7
- PASS-LOC-04 ← C8
- PASS-SIDE-03 ← C21
- PASS-USER-04 ← C26
- PASS-USER-05 ← C26
- PASS-USER-06 ← C27
- PASS-USER-07 ← C28
- PASS-USER-14 ← C31
- PASS-BEING-01 ← C22
- PASS-BEING-02 ← C23
- PASS-BEING-03 ← C24
- PASS-BEING-06 ← C29

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| BEING PASSED | (no gold equivalent) |
| TWO-LANE ROAD | (no gold equivalent) |
| ONE-WAY ROAD | (no gold equivalent) |
| CYCLIST | CYCLIST |
