# Semantic match: ca_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 12 covered, 12 partial, 28 missing |
| Extracted rules (41) | 31 match, 0 conflict, 1 duplicate, 0 out of scope, 9 extra |

## Partial gold rules (12)

- **PASS-MARK-01** (condition; conditions and exceptions): C16 covers only "double solid" or "solid-and-broken" centerlines; gold covers any "solid yellow line is on the DRIVER's side".
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C16 (PASS-MARK-02): WHEN a double solid yellow centerline or a solid-and-broken yellow centerline with the solid line on the driver's side separates opposing traffic, the PASSER MUST NOT cross the lines to PASS.
- **PASS-MARK-02** (condition; conditions and exceptions): C16 only forbids crossing double yellow "to PASS"; gold requires to "stay to the right" and "not pass over them" generally.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C16 (PASS-MARK-02): WHEN a double solid yellow centerline or a solid-and-broken yellow centerline with the solid line on the driver's side separates opposing traffic, the PASSER MUST NOT cross the lines to PASS.
- **PASS-LOC-01** (exception; conditions and exceptions): C10 adds "UNLESS on a one-way roadway" and limits to driving left of center; gold says "MUST NOT pass" without exception.
  - gold: WHEN approaching a hill or curve AND the PASSER cannot see if other traffic is approaching, the PASSER MUST NOT pass.
  - C10 (PASS-LOC-01): WHEN approaching or on the crest of a grade OR on a curve AND the view is obstructed within such distance as to create a hazard if a vehicle approaches from the opposite direction, the PASSER MUST NOT drive left of the center of the roadway to PASS, UNLESS on a one-way roadway.
- **PASS-LOC-02** (condition; conditions and exceptions): C11 limits bridge/tunnel to "view is obstructed" and omits "other hazardous area"; gold forbids passing within 100 feet unconditionally.
  - gold: WHEN within 100 feet of an INTERSECTION, bridge, tunnel, railroad crossing, or other hazardous area, the PASSER MUST NOT pass.
  - C11 (PASS-LOC-02): WHEN the view is obstructed while approaching within 100 feet of a bridge, viaduct or tunnel, the PASSER MUST NOT drive left of the center of the roadway to PASS, UNLESS on a one-way roadway.
  - C12 (PASS-LOC-03): WHEN approaching within 100 feet of or traversing an intersection or a railroad grade crossing, the PASSER MUST NOT drive left of the center of the roadway to PASS, UNLESS on a one-way roadway.
- **PASS-PROC-01** (action; faithfulness): C5/C6 give shoulder check and signal "if another vehicle may be affected"; gold also requires to "speed up to pass" and always signal.
  - gold: WHEN going to pass on an open highway, the PASSER MUST signal the plan to pass, look over the shoulder to check blind spots, move into the lane used for passing, speed up to pass the vehicle, then signal and return to the original lane.
  - C5 (PASS-PROC-01): WHEN preparing to change lanes to PASS, the PASSER MUST check traffic ahead and behind in the mirrors and look over the shoulder toward the lane change to check the blind spot.
  - C6 (PASS-PROC-02): WHEN moving from a direct course to make or finish a PASS, the PASSER MUST make the movement only with reasonable safety and give an appropriate signal if another vehicle may be affected.
- **PASS-PROC-02** (condition; conditions and exceptions): C25 applies only "WHEN overtaking on the right"; gold applies to any pass.
  - gold: WHEN passing, the PASSER MUST NOT drive off the paved or main-traveled part of the road to pass.
  - C25 (PASS-SIDE-06): WHEN overtaking on the right, the DRIVER of a motor vehicle MUST NOT drive off the paved or main-traveled portion of the roadway to PASS.
- **PASS-SIDE-01** (condition; conditions and exceptions): Candidates add right-pass cases like "business or residence district" and "divided into two roadways" beyond gold's listed cases.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C1 (PASS-GEN-01): WHEN overtaking a vehicle proceeding in the same direction, the PASSER MUST PASS to its left at a safe distance without interfering with its safe operation, UNLESS passing on the right is permitted or required.
  - C20 (PASS-SIDE-01): WHEN the vehicle ahead is making or about to make a left turn AND the maneuver can be made safely without driving off the paved or main-traveled portion of the roadway, the PASSER MAY PASS on the right.
  - C21 (PASS-SIDE-02): WHEN in a business or residence district AND the unobstructed pavement is wide enough for two or more lines of moving vehicles in the direction of travel AND passing can be done safely on the paved or main-traveled portion, the PASSER MAY PASS on the right.
  - C22 (PASS-SIDE-03): WHEN outside a business or residence district AND the unobstructed roadway is wide enough and clearly marked for two or more lines of moving traffic in the direction of travel AND passing can be done safely on the paved or main-traveled portion, the PASSER MAY PASS on the right.
  - C23 (PASS-SIDE-04): WHEN on a one-way street AND passing can be done safely without driving off the paved or main-traveled portion of the roadway, the PASSER MAY PASS on the right.
  - C24 (PASS-SIDE-05): WHEN on a highway divided into two roadways with traffic restricted to one direction on each AND passing can be done safely without driving off the paved or main-traveled portion, the PASSER MAY PASS on the right.
  - C31 (PASS-USER-06): WHEN overtaking a streetcar, interurban electric car or light rail vehicle proceeding in the same direction, the PASSER MUST NOT PASS on its left, UNLESS directed to do so by a traffic officer OR on a one-way street OR the tracks are so close to the right side of the roadway that passing on the right is impracticable.
- **PASS-USER-04** (condition; scope): C33 covers only "streetcar or interurban electric car"; gold also covers a stopped "bus".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C32 (PASS-USER-07): WHEN overtaking an interurban electric car or streetcar stopped or about to stop to receive or discharge passengers, the DRIVER MUST stop to its rear and remain stopped until all passengers have boarded or reached a place of safety, UNLESS a SAFETY ZONE is established OR traffic is controlled there by an officer or traffic signal.
  - C33 (PASS-USER-08): WHEN overtaking a streetcar or interurban electric car stopped for passengers at a SAFETY ZONE or where traffic is controlled by an officer or signal AND the officer or signal permits movement, the DRIVER MAY proceed past it with due caution for pedestrians at no more than 10 miles per hour.
- **PASS-USER-08** (exception; conditions and exceptions): C28 adds "UNLESS traffic or roadway conditions prevent three feet" with slowing; gold says "not pass until three feet of clearance can be given".
  - gold: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.
  - C28 (PASS-USER-03): WHEN overtaking a CYCLIST proceeding in the same direction AND unable to move into another lane to PASS, the DRIVER of a motor vehicle MUST leave at least three feet between any part of the motor vehicle and any part of the bicycle or its operator, UNLESS traffic or roadway conditions prevent three feet of clearance AND the driver slows to a reasonable and prudent speed AND the PASS will not endanger the safety of the CYCLIST.
- **PASS-USER-20** (condition; conditions and exceptions): C30 applies only "WHEN overtaking a school bus"; gold applies to a bus "ahead or approaching" from either direction.
  - gold: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
  - C30 (PASS-USER-05): WHEN overtaking a school bus stopped to load or unload schoolchildren with its red signal lights flashing, the DRIVER MUST stop before reaching the bus and remain stopped until the red lights cease flashing.
- **PASS-BEING-01** (exception; conditions and exceptions): C39 adds "UNLESS passing on the right is permitted"; gold says "MUST allow the vehicle to pass and maintain speed" without exception.
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST allow the vehicle to pass and maintain speed.
  - C39 (PASS-BEING-02): WHEN another vehicle is overtaking, the DRIVER being overtaken MUST NOT increase speed until completely passed by the overtaking vehicle, UNLESS passing on the right is permitted.
- **PASS-BEING-04** (condition; conditions and exceptions): C38 triggers on "audible signal or a momentary flash of headlights"; gold on a driver "close behind" who "wishes to drive faster".
  - gold: WHEN another DRIVER is close behind the DRIVER's vehicle AND that other DRIVER wishes to drive faster, the DRIVER MUST move to the right.
  - C38 (PASS-BEING-01): WHEN the overtaking driver gives an audible signal or a momentary flash of headlights, the DRIVER being overtaken MUST safely move to the right-hand side of the highway in favor of the overtaking vehicle, UNLESS passing on the right is permitted.

## Conflicting extracted rules (0)


## Missing gold rules (28)

- PASS-GEN-01: WHEN approaching an oncoming vehicle or BICYCLIST OR a hill, curve, INTERSECTION, or road obstruction, the PASSER MUST judge whether there is enough space to pass.
- PASS-GEN-02: WHEN planning to pass on a road with a hill or curve ahead, the PASSER SHOULD NOT pass, UNLESS the hill or curve is at least one-third of a mile ahead.
- PASS-GEN-03: WHEN about to pass, the PASSER MUST look ahead for road conditions that may cause other vehicles to move into the PASSER's lane.
- PASS-GEN-05: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-SIDE-02: WHEN the DRIVER ahead is signaling a left turn, the PASSER MUST NOT pass on the left.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-07: WHEN passing a BICYCLIST in the travel lane by changing to another lane, the PASSER MUST pass safely, then return to the original lane.
- PASS-USER-09: WHEN passing a BICYCLIST, the PASSER MUST give the BICYCLIST enough space so the BICYCLIST is not forced into parked vehicles or open vehicle doors.
- PASS-USER-10: WHEN approaching or passing a BICYCLIST on a two-lane road, the DRIVER SHOULD be careful.
- PASS-USER-11: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
- PASS-USER-12: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-15: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
- PASS-USER-16: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
- PASS-USER-17: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
- PASS-USER-18: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-02: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-06: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
- PASS-BEING-07: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.
- PASS-BEING-10: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.

## Duplicates (1)

- C13 (PASS-LOC-04): WHEN the view is obstructed while approaching within 100 feet of a railroad grade crossing, the PASSER MUST NOT drive left of the center of the roadway to PASS, UNLESS on a one-way roadway. — narrower repeat of C12's railroad grade crossing restriction

## Out of scope (0)

None.

## Extra (no gold equivalent) (9)

- C2 (PASS-GEN-02): WHEN on a two-lane highway, the PASSER MUST NOT drive left of the center to PASS, UNLESS the left side is clearly visible AND it is free of oncoming traffic for sufficient distance to complete the PASS without interfering with the safe operation of an approaching vehicle.
- C3 (PASS-GEN-03): WHEN making a PASS, the PASSER MUST NOT exceed the applicable speed limit to complete the PASS.
- C4 (PASS-GEN-04): WHEN another vehicle is traveling at less than 20 miles per hour on a grade outside a business or residence district, the DRIVER of a motor vehicle MUST NOT attempt to PASS it, UNLESS the overtaking speed permits the PASS to be completed within a total distance of one-quarter mile.
- C8 (PASS-PROC-04): WHEN returning to the original lane ahead of a vehicle after a PASS, the PASSER MUST wait until both headlights of the passed vehicle are visible in the inside rearview mirror before moving back.
- C9 (PASS-PROC-05): WHEN judging the available space for a PASS, the PASSER MUST NOT count on another driver to slow down or move over to allow the PASS.
- C27 (PASS-USER-02): WHEN overtaking a CYCLIST in the same direction in the same traffic lane AND another lane is available AND a lane change is practicable and not prohibited by law, the DRIVER of a motor vehicle MUST change into another available lane with due regard for safety and traffic conditions.
- C35 (PASS-USER-10): WHEN traveling between rows of stopped or moving vehicles AND the maneuver can be made safely and lawfully, the DRIVER of a motorcycle MAY engage in LANE SPLITTING.
- C37 (PASS-USER-12): WHEN passing a horse-drawn vehicle or ridden animal, the DRIVER MUST exercise proper control of the vehicle and reduce speed or stop as appears necessary or as signaled or otherwise requested by the person in charge of the animal.
- C41 (PASS-BEING-04): WHEN a motorcyclist is LANE SPLITTING, the DRIVER MUST NOT intentionally block or impede the motorcyclist in a manner that could cause harm.

## Covered gold rules (12)

- PASS-GEN-04 ← C7
- PASS-MARK-03 ← C17
- PASS-MARK-04 ← C19
- PASS-LOC-03 ← C14
- PASS-LOC-04 ← C29
- PASS-LOC-06 ← C18
- PASS-LOC-07 ← C15
- PASS-USER-03 ← C36
- PASS-USER-05 ← C31
- PASS-USER-06 ← C34
- PASS-USER-19 ← C26
- PASS-BEING-03 ← C40

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| CYCLIST | BICYCLIST |
| SAFETY ZONE | SAFETY ZONE |
| LANE SPLITTING | (no gold equivalent) |
