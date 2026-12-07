# Semantic match: tx_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 18 covered, 11 partial, 29 missing |
| Extracted rules (39) | 23 match, 0 conflict, 0 duplicate, 0 out of scope, 16 extra |

## Partial gold rules (11)

- **PASS-PROC-04** (action; faithfulness): C3 only requires left side "clearly visible and free of approaching traffic"; gold also says "check well ahead for signs and pavement markings".
  - gold: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
  - C3 (PASS-GEN-03): WHEN overtaking another vehicle, the PASSER MUST NOT drive left of the center of the ROADWAY, UNLESS travel there is authorized AND the left side is clearly visible and free of approaching traffic for a distance sufficient to pass without interfering with the passed vehicle or approaching traffic.
- **PASS-PROC-07** (action; faithfulness): C8 only says "signal the intended lane change"; gold also requires to "turn the signal off after the lane change is completed".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C8 (PASS-PROC-02): WHEN changing lanes to start or finish a pass, the PASSER MUST signal the intended lane change.
- **PASS-LOC-01** (exception; conditions and exceptions): C16 adds "UNLESS an official traffic-control device authorizes... OR an obstruction"; gold says never drive on the left side.
  - gold: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
  - C16 (PASS-LOC-04): WHEN overtaking on a two-way ROADWAY with four or more lanes for moving traffic, the PASSER MUST NOT drive left of the center line to pass, UNLESS an official traffic-control device authorizes use of a designated lane left of center OR an obstruction makes left-of-center travel necessary and the PASSER yields to traffic that is an immediate hazard.
- **PASS-LOC-04** (condition; conditions and exceptions): C14 adds "AND the view is obstructed"; gold bans the left side "within 100 feet of a bridge, viaduct, or tunnel" always.
  - gold: WHEN within 100 feet of a bridge, viaduct, or tunnel, the DRIVER MUST NOT drive on the left side of the road.
  - C14 (PASS-LOC-02): WHEN approaching within 100 feet of or traversing a bridge, viaduct, or tunnel AND the view is obstructed, the PASSER MUST NOT drive on the left side of the ROADWAY to pass, UNLESS the ROADWAY is one-way.
- **PASS-LOC-05** (action; faithfulness): C20 only bans using the center lane "to pass"; gold also bans it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C20 (PASS-MARK-03): WHEN the center lane is marked or signed for left turns by traffic from both directions, the PASSER MUST NOT use the center lane to pass.
- **PASS-SIGN-02** (condition; conditions and exceptions): C15 applies on a curve only when "the view is obstructed"; gold bans passing after any curve "warning sign".
  - gold: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
  - C15 (PASS-LOC-03): WHEN approaching the crest of a grade or traveling on a curve AND the view is obstructed within a distance that creates a hazard if a vehicle approaches from the opposite direction, the PASSER MUST NOT drive on the left side of the ROADWAY to pass, UNLESS the ROADWAY is one-way.
- **PASS-SIDE-01** (condition; conditions and exceptions): C24 adds "and the other vehicle is making or about to make a left turn"; gold needs only safe conditions and road width.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C24 (PASS-SIDE-01): WHEN considering a pass on the right on the ROADWAY, the PASSER MAY ONLY pass on the right if conditions permit it safely and the other vehicle is making or about to make a left turn and the ROADWAY meets the statutory width and clearance conditions.
- **PASS-USER-01** (condition; conditions and exceptions): C29 applies only "approaching from behind" the bus; gold applies "from either direction".
  - gold: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
  - C29 (PASS-USER-02): WHEN approaching from behind a SCHOOL BUS stopped on a highway to load or unload a student AND the bus is operating its required visual signal, the DRIVER MUST stop before reaching the bus and remain stopped until the bus resumes motion, the bus driver signals permission to proceed, or the visual signal is no longer operating, UNLESS on a controlled-access highway and the bus is stopped in a loading zone that is part of or adjacent to the highway where pedestrians are not permitted to cross the ROADWAY.
- **PASS-USER-13** (condition; conditions and exceptions): C32 applies only "when overtaking a MOTORCYCLIST"; gold applies whenever "near a MOTORCYCLE in a traffic lane".
  - gold: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
  - C32 (PASS-USER-05): WHEN overtaking a MOTORCYCLIST, the DRIVER of a motor vehicle MUST NOT drive in a manner that deprives the MOTORCYCLIST of full use of the lane.
- **PASS-BEING-01** (exception; conditions and exceptions): C36 adds "UNLESS passing on the right is permitted"; gold says simply "MUST NOT increase speed" when being passed.
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST NOT increase speed.
  - C36 (PASS-BEING-02): WHEN another vehicle is overtaking, the PASSED DRIVER MUST NOT accelerate until completely passed, UNLESS passing on the right is permitted.
- **PASS-BEING-03** (condition; conditions and exceptions): C35 triggers on "an audible signal to pass"; gold triggers when "being passed on the left AND the lanes are not marked".
  - gold: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
  - C35 (PASS-BEING-01): WHEN another vehicle gives an audible signal to pass, the PASSED DRIVER MUST move or remain to the right in favor of the passing vehicle, UNLESS passing on the right is permitted.

## Conflicting extracted rules (0)


## Missing gold rules (29)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-02: WHEN about to pass, the PASSER MUST make certain the way is clear.
- PASS-GEN-04: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- PASS-GEN-06: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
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
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-02: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST stay in the DRIVER's lane.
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

## Extra (no gold equivalent) (16)

- C5 (PASS-GEN-05): WHEN completing a pass made left of the center of the ROADWAY, the PASSER MUST return to an authorized lane of travel as soon as practicable.
- C6 (PASS-GEN-06): WHEN overtaking another vehicle, the PASSER MUST NOT exceed the applicable speed limit to complete the pass.
- C7 (PASS-PROC-01): WHEN driving on a ROADWAY divided into two or more clearly marked lanes for traffic, the PASSER MUST NOT move out of the current lane to start or finish a pass, UNLESS the movement can be made safely.
- C9 (PASS-PROC-03): WHEN entering a lane from the right on a ROADWAY with at least three lanes for one-way traffic AND another vehicle is entering the same lane from the left, the PASSER MUST yield to the vehicle entering from the left.
- C12 (PASS-PROC-06): WHEN using a motor vehicle to overtake another vehicle, the PASSER MUST NOT sound the horn as a passing warning, UNLESS the audible warning is necessary for safe operation.
- C17 (PASS-LOC-05): WHEN overtaking on a three-lane ROADWAY carrying two-way traffic, the PASSER MAY ONLY use the center lane to pass if it is clear of traffic within a safe distance or is officially allocated exclusively to traffic moving in the same direction.
- C22 (PASS-MARK-05): WHEN a lane boundary is marked by double solid white lines, the PASSER MUST NOT cross that boundary to start or finish a pass.
- C23 (PASS-MARK-06): WHEN a same-direction lane boundary is marked by a single solid white line, the PASSER SHOULD NOT cross the line to start or finish a pass.
- C27 (PASS-SIDE-04): WHEN overtaking beside a left IMPROVED SHOULDER, the PASSER MUST NOT use the left IMPROVED SHOULDER as a passing lane, UNLESS an official traffic-control device permits or requires that use.
- C28 (PASS-USER-01): WHEN approaching from behind a vehicle stopped at a marked CROSSWALK or an unmarked CROSSWALK at an intersection to let a pedestrian cross, the DRIVER MUST NOT pass the stopped vehicle.
- C31 (PASS-USER-04): WHEN overtaking a CYCLIST with a motor vehicle, the PASSER SHOULD give the CYCLIST plenty of room and change lanes when needed to pass safely.
- C33 (PASS-USER-06): WHEN passing a motor vehicle, the MOTORCYCLIST MUST NOT pass while occupying the same lane as the vehicle being passed, UNLESS acting as a police officer performing official duties.
- C34 (PASS-USER-07): WHEN overtaking traffic in lanes moving in the same direction, the MOTORCYCLIST MUST NOT operate the motorcycle between those lanes, UNLESS acting as a police officer performing official duties.
- C37 (PASS-BEING-03): WHEN traveling more slowly than the normal speed of other vehicles at that time and place under existing conditions, the DRIVER MUST use the available right-hand lane or drive as close as practicable to the right-hand curb or edge of the ROADWAY, UNLESS passing another vehicle OR preparing to turn left at an intersection or into a private road or driveway.
- C38 (PASS-BEING-04): WHEN a faster vehicle is overtaking or waiting to overtake AND use of the right IMPROVED SHOULDER is necessary to let it pass and can be done safely, the DRIVER MAY drive on the right IMPROVED SHOULDER to allow the faster vehicle to pass.
- C39 (PASS-BEING-05): WHEN following a truck or a motor vehicle drawing another vehicle outside a business or residence district AND conditions permit leaving a gap, the DRIVER of a truck or a motor vehicle drawing another vehicle MUST leave sufficient space for a passing vehicle to enter and occupy the gap without danger, UNLESS overtaking the vehicle ahead.

## Covered gold rules (18)

- PASS-GEN-03 ← C8
- PASS-GEN-05 ← C2
- PASS-GEN-08 ← C21
- PASS-PROC-02 ← C10
- PASS-PROC-03 ← C8
- PASS-PROC-05 ← C4
- PASS-PROC-06 ← C1, C2, C11
- PASS-LOC-02 ← C13
- PASS-LOC-03 ← C15, C3
- PASS-MARK-01 ← C19
- PASS-MARK-02 ← C18, C3
- PASS-MARK-03 ← C18
- PASS-SIGN-01 ← C18
- PASS-SIDE-02 ← C26, C25
- PASS-SIDE-03 ← C25
- PASS-USER-02 ← C29
- PASS-USER-15 ← C30
- PASS-USER-16 ← C30

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| PASSED DRIVER | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| CYCLIST | CYCLIST |
| MOTORCYCLIST | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| SEPARATE ROADWAYS | (no gold equivalent) |
| MOVE OVER VEHICLE | SERVICE VEHICLE |
