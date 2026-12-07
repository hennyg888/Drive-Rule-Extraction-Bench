# Semantic match: tx_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 30 covered, 11 partial, 17 missing |
| Extracted rules (57) | 33 match, 0 conflict, 2 duplicate, 1 out of scope, 21 extra |

## Partial gold rules (11)

- **PASS-GEN-06** (condition; scope): C51 applies only "when passing a large truck"; gold applies to "passing another vehicle" generally.
  - gold: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
  - C51 (PASS-USER-10): WHEN passing a large truck, the PASSER MUST complete the PASS promptly without lingering alongside in the truck driver's blind spot.
- **PASS-GEN-08** (condition; conditions and exceptions): C21 only bans remaining in left lane "after completing a PASS"; gold bans any travel there "UNLESS passing".
  - gold: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
  - C21 (PASS-LOC-12): WHEN a sign designates the left lane for passing only, the DRIVER MUST NOT remain in the left lane after completing a PASS and becoming safely clear to return right.
- **PASS-PROC-01** (strength; strength): C23 says "SHOULD stay far enough back"; gold says "MUST keep enough distance".
  - gold: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
  - C23 (PASS-PROC-01): WHEN following another vehicle in preparation for a PASS, the PASSER SHOULD stay far enough back to see the road ahead rather than following closely before pulling out.
- **PASS-PROC-07** (action; faithfulness): C25 requires signaling before returning but omits gold's "turn the signal off after the lane change is completed".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C25 (PASS-PROC-03): WHEN intending to change lanes to PASS or to return after passing, the PASSER MUST signal the intended lane change before making it.
- **PASS-LOC-01** (exception; conditions and exceptions): C3 adds "UNLESS an official traffic-control device designates the lane"; gold has no exception.
  - gold: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
  - C3 (PASS-SIDE-03): WHEN the ROADWAY carries two-way traffic AND has four or more lanes, the PASSER MUST NOT drive left of its center line to PASS, UNLESS an official traffic-control device designates the lane for use in the PASSER's direction.
- **PASS-LOC-04** (condition; conditions and exceptions): C16 adds "the view is obstructed on the approach"; gold bans within 100 feet of bridge, viaduct or tunnel unconditionally.
  - gold: WHEN within 100 feet of a bridge, viaduct, or tunnel, the DRIVER MUST NOT drive on the left side of the road.
  - C16 (PASS-LOC-07): WHEN approaching within 100 feet of a bridge, viaduct or tunnel on a two-way ROADWAY AND the view is obstructed on the approach, the PASSER MUST NOT drive left of the center of the ROADWAY to PASS.
- **PASS-LOC-05** (action; faithfulness): C18 bans only using it "to PASS"; gold also bans use "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C18 (PASS-LOC-09): WHEN a center lane is designated for left turns from either direction, the PASSER MUST NOT drive in that lane to PASS.
- **PASS-SIGN-02** (condition; conditions and exceptions): C12 bans passing only where a curve "limits the view"; gold bans passing in signed curves or winding sections regardless.
  - gold: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
  - C12 (PASS-LOC-03): WHEN a hill, curve or other obstruction limits the view of approaching traffic needed for a PASS, the PASSER MUST NOT use the opposing side of the ROADWAY to PASS.
- **PASS-SIDE-02** (condition; conditions and exceptions): C9 adds that using the shoulder must be "necessary"; gold requires only that "conditions permit doing so safely".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C9 (PASS-SIDE-09): WHEN the vehicle ahead is slowing or stopped on the main traveled portion of the highway, disabled, or preparing to make a left turn AND using the IMPROVED SHOULDER is necessary and can be done safely, the PASSER MAY drive on the IMPROVED SHOULDER to the right of the main traveled portion to PASS that vehicle.
  - C8 (PASS-SIDE-08): WHEN passing on the right, the PASSER MUST NOT leave the main traveled portion of the ROADWAY to PASS, UNLESS the operation is authorized on an IMPROVED SHOULDER.
- **PASS-USER-08** (exception; conditions and exceptions): C52 adds "UNLESS traffic or road conditions require slowing"; gold says simply "MUST maintain speed".
  - gold: WHEN having passed a TRUCK, the PASSER MUST maintain speed.
  - C52 (PASS-USER-11): WHEN having just moved back in front of a truck after passing it, the PASSER MUST maintain speed rather than slowing abruptly in front of the truck, UNLESS traffic or road conditions require slowing.
- **PASS-BEING-05** (strength; strength): C53 says "SHOULD keep to the far side of the lane"; gold says "MUST keep to the side".
  - gold: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
  - C53 (PASS-USER-12): WHEN being passed by a large truck, the DRIVER SHOULD keep to the far side of the lane from the truck and ease speed slightly to help it pass.

## Conflicting extracted rules (0)


## Missing gold rules (17)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-04: WHEN about to pass a TRUCK, the PASSER MUST NOT move into the passing lane before checking front and rear, mirrors and BLIND SPOTS, and confirming the lane is clear and the road is a legal passing zone.
- PASS-USER-05: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
- PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
- PASS-USER-11: WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to pass.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-04: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.

## Duplicates (2)

- C13 (PASS-LOC-04): WHEN approaching within 100 feet of an intersection or railroad grade crossing in a municipality on a two-way ROADWAY, the PASSER MUST NOT drive left of the center of the ROADWAY to PASS. — narrower restatement of C15's intersection ban
- C14 (PASS-LOC-05): WHEN approaching within 100 feet of or traversing an intersection or railroad grade crossing outside a municipality on a two-way ROADWAY AND the intersection or crossing is designated by a no-passing sign or marking, the PASSER MUST NOT drive left of the center of the ROADWAY to PASS. — narrower restatement of C15's intersection ban

## Out of scope (1)

- C39 (PASS-YIELD-06): WHEN moving more slowly than the normal speed of other vehicles at that time and place under existing conditions, the DRIVER MUST drive in the available right-hand lane or as close as practicable to the right curb or edge of the ROADWAY, UNLESS passing another vehicle OR preparing for a left turn at an intersection or into a private road or driveway. — slower-traffic lane choice by speed, which scope notes exclude

## Extra (no gold equivalent) (21)

- C4 (PASS-SIDE-04): WHEN a two-way ROADWAY is divided into three lanes AND the center lane is available for passing AND it is clear of traffic within a safe distance, the PASSER MAY use the center lane to PASS.
- C5 (PASS-SIDE-05): WHEN conditions permit passing safely on the right AND the other vehicle is making or about to make a left turn, the PASSER MAY PASS on its right on the ROADWAY.
- C17 (PASS-LOC-08): WHEN awaiting access to a ferry operated by the Texas Transportation Commission on a two-way ROADWAY, the DRIVER MUST NOT drive left of the center of the ROADWAY to PASS waiting traffic.
- C19 (PASS-LOC-10): WHEN two solid white lines separate same-direction lanes, the PASSER MUST NOT cross the double line to PASS.
- C20 (PASS-LOC-11): WHEN a single solid white lane line separates the PASSER from another same-direction lane, the PASSER SHOULD NOT cross the line to PASS.
- C22 (PASS-LOC-13): WHEN a regulatory sign excludes the PASSER's class of vehicle from a lane at the time of the PASS, the PASSER MUST NOT use that lane to PASS, UNLESS the posted restriction allows the maneuver.
- C26 (PASS-PROC-04): WHEN moving from a marked lane to PASS or to return after a PASS, the PASSER MUST NOT move from the lane until the movement can be made safely.
- C28 (PASS-PROC-06): WHEN using headlights while approaching another vehicle from the rear within 300 feet, the PASSER MUST NOT use the high beam.
- C29 (PASS-PROC-07): WHEN accelerating to PASS, the PASSER MUST NOT exceed the lawful speed for the road and conditions to complete the PASS.
- C33 (PASS-PROC-11): WHEN a PASS requires returning to an authorized lane of travel, the PASSER MUST return to an authorized lane as soon as practicable.
- C34 (PASS-YIELD-01): WHEN being overtaken by another vehicle AND its DRIVER gives an audible signal, the DRIVER MUST move or remain to the right in favor of the overtaking vehicle, UNLESS passing on the right is permitted.
- C38 (PASS-YIELD-05): WHEN another vehicle is traveling faster AND using the right IMPROVED SHOULDER is necessary to let it PASS and can be done safely, the DRIVER MAY drive on that IMPROVED SHOULDER to let the faster vehicle PASS.
- C40 (PASS-YIELD-07): WHEN outside a BUSINESS DISTRICT or RESIDENCE DISTRICT AND following another truck or motor vehicle drawing another vehicle AND conditions permit, the DRIVER of a truck or a motor vehicle drawing another vehicle MUST leave sufficient space for an overtaking vehicle to safely enter and occupy the gap.
- C41 (PASS-YIELD-08): WHEN traveling in a caravan or motorcade outside a BUSINESS DISTRICT or RESIDENCE DISTRICT, the DRIVER MUST leave sufficient space behind the preceding vehicle for a vehicle passing the DRIVER to safely enter and occupy the gap, UNLESS the vehicles are in a funeral procession.
- C42 (PASS-USER-01): WHEN approaching from behind a vehicle stopped at a CROSSWALK to permit a pedestrian to cross the ROADWAY, the DRIVER MUST NOT PASS the stopped vehicle.
- C44 (PASS-USER-03): WHEN approaching a school bus displaying alternating flashing amber lights, the DRIVER MUST slow down and prepare to stop rather than speed up to get past the bus.
- C46 (PASS-USER-05): WHEN overtaking a motor vehicle in ordinary highway traffic, the DRIVER of a motorcycle MUST NOT PASS the motor vehicle in the same lane as the vehicle being passed, UNLESS the motorcyclist is a police officer performing official duties.
- C47 (PASS-USER-06): WHEN overtaking traffic in lanes going the same direction, the DRIVER of a motorcycle MUST NOT ride between the lanes of traffic, UNLESS the motorcyclist is a police officer performing official duties.
- C48 (PASS-USER-07): WHEN overtaking a CYCLIST, the PASSER SHOULD give the CYCLIST plenty of room and move into another lane if possible.
- C49 (PASS-USER-08): WHEN approaching a right turn behind a CYCLIST traveling straight ahead, the DRIVER MUST NOT overtake the CYCLIST and cut across the CYCLIST's path to make the turn.
- C55 (PASS-USER-14): WHEN an authorized emergency vehicle using the required audible and visual signals or a police vehicle lawfully using only an audible signal is immediately approaching from behind, the DRIVER MUST yield, immediately pull parallel and as close as possible to the right-hand curb or edge clear of any intersection, and stop there until the emergency vehicle has passed, UNLESS a police officer directs otherwise.

## Covered gold rules (30)

- PASS-GEN-02 ← C24
- PASS-GEN-03 ← C25
- PASS-GEN-04 ← C27
- PASS-GEN-05 ← C30
- PASS-PROC-02 ← C24
- PASS-PROC-03 ← C25
- PASS-PROC-05 ← C2, C32
- PASS-PROC-06 ← C1, C30, C31
- PASS-LOC-02 ← C15
- PASS-LOC-03 ← C12
- PASS-MARK-01 ← C11
- PASS-MARK-02 ← C10, C2
- PASS-MARK-03 ← C10
- PASS-SIGN-01 ← C10
- PASS-SIDE-01 ← C1, C6, C7
- PASS-SIDE-03 ← C8
- PASS-USER-01 ← C43
- PASS-USER-02 ← C43
- PASS-USER-06 ← C51
- PASS-USER-07 ← C31
- PASS-USER-10 ← C54
- PASS-USER-13 ← C45
- PASS-USER-14 ← C50
- PASS-USER-15 ← C56, C57
- PASS-USER-16 ← C56, C57
- PASS-BEING-01 ← C35, C36
- PASS-BEING-02 ← C36
- PASS-BEING-03 ← C37
- PASS-BEING-06 ← C53
- PASS-BEING-10 ← C25

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO-PASSING ZONE | NO-PASSING ZONE |
| SEPARATE ROADWAYS | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| CROSSWALK | (no gold equivalent) |
| CYCLIST | CYCLIST |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| PROTECTED ROADSIDE VEHICLE | SERVICE VEHICLE |
