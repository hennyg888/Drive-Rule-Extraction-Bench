# Semantic match: tx_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 20 covered, 12 partial, 26 missing |
| Extracted rules (45) | 24 match, 0 conflict, 0 duplicate, 2 out of scope, 19 extra |

## Partial gold rules (12)

- **PASS-GEN-02** (condition; conditions and exceptions): C2 requires a clear way only "when passing would require driving left of the center"; gold applies to every pass: "make certain the way is clear".
  - gold: WHEN about to pass, the PASSER MUST make certain the way is clear.
  - C2 (PASS-GEN-02): WHEN passing would require driving left of the center of the ROADWAY, the PASSER MUST NOT drive left of center to pass, UNLESS the left side is clearly visible AND it is free of approaching traffic for a distance sufficient to pass without interfering with the vehicle being passed or with a vehicle approaching from the opposite direction.
- **PASS-GEN-06** (condition; scope): C34 forbids lingering only "when passing a large truck"; gold applies "when passing another vehicle" to any blind spot.
  - gold: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
  - C34 (PASS-USER-08): WHEN passing a large truck, the PASSER MUST NOT linger alongside the truck.
- **PASS-PROC-07** (action; faithfulness): C7 only says "signal the intended lane change before moving"; gold also requires to "turn the signal off after the lane change is completed".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C7 (PASS-PROC-02): WHEN intending to change lanes to begin or finish a pass, the PASSER MUST signal the intended lane change before moving.
- **PASS-LOC-01** (exception; conditions and exceptions): C16 adds "UNLESS a TRAFFIC CONTROL DEVICE authorizes use of a lane left of the center line"; gold has no exception.
  - gold: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
  - C16 (PASS-LOC-06): WHEN on a two-way ROADWAY with four or more lanes for moving traffic, the PASSER MUST NOT drive left of the center line to pass, UNLESS a TRAFFIC CONTROL DEVICE authorizes use of a lane left of the center line.
- **PASS-LOC-02** (condition; conditions and exceptions): C13 bans it outside municipalities only when "a sign or marking prohibits crossing"; gold bans driving left within 100 feet everywhere.
  - gold: WHEN within 100 feet of or crossing an intersection or railroad crossing, the DRIVER MUST NOT drive on the left side of the road.
  - C12 (PASS-LOC-02): WHEN approaching within 100 feet of an intersection or railroad grade crossing on a two-way ROADWAY in a municipality, the PASSER MUST NOT drive left of the center of the ROADWAY to pass.
  - C13 (PASS-LOC-03): WHEN approaching within 100 feet of an intersection or railroad grade crossing on a two-way ROADWAY outside a municipality AND a sign or marking prohibits crossing the center line to pass, the PASSER MUST NOT drive left of the center of the ROADWAY to pass.
- **PASS-LOC-03** (condition; conditions and exceptions): C11 requires the "view is obstructed" at a grade crest or curve; gold bans the left side on any "hill, curve".
  - gold: WHEN on a hill, curve, or any other place where vision is limited, the DRIVER MUST NOT drive on the left side of the road.
  - C11 (PASS-LOC-01): WHEN approaching the crest of a grade or a curve on a two-way ROADWAY AND the view is obstructed within a distance that would create a hazard if another vehicle approached from the opposite direction, the PASSER MUST NOT drive left of the center of the ROADWAY to pass.
  - C2 (PASS-GEN-02): WHEN passing would require driving left of the center of the ROADWAY, the PASSER MUST NOT drive left of center to pass, UNLESS the left side is clearly visible AND it is free of approaching traffic for a distance sufficient to pass without interfering with the vehicle being passed or with a vehicle approaching from the opposite direction.
- **PASS-LOC-04** (condition; conditions and exceptions): C14 adds "AND the view is obstructed"; gold bans the left side within 100 feet of a bridge, viaduct or tunnel regardless.
  - gold: WHEN within 100 feet of a bridge, viaduct, or tunnel, the DRIVER MUST NOT drive on the left side of the road.
  - C14 (PASS-LOC-04): WHEN approaching within 100 feet of a bridge, viaduct, or tunnel on a two-way ROADWAY AND the view is obstructed, the PASSER MUST NOT drive left of the center of the ROADWAY to pass.
- **PASS-USER-01** (condition; conditions and exceptions): C27 applies only "approaching from behind a school bus"; gold applies "from either direction".
  - gold: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
  - C27 (PASS-USER-01): WHEN approaching from behind a school bus stopped on a highway to receive or discharge a student AND the bus is operating its required visual stop signal, the DRIVER MUST stop before reaching the bus and remain stopped until the bus resumes motion, the bus driver signals the DRIVER to proceed, or the visual stop signal is no longer actuated, UNLESS the highway has SEPARATE ROADWAYS and the bus is on a different ROADWAY OR the highway has SEPARATE ROADWAYS and is a controlled-access highway and the bus is stopped in a loading zone on or adjacent to the highway where pedestrians are not permitted to cross the ROADWAY.
- **PASS-USER-02** (condition; conditions and exceptions): C27 covers only drivers "approaching from behind"; gold covers any driver who has stopped for the bus, including oncoming.
  - gold: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
  - C27 (PASS-USER-01): WHEN approaching from behind a school bus stopped on a highway to receive or discharge a student AND the bus is operating its required visual stop signal, the DRIVER MUST stop before reaching the bus and remain stopped until the bus resumes motion, the bus driver signals the DRIVER to proceed, or the visual stop signal is no longer actuated, UNLESS the highway has SEPARATE ROADWAYS and the bus is on a different ROADWAY OR the highway has SEPARATE ROADWAYS and is a controlled-access highway and the bus is stopped in a loading zone on or adjacent to the highway where pedestrians are not permitted to cross the ROADWAY.
- **PASS-USER-13** (exception; conditions and exceptions): C32 adds "UNLESS ... operating two motorcycles abreast"; gold says always allow a full lane width and "not attempt to share the lane".
  - gold: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
  - C32 (PASS-USER-06): WHEN overtaking a motorcycle, the PASSER of a motor vehicle MUST NOT deprive the motorcycle of full use of its lane, UNLESS the PASSER and the rider being passed are operating two motorcycles abreast in the lane as permitted by law.
- **PASS-BEING-01** (exception; conditions and exceptions): C40 adds "UNLESS passing on the right is permitted"; gold says "MUST NOT increase speed" without exception.
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST NOT increase speed.
  - C40 (PASS-BEING-02): WHEN the overtaking vehicle has not completely passed, the DRIVER being overtaken MUST NOT accelerate, UNLESS passing on the right is permitted.
- **PASS-BEING-05** (strength; strength): C44 says "SHOULD keep to the side of the lane away from the truck"; gold says "MUST keep to the side".
  - gold: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
  - C44 (PASS-BEING-06): WHEN a large truck is passing AND slowing can be done safely, the DRIVER being overtaken SHOULD keep to the side of the lane away from the truck and reduce speed slightly to help the truck complete the pass.

## Conflicting extracted rules (0)


## Missing gold rules (26)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-04: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-04: WHEN about to pass a TRUCK, the PASSER MUST NOT move into the passing lane before checking front and rear, mirrors and BLIND SPOTS, and confirming the lane is clear and the road is a legal passing zone.
- PASS-USER-05: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
- PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
- PASS-USER-10: WHEN there is a possibility a TRUCK ahead might make a right turn, the DRIVER MUST NOT pass the TRUCK on the right.
- PASS-USER-11: WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to pass.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-02: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST stay in the DRIVER's lane.
- PASS-BEING-03: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
- PASS-BEING-04: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (0)

None.

## Out of scope (2)

- C20 (PASS-MARK-03): WHEN double solid white lines separate lanes moving in the same direction, the PASSER MUST NOT cross the double solid white lines to make or complete a pass. — double white lines between same-direction lanes are out of scope per scope notes
- C21 (PASS-MARK-04): WHEN a single solid white lane line separates lanes moving in the same direction, the PASSER SHOULD NOT cross the line to pass. — white lane-line crossing between same-direction lanes is a marking rule put out of scope

## Extra (no gold equivalent) (19)

- C4 (PASS-GEN-04): WHEN passing left of the center of the ROADWAY AND not using a lane authorized for traffic approaching from the opposite direction, the PASSER MUST return to an authorized lane of travel as soon as practicable.
- C5 (PASS-GEN-05): WHEN overtaking another vehicle, the PASSER MUST NOT exceed the applicable speed limit to complete the pass.
- C8 (PASS-PROC-03): WHEN beginning or finishing a pass on a ROADWAY divided into two or more clearly marked traffic lanes, the PASSER MUST NOT move out of the current lane, UNLESS the movement can be made safely.
- C9 (PASS-PROC-04): WHEN entering a lane from its right to make or finish a pass on a ROADWAY with at least three lanes for one-way traffic AND another vehicle is entering the same lane from its left, the PASSER MUST yield to the vehicle entering from the left.
- C15 (PASS-LOC-05): WHEN awaiting access to a ferry operated by the Texas Transportation Commission on a two-way ROADWAY, the PASSER MUST NOT drive left of the center of the ROADWAY to pass.
- C17 (PASS-LOC-07): WHEN on a two-way ROADWAY divided into three lanes AND the center lane is not allocated exclusively to traffic moving in the direction of the PASSER, the PASSER MUST NOT use the center lane to pass, UNLESS the center lane is clear of traffic within a safe distance AND no TRAFFIC CONTROL DEVICE prohibits using that lane to pass.
- C26 (PASS-SIDE-04): WHEN on a divided, limited-access, or controlled-access highway, the PASSER MUST NOT use the IMPROVED SHOULDER to the left as a passing lane, UNLESS a TRAFFIC CONTROL DEVICE permits or requires that use AND the maneuver can be made safely.
- C28 (PASS-USER-02): WHEN approaching from behind a vehicle stopped at a marked CROSSWALK or an unmarked CROSSWALK at an intersection to let a pedestrian cross, the DRIVER MUST NOT pass the stopped vehicle.
- C30 (PASS-USER-04): WHEN approaching a CYCLIST from behind to overtake, the PASSER of a motor vehicle SHOULD give the CYCLIST plenty of room and wait behind if there is not enough room to pass safely.
- C31 (PASS-USER-05): WHEN passing a CYCLIST traveling straight ahead AND preparing to turn right, the PASSER of a motor vehicle MUST NOT turn right immediately across the path of the CYCLIST after overtaking.
- C33 (PASS-USER-07): WHEN overtaking traffic on a laned ROADWAY, the PASSER operating a motorcycle MUST NOT ride between lanes of traffic moving in the same direction or pass a motor vehicle while in the same lane as that vehicle, UNLESS the PASSER is a police officer performing official duties.
- C36 (PASS-USER-10): WHEN overtaking a STREETCAR traveling in the same direction or temporarily stopped in that direction, the PASSER MUST NOT pass the STREETCAR on its left, UNLESS on a one-way ROADWAY OR the position of the STREETCAR makes passing on the right impracticable.
- C37 (PASS-USER-11): WHEN overtaking on the right a STREETCAR stopped or about to stop to receive or discharge passengers, the PASSER MUST stop to the rear of the nearest running board or door and wait until boarding passengers have boarded and alighting passengers have reached a place of safety, UNLESS a SAFETY ZONE has been established OR traffic at the intersection is controlled by a police officer or a traffic signal.
- C38 (PASS-USER-12): WHEN passing a STREETCAR on its right where passing is allowed, the PASSER MUST proceed at a reasonable speed and with due caution for pedestrians.
- C39 (PASS-BEING-01): WHEN the overtaking driver gives an audible signal, the DRIVER being overtaken MUST move or remain to the right in favor of the overtaking vehicle, UNLESS passing on the right is permitted.
- C41 (PASS-BEING-03): WHEN a faster vehicle is approaching from behind to pass AND use of the IMPROVED SHOULDER to the right is necessary to let it pass AND the movement can be made safely, the DRIVER MAY drive on that IMPROVED SHOULDER to let the faster vehicle pass.
- C42 (PASS-BEING-04): WHEN traveling slower than the normal speed of traffic at that time and place, the DRIVER MUST use the right-hand lane then available for traffic or drive as close as practicable to the right-hand curb or edge of the ROADWAY, UNLESS passing another vehicle OR preparing to turn left at an intersection or into a private road or driveway.
- C43 (PASS-BEING-05): WHEN another vehicle approaches from behind, the DRIVER MUST NOT use a turn signal to tell its driver that the other vehicle may pass.
- C45 (PASS-BEING-07): WHEN an authorized emergency vehicle using its required audible and visual signals is immediately approaching from behind, the DRIVER MUST yield the right-of-way, move as close as possible to the right-hand edge or curb of the ROADWAY clear of any intersection, and stop and remain there until the emergency vehicle has passed, UNLESS a police officer directs otherwise.

## Covered gold rules (20)

- PASS-GEN-03 ← C7
- PASS-GEN-05 ← C1
- PASS-GEN-08 ← C22
- PASS-PROC-02 ← C6
- PASS-PROC-03 ← C7
- PASS-PROC-05 ← C3
- PASS-PROC-06 ← C1, C10
- PASS-MARK-01 ← C19
- PASS-MARK-02 ← C18, C2
- PASS-MARK-03 ← C18
- PASS-SIGN-01 ← C18
- PASS-SIDE-01 ← C23
- PASS-SIDE-02 ← C25, C24
- PASS-SIDE-03 ← C24
- PASS-USER-06 ← C34
- PASS-USER-07 ← C35
- PASS-USER-08 ← C35
- PASS-USER-15 ← C29
- PASS-USER-16 ← C29
- PASS-BEING-06 ← C44

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| CROSSWALK | (no gold equivalent) |
| CYCLIST | CYCLIST |
| SEPARATE ROADWAYS | (no gold equivalent) |
| MOVE OVER VEHICLE | SERVICE VEHICLE |
| STREETCAR | (no gold equivalent) |
| SAFETY ZONE | (no gold equivalent) |
