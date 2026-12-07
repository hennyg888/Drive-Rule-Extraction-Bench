# Semantic match: tx_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 14 covered, 11 partial, 33 missing |
| Extracted rules (37) | 21 match, 0 conflict, 2 duplicate, 0 out of scope, 14 extra |

## Partial gold rules (11)

- **PASS-GEN-02** (condition; conditions and exceptions): C2 requires a clear way only "when passing would require use of the side ... for opposing traffic"; gold applies to every pass.
  - gold: WHEN about to pass, the PASSER MUST make certain the way is clear.
  - C2 (PASS-LEFT-02): WHEN passing would require use of the side of the ROADWAY authorized for opposing traffic, the PASSER MUST NOT drive to that side, UNLESS that side is clearly visible AND it is free of approaching traffic for a sufficient distance to pass without interfering with an approaching vehicle or the vehicle being passed.
- **PASS-GEN-05** (strength; strength): C5 says "MUST NOT move back ... until safely clear"; gold says "SHOULD NOT cut in too quickly".
  - gold: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
  - C5 (PASS-LEFT-05): WHEN passing a vehicle on the left, the PASSER MUST NOT move back to the right side of the ROADWAY until safely clear of the passed vehicle.
- **PASS-GEN-08** (exception; conditions and exceptions): C14 adds "UNLESS another lawful use of the lane applies"; gold allows the left lane only "UNLESS passing".
  - gold: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
  - C14 (PASS-MARK-04): WHEN a Left Lane for Passing Only sign applies AND the pass is complete, the PASSER MUST leave the passing lane when it is safe to return to the right, UNLESS another lawful use of the lane applies.
- **PASS-PROC-07** (action; faithfulness): C7 only says "MUST signal the intended lane change" when returning; gold also requires to "turn the signal off after the lane change".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C7 (PASS-PROC-02): WHEN intending to change lanes to pass or to return after passing, the PASSER MUST signal the intended lane change.
- **PASS-LOC-04** (condition; conditions and exceptions): C21 adds "AND the PASSER's view is obstructed"; gold bans the left side "within 100 feet of a bridge, viaduct, or tunnel" unconditionally.
  - gold: WHEN within 100 feet of a bridge, viaduct, or tunnel, the DRIVER MUST NOT drive on the left side of the road.
  - C21 (PASS-LOC-05): WHEN on a two-way ROADWAY AND approaching within 100 feet of a bridge, viaduct or tunnel AND the PASSER's view is obstructed, the PASSER MUST NOT drive to the left side of the ROADWAY to pass.
- **PASS-LOC-05** (action; faithfulness): C15 only bans using the turn lane "to pass"; gold also bans it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C15 (PASS-MARK-05): WHEN a center lane is designated for left turns by traffic from either direction, the PASSER MUST NOT use the turn lane to pass.
- **PASS-SIGN-02** (condition; conditions and exceptions): C17 limits the ban to curves "where the view ahead is limited"; gold bans passing in any signed curve or winding section.
  - gold: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
  - C17 (PASS-LOC-01): WHEN on a two-way ROADWAY at a hill or curve or other place where the view ahead is limited, the PASSER MUST NOT pull into the opposing lane to pass.
- **PASS-SIDE-02** (condition; conditions and exceptions): C27 adds "AND shoulder use is necessary"; gold permits shoulder passing whenever safe and the vehicle is slowing, disabled or turning left.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C27 (PASS-RT-05): WHEN the vehicle being passed is slowing or stopped on the main traveled portion of the highway or is disabled or preparing to turn left AND shoulder use is necessary AND it can be done safely, the PASSER MAY drive on the IMPROVED SHOULDER to the right of the main traveled portion to pass that vehicle, UNLESS passing the vehicle is otherwise prohibited.
  - C26 (PASS-RT-04): WHEN passing on the right, the PASSER MUST NOT drive off the main traveled portion of the ROADWAY, UNLESS using an IMPROVED SHOULDER as authorized by law.
- **PASS-USER-01** (condition; conditions and exceptions): C29 applies only "when overtaking a school bus"; gold requires stopping "approaching a school bus from either direction".
  - gold: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
  - C29 (PASS-USER-02): WHEN overtaking a school bus stopped on the highway to receive or discharge a student AND the bus is displaying the SCHOOL BUS SIGNAL, the DRIVER MUST stop before reaching the bus and remain stopped until the bus resumes motion, the bus driver signals to proceed, or the signal is no longer actuated, UNLESS the bus is on a different roadway of a highway with separate roadways OR the bus is stopped in a loading zone on a controlled-access highway where pedestrians are not permitted to cross the roadway.
- **PASS-USER-13** (condition; conditions and exceptions): C30 applies only "when passing a motorcycle"; gold applies whenever "near a MOTORCYCLE in a traffic lane".
  - gold: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
  - C30 (PASS-USER-03): WHEN passing a motorcycle, the PASSER driving a car MUST NOT share the motorcycle's lane to get past it.
- **PASS-BEING-01** (exception; conditions and exceptions): C34 adds "UNLESS passing to the right is permitted"; gold says "MUST NOT increase speed" whenever being passed.
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST NOT increase speed.
  - C34 (PASS-BEING-02): WHEN being passed by another vehicle, the DRIVER MUST NOT accelerate until completely passed by that vehicle, UNLESS passing to the right is permitted.

## Conflicting extracted rules (0)


## Missing gold rules (33)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-04: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- PASS-GEN-06: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-LOC-01: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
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
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-02: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST stay in the DRIVER's lane.
- PASS-BEING-03: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
- PASS-BEING-04: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
- PASS-BEING-05: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
- PASS-BEING-06: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER SHOULD slightly reduce speed.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (2)

- C18 (PASS-LOC-02): WHEN on a two-way ROADWAY in a municipality AND approaching within 100 feet of an intersection or railroad grade crossing, the PASSER MUST NOT drive to the left side of the ROADWAY to pass. — narrower restatement of the intersection/railroad ban already stated by C20
- C19 (PASS-LOC-03): WHEN on a two-way ROADWAY outside a municipality AND approaching within 100 feet of an intersection or railroad grade crossing indicated by a sign or marking placed under the no-passing-zone law, the PASSER MUST NOT drive to the left side of the ROADWAY to pass. — narrower restatement of the intersection/railroad ban already stated by C20

## Out of scope (0)

None.

## Extra (no gold equivalent) (14)

- C4 (PASS-LEFT-04): WHEN passing outside a lane authorized for ordinary travel in the PASSER's direction, the PASSER MUST return to an authorized lane of travel as soon as practicable.
- C8 (PASS-PROC-03): WHEN moving out of a marked lane to pass or to return after passing, the PASSER MUST NOT make the lane change, UNLESS the movement can be made safely.
- C10 (PASS-PROC-05): WHEN overtaking another vehicle, the PASSER MUST NOT exceed the lawful speed for the road and conditions to complete the pass.
- C13 (PASS-MARK-03): WHEN a Pass With Care sign ends a NO-PASSING ZONE AND the pass is otherwise lawful and safe, the PASSER MAY pass beyond the sign.
- C16 (PASS-MARK-06): WHEN a two-way ROADWAY is divided into three marked lanes AND the center lane is not reserved for a different use AND the center lane is clearly visible and free of approaching traffic for a sufficient distance to pass safely, the PASSER MAY use the center lane to overtake a vehicle traveling in the same direction, UNLESS passing is otherwise prohibited.
- C22 (PASS-LOC-06): WHEN awaiting access to a ferry operated by the Texas Transportation Commission on a two-way ROADWAY, the DRIVER MUST NOT drive to the left side of the ROADWAY to pass waiting vehicles.
- C23 (PASS-RT-01): WHEN the vehicle ahead is making or about to make a left turn AND the pass can be made safely, the PASSER MAY pass on the right, UNLESS the pass requires leaving the main traveled portion of the ROADWAY other than by lawful use of an IMPROVED SHOULDER.
- C28 (PASS-USER-01): WHEN approaching from the rear of a vehicle stopped at a marked crosswalk or at an unmarked crosswalk at an intersection to permit a pedestrian to cross, the DRIVER MUST NOT pass the stopped vehicle.
- C31 (PASS-USER-04): WHEN overtaking another motor vehicle on a laned ROADWAY, the DRIVER of a motorcycle MUST NOT pass the motor vehicle while in the same lane as the vehicle being passed, UNLESS the statutory exception for a police officer performing official duties applies.
- C32 (PASS-USER-05): WHEN overtaking traffic traveling in adjacent lanes in the same direction, the DRIVER of a motorcycle MUST NOT operate the motorcycle between those lanes, UNLESS the statutory exception for a police officer performing official duties applies.
- C33 (PASS-BEING-01): WHEN being overtaken AND the PASSER gives an audible signal, the DRIVER MUST move or remain to the right in favor of the PASSER, UNLESS passing to the right is permitted.
- C35 (PASS-BEING-03): WHEN another vehicle is traveling faster AND use of the right IMPROVED SHOULDER is necessary to allow that vehicle to pass AND the shoulder movement can be made safely, the DRIVER MAY drive on the right IMPROVED SHOULDER to let the faster vehicle pass.
- C36 (PASS-BEING-04): WHEN outside a business or residence district AND following another truck or motor vehicle drawing another vehicle AND conditions permit, the DRIVER of a truck or a motor vehicle drawing another vehicle MUST leave sufficient space for a passing vehicle to enter and occupy the space without danger, UNLESS the DRIVER is passing the vehicle ahead.
- C37 (PASS-BEING-05): WHEN driving on a ROADWAY outside a business or residence district, the DRIVER in a caravan or motorcade MUST leave sufficient space between the vehicle and the next vehicle in the caravan or motorcade for another vehicle to enter and occupy the space without danger, UNLESS the vehicles are in a funeral procession.

## Covered gold rules (14)

- PASS-GEN-03 ← C7
- PASS-PROC-02 ← C6
- PASS-PROC-03 ← C7
- PASS-PROC-05 ← C3
- PASS-PROC-06 ← C1, C5, C9
- PASS-LOC-02 ← C20
- PASS-LOC-03 ← C17
- PASS-MARK-01 ← C12
- PASS-MARK-02 ← C11, C2
- PASS-MARK-03 ← C11
- PASS-SIGN-01 ← C11
- PASS-SIDE-01 ← C1, C24, C25
- PASS-SIDE-03 ← C26
- PASS-USER-02 ← C29

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO-PASSING ZONE | NO-PASSING ZONE |
| SCHOOL BUS SIGNAL | (no gold equivalent) |
