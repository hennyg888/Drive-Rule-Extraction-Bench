# Semantic match: tx_overtaking_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 14 covered, 11 partial, 33 missing |
| Extracted rules (28) | 26 match, 0 conflict, 0 duplicate, 0 out of scope, 2 extra |

## Partial gold rules (11)

- **PASS-GEN-04** (strength; strength): C8 says "SHOULD tap the horn"; gold says "MUST tap the horn".
  - gold: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
  - C8 (PASS-PROC-03): WHEN passing another vehicle, the PASSER SHOULD tap the horn when necessary to avoid surprising the driver ahead.
- **PASS-GEN-06** (strength; strength): C24 says "SHOULD NOT drive or linger"; gold says "MUST either complete the PASS or slow down" out of blind spot.
  - gold: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
  - C24 (PASS-BLIND-01): WHEN passing, the PASSER SHOULD NOT drive or linger in the other driver's blind spot.
- **PASS-PROC-05** (condition; conditions and exceptions): C12 applies "WHEN preparing to pass" anywhere; gold limits it to "passing on a two-lane road".
  - gold: WHEN passing on a two-lane road, the PASSER MUST be sure there is enough time and space to overtake the car ahead and return to the right lane before an approaching car comes within 200 feet of the PASSER.
  - C12 (PASS-PROC-07): WHEN preparing to pass, the PASSER MUST ensure enough time and space to overtake the vehicle ahead and return to the right lane before an approaching car comes within 200 feet.
- **PASS-PROC-06** (exception; conditions and exceptions): C13/C14 lack gold's exception "UNLESS passing on a paved shoulder" for slowing, disabled or left-turning vehicles.
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C13 (PASS-PROC-08): WHEN passing, the PASSER MUST pass on the left.
  - C14 (PASS-PROC-09): WHEN passing, the PASSER MUST NOT return to the right lane until the overtaken vehicle is safely cleared AND the overtaken vehicle can be seen in the rearview mirror.
- **PASS-PROC-07** (action; faithfulness): C15 only says "turn on right turn signal"; gold adds "turn the signal off after the lane change is completed".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C15 (PASS-PROC-10): WHEN returning to right lane after passing, the PASSER MUST turn on right turn signal.
- **PASS-MARK-02** (condition; conditions and exceptions): C25 bans crossing only for "SOLID LINE"; gold also bans it when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C25 (PASS-MARK-01): WHEN there is a SOLID LINE on the driver's side of the road, the DRIVER MUST NOT cross the line to pass.
- **PASS-SIGN-01** (condition; conditions and exceptions): C28 covers only "Do Not Pass sign"; gold also includes the "'No Passing Zone' pennant sign".
  - gold: WHEN in a NO-PASSING ZONE marked for the DRIVER's direction by a 'No Passing Zone' pennant sign or a 'Do Not Pass' sign, the DRIVER MUST NOT pass other vehicles.
  - C28 (PASS-SIGN-01): WHEN a Do Not Pass sign is posted, the DRIVER MUST NOT pass other vehicles.
- **PASS-SIDE-01** (strength; strength): C16/C17 say "MAY pass on the right"; gold says "MAY ONLY pass on the right" when safe.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C16 (PASS-RIGHT-01): WHEN the road is clear of parked vehicles or other lane obstructions AND the road is wide enough for two or more lanes in each direction, the DRIVER MAY pass on the right.
  - C17 (PASS-RIGHT-02): WHEN on a one-way road, the DRIVER MAY pass on the right.
- **PASS-SIDE-02** (strength; strength): C18 says "MAY pass on the paved shoulder"; gold says "MAY ONLY pass on a paved shoulder".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C18 (PASS-RIGHT-03): WHEN the vehicle being passed is slowing or stopped on the main traveled portion OR is disabled OR is preparing to make a left turn, the DRIVER MAY pass on the paved shoulder.
- **PASS-BEING-03** (strength; strength): C22 says "SHOULD move as far to the right"; gold says "MUST safely move as far to the right".
  - gold: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
  - C22 (PASS-BEING-03): WHEN being passed on the left AND lanes are not marked, the DRIVER SHOULD move as far to the right as possible.
- **PASS-BEING-04** (strength; strength): C23 says "SHOULD make it as safe and easy"; gold says "MUST make it as safe and easy".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
  - C23 (PASS-BEING-04): WHEN another vehicle is passing, the DRIVER SHOULD make it as safe and easy as possible for the passing driver.

## Conflicting extracted rules (0)


## Missing gold rules (33)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-LOC-01: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-MARK-03: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-04: WHEN about to pass a TRUCK, the PASSER MUST NOT move into the passing lane before checking front and rear, mirrors and BLIND SPOTS, and confirming the lane is clear and the road is a legal passing zone.
- PASS-USER-05: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
- PASS-USER-06: WHEN passing a TRUCK, the PASSER MUST complete the PASS as quickly as possible and not stay alongside the TRUCK.
- PASS-USER-07: WHEN passing a TRUCK, the PASSER MUST NOT move back into the lane in front of the TRUCK, UNLESS the entire front of the TRUCK can be seen in the rearview mirror.
- PASS-USER-08: WHEN having passed a TRUCK, the PASSER MUST maintain speed.
- PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
- PASS-USER-10: WHEN there is a possibility a TRUCK ahead might make a right turn, the DRIVER MUST NOT pass the TRUCK on the right.
- PASS-USER-11: WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to pass.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-13: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-05: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
- PASS-BEING-06: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER SHOULD slightly reduce speed.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (2)

- C1 (PASS-LOC-01): WHEN pavement markings or signs prohibit driving on the left side of the road, the DRIVER MUST NOT drive on the left side of the road.
- C27 (PASS-MARK-03): WHEN driving on a two-lane rural road, the DRIVER MUST keep to the right of the yellow center line.

## Covered gold rules (14)

- PASS-GEN-02 ← C6
- PASS-GEN-03 ← C7
- PASS-GEN-05 ← C9
- PASS-GEN-07 ← C5
- PASS-PROC-02 ← C10
- PASS-PROC-03 ← C10
- PASS-PROC-04 ← C11
- PASS-LOC-02 ← C2
- PASS-LOC-03 ← C3
- PASS-LOC-04 ← C4
- PASS-MARK-01 ← C26, C25
- PASS-SIDE-03 ← C19
- PASS-BEING-01 ← C20
- PASS-BEING-02 ← C21

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| DRIVER BEING PASSED | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| SOLID LINE | SOLID YELLOW LINE |
| BROKEN LINE | BROKEN LINE |
