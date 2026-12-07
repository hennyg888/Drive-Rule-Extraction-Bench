# Semantic match: tx_overtaking_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_overtaking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 18 covered, 11 partial, 29 missing |
| Extracted rules (37) | 28 match, 0 conflict, 0 duplicate, 0 out of scope, 9 extra |

## Partial gold rules (11)

- **PASS-GEN-02** (condition; conditions and exceptions): C4 applies only "on a ROADWAY divided into two or more clearly marked lanes"; gold applies whenever "about to pass".
  - gold: WHEN about to pass, the PASSER MUST make certain the way is clear.
  - C4 (PASS-GEN-04): WHEN on a ROADWAY divided into two or more clearly marked lanes AND intending to pass, the DRIVER MUST NOT move from the lane being driven in, UNLESS the movement can be made safely.
- **PASS-PROC-04** (action; faithfulness): C7 requires the left side "free of approaching traffic" but omits gold's "check well ahead for signs and pavement markings of a NO-PASSING ZONE".
  - gold: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
  - C7 (PASS-PROC-01): WHEN on a two-way ROADWAY, the PASSER MUST NOT drive to the left side of the center of the ROADWAY to pass, UNLESS the left side is clearly visible AND free of approaching traffic for a distance sufficient to permit the PASS to be made without interfering with the safe operation of any approaching vehicle or the OVERTAKEN VEHICLE.
- **PASS-PROC-06** (strength; strength): C10 says "SHOULD return ... only when ... seen in the inside rearview mirror"; gold says MUST not return until "visible in the rearview mirror".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C1 (PASS-GEN-01): WHEN passing another vehicle going in the same direction, the PASSER MUST pass to the left of the OVERTAKEN VEHICLE at a safe distance, UNLESS passing on the right is permitted.
  - C2 (PASS-GEN-02): WHEN passing another vehicle on the left, the PASSER MUST NOT move back to the right until safely clear of the OVERTAKEN VEHICLE.
  - C10 (PASS-PROC-04): WHEN completing a PASS, the PASSER SHOULD return to the right lane only when the OVERTAKEN VEHICLE can be seen in the inside rearview mirror.
- **PASS-PROC-07** (action; faithfulness): C3 requires a signal to return after passing but omits gold's "turn the signal off after the lane change is completed".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C3 (PASS-GEN-03): WHEN changing lanes to pass or to return after passing, the PASSER MUST use a turn signal to indicate the intention to change lanes.
- **PASS-LOC-01** (exception; conditions and exceptions): C11 adds exceptions "obstruction makes it necessary" and turning into driveways; gold has no exception to "MUST NOT drive on the left side".
  - gold: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
  - C11 (PASS-PROC-05): WHEN on a ROADWAY with four or more lanes for moving vehicles that provides for two-way movement, the DRIVER MUST NOT drive left of the center line of the ROADWAY, including to pass, UNLESS an official traffic-control device designates a lane left of center for that vehicle OR an obstruction makes it necessary to drive left of center and the DRIVER yields the right-of-way OR crossing the center line to turn left into or out of an alley, private road, or driveway.
- **PASS-LOC-02** (condition; conditions and exceptions): C14 outside municipalities applies only where crossing "is shown by a sign or marking"; gold applies at every intersection or railroad crossing.
  - gold: WHEN within 100 feet of or crossing an intersection or railroad crossing, the DRIVER MUST NOT drive on the left side of the road.
  - C13 (PASS-LOC-02): WHEN approaching within 100 feet of or traversing an INTERSECTION or railroad grade crossing in a MUNICIPALITY, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a one-way ROADWAY OR turning left into or from an alley, private road, or driveway.
  - C14 (PASS-LOC-03): WHEN outside a MUNICIPALITY AND approaching within 100 feet of or traversing an INTERSECTION or railroad grade crossing that is shown by a sign or marking, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a one-way ROADWAY OR turning left into or from an alley, private road, or driveway.
- **PASS-LOC-03** (condition; conditions and exceptions): C12 covers only "crest of a grade or a curve"; gold also covers "any other place where vision is limited".
  - gold: WHEN on a hill, curve, or any other place where vision is limited, the DRIVER MUST NOT drive on the left side of the road.
  - C12 (PASS-LOC-01): WHEN approaching the crest of a grade or a curve in the highway where the DRIVER's view is obstructed for a distance that creates a hazard if another vehicle approaches from the opposite direction, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a one-way ROADWAY OR turning left into or from an alley, private road, or driveway.
- **PASS-LOC-05** (action; faithfulness): C17 forbids only using the lane "to pass"; gold also forbids using it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C17 (PASS-LOC-06): WHEN there is a center lane marked for two-way left turns, the PASSER MUST NOT use the center left-turn lane to pass.
- **PASS-USER-06** (strength; strength): C31 says "SHOULD NOT linger in the NO-ZONE"; gold says MUST "complete the PASS as quickly as possible and not stay alongside".
  - gold: WHEN passing a TRUCK, the PASSER MUST complete the PASS as quickly as possible and not stay alongside the TRUCK.
  - C31 (PASS-USER-05): WHEN passing a large truck or bus, the PASSER SHOULD NOT linger in the NO-ZONE beside the truck or bus, or move back in front of it before the whole front of the truck or bus can be seen in the rearview mirror.
- **PASS-USER-07** (strength; strength): C31 says "SHOULD NOT ... move back in front"; gold says "MUST NOT move back into the lane in front of the TRUCK".
  - gold: WHEN passing a TRUCK, the PASSER MUST NOT move back into the lane in front of the TRUCK, UNLESS the entire front of the TRUCK can be seen in the rearview mirror.
  - C31 (PASS-USER-05): WHEN passing a large truck or bus, the PASSER SHOULD NOT linger in the NO-ZONE beside the truck or bus, or move back in front of it before the whole front of the truck or bus can be seen in the rearview mirror.
- **PASS-BEING-02** (strength; strength): C37 says the driver being passed "SHOULD stay in the lane"; gold says "MUST stay in the DRIVER's lane".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST stay in the DRIVER's lane.
  - C37 (PASS-BEING-05): WHEN another vehicle is passing AND the PASSER needs room to return to the lane, the DRIVER being passed SHOULD stay in the lane and slow down if necessary to let the PASSER return safely.

## Conflicting extracted rules (0)


## Missing gold rules (29)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-04: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- PASS-GEN-05: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
- PASS-GEN-06: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-04: WHEN about to pass a TRUCK, the PASSER MUST NOT move into the passing lane before checking front and rear, mirrors and BLIND SPOTS, and confirming the lane is clear and the road is a legal passing zone.
- PASS-USER-05: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
- PASS-USER-08: WHEN having passed a TRUCK, the PASSER MUST maintain speed.
- PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
- PASS-USER-10: WHEN there is a possibility a TRUCK ahead might make a right turn, the DRIVER MUST NOT pass the TRUCK on the right.
- PASS-USER-11: WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to pass.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-13: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-03: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
- PASS-BEING-04: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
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

## Extra (no gold equivalent) (9)

- C5 (PASS-GEN-05): WHEN moving more slowly than the normal speed of other vehicles at the time and place under the existing conditions, the DRIVER MUST drive in the right-hand lane available for vehicles, or as close as practicable to the right-hand curb or edge of the ROADWAY, UNLESS passing another vehicle OR preparing for a left turn at an INTERSECTION or into a private road or driveway.
- C6 (PASS-GEN-06): WHEN passing another vehicle, the PASSER MUST NOT exceed the posted or statutory speed limit.
- C22 (PASS-MARK-05): WHEN lanes of traffic in the same direction are separated by a solid white line, the PASSER SHOULD NOT cross the line to change lanes to pass.
- C28 (PASS-USER-02): WHEN approaching from the rear a vehicle that is stopped at a marked CROSSWALK or at an unmarked CROSSWALK at an INTERSECTION to permit a pedestrian to cross the ROADWAY, the DRIVER MUST NOT overtake and pass the stopped vehicle.
- C30 (PASS-USER-04): WHEN passing a BICYCLIST traveling in the same direction, the PASSER MUST pass to the left at a safe distance and not move back to the right until safely clear of the BICYCLIST.
- C32 (PASS-USER-06): WHEN passing a motorcycle, the PASSER SHOULD use the adjacent lane and leave the motorcycle the full width of its lane.
- C33 (PASS-BEING-01): WHEN the PASSER gives an audible signal, the DRIVER being passed on the left MUST move to or remain to the right in favor of the PASSER, UNLESS passing on the right is permitted.
- C35 (PASS-BEING-03): WHEN another vehicle traveling faster is approaching from behind AND there is an IMPROVED SHOULDER AND driving on it is necessary AND can be done safely, the DRIVER MAY drive on the IMPROVED SHOULDER to the right of the MAIN TRAVELED PORTION to allow the faster vehicle to pass.
- C36 (PASS-BEING-04): WHEN an AUTHORIZED EMERGENCY VEHICLE approaches using audible and visual signals, the DRIVER MUST yield the right-of-way, immediately drive to a position parallel to and as close as possible to the right-hand edge or curb of the ROADWAY clear of any INTERSECTION, and stop and remain standing until the AUTHORIZED EMERGENCY VEHICLE has passed, UNLESS otherwise directed by a police officer.

## Covered gold rules (18)

- PASS-GEN-03 ← C3
- PASS-GEN-08 ← C23
- PASS-PROC-02 ← C9
- PASS-PROC-03 ← C3
- PASS-PROC-05 ← C8
- PASS-LOC-04 ← C15
- PASS-MARK-01 ← C20
- PASS-MARK-02 ← C18, C7
- PASS-MARK-03 ← C19
- PASS-SIGN-01 ← C21, C16
- PASS-SIDE-01 ← C24
- PASS-SIDE-02 ← C26
- PASS-SIDE-03 ← C25
- PASS-USER-01 ← C27
- PASS-USER-02 ← C27
- PASS-USER-15 ← C29
- PASS-USER-16 ← C29
- PASS-BEING-01 ← C34

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| OVERTAKEN VEHICLE | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| MAIN TRAVELED PORTION | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO-PASSING ZONE | NO-PASSING ZONE |
| INTERSECTION | (no gold equivalent) |
| MUNICIPALITY | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | (no gold equivalent) |
| MOVE-OVER VEHICLE | SERVICE VEHICLE |
| BICYCLIST | CYCLIST |
| BROKEN YELLOW LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| NO-ZONE | BLIND SPOT |
