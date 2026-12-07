# Semantic match: ca_overtaking_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 13 covered, 13 partial, 26 missing |
| Extracted rules (46) | 29 match, 1 conflict, 0 duplicate, 1 out of scope, 15 extra |

## Partial gold rules (13)

- **PASS-GEN-04** (strength; strength): C6 says "SHOULD NOT start the PASS"; gold says "MUST NOT pass, UNLESS there is enough space to return".
  - gold: WHEN considering a PASS, the PASSER MUST NOT pass, UNLESS there is enough space to return to the PASSER's original lane.
  - C6 (PASS-GEN-06): WHEN there is not enough space ahead to complete the PASS and return to the original lane before meeting oncoming traffic, the PASSER SHOULD NOT start the PASS.
- **PASS-MARK-02** (action; faithfulness): C15 only forbids crossing "to PASS"; gold says "stay to the right of the double solid yellow lines and not pass over them" generally.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C15 (PASS-MARK-01): WHEN DOUBLE SOLID YELLOW LINES separate the DRIVER's lane from opposing traffic, the DRIVER MUST NOT drive to the left of the lines to PASS.
- **PASS-LOC-01** (exception; conditions and exceptions): C9 adds "UNLESS on a ONE-WAY ROADWAY"; gold has no exception to "MUST NOT pass" near a hill or curve.
  - gold: WHEN approaching a hill or curve AND the PASSER cannot see if other traffic is approaching, the PASSER MUST NOT pass.
  - C9 (PASS-LOC-01): WHEN approaching the crest of a grade OR on a curve in the HIGHWAY where the DRIVER's view is obstructed within such distance as to create a hazard if another vehicle approached from the opposite direction, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a ONE-WAY ROADWAY.
- **PASS-LOC-02** (condition; conditions and exceptions): C10 limits bridges/tunnels to "when the view is obstructed" and omits "other hazardous area"; gold forbids passing within 100 feet regardless.
  - gold: WHEN within 100 feet of an INTERSECTION, bridge, tunnel, railroad crossing, or other hazardous area, the PASSER MUST NOT pass.
  - C10 (PASS-LOC-02): WHEN the view is obstructed while approaching within 100 feet of any bridge, viaduct, or tunnel, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a ONE-WAY ROADWAY.
  - C11 (PASS-LOC-03): WHEN approaching within 100 feet of OR traversing any RAILROAD GRADE CROSSING, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a ONE-WAY ROADWAY.
  - C12 (PASS-LOC-04): WHEN approaching within 100 feet of OR traversing any INTERSECTION, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a ONE-WAY ROADWAY.
- **PASS-LOC-03** (condition; conditions and exceptions): C12 covers INTERSECTIONS (crossroads) only; gold also says "at crossroads or driveways".
  - gold: WHEN at crossroads or driveways, the PASSER MUST NOT pass.
  - C12 (PASS-LOC-04): WHEN approaching within 100 feet of OR traversing any INTERSECTION, the DRIVER MUST NOT drive to the left side of the ROADWAY, UNLESS on a ONE-WAY ROADWAY.
- **PASS-PROC-01** (action; faithfulness): C3 only requires "giving an appropriate signal"; gold also requires "look over the shoulder" and "speed up to pass".
  - gold: WHEN going to pass on an open highway, the PASSER MUST signal the plan to pass, look over the shoulder to check blind spots, move into the lane used for passing, speed up to pass the vehicle, then signal and return to the original lane.
  - C3 (PASS-GEN-03): WHEN moving the vehicle left or right on the ROADWAY to begin or end a PASS, the PASSER MUST make the movement only when it can be made with reasonable safety and only after giving an appropriate signal if any other vehicle may be affected by the movement.
- **PASS-PROC-02** (condition; conditions and exceptions): C24 applies only "WHEN passing on the right"; gold forbids driving off the paved road for any pass.
  - gold: WHEN passing, the PASSER MUST NOT drive off the paved or main-traveled part of the road to pass.
  - C24 (PASS-SIDE-02): WHEN passing on the right, the PASSER MUST NOT PASS unless conditions permit doing so in safety, and never by driving off the paved or main-traveled portion of the ROADWAY, including onto the shoulder.
- **PASS-SIDE-01** (condition; conditions and exceptions): C23 omits gold's case "overtaking a LIGHT RAIL VEHICLE" among the situations allowing passing on the right.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C23 (PASS-SIDE-01): WHEN the OVERTAKEN VEHICLE is making or about to make a left turn OR on a HIGHWAY in a BUSINESS DISTRICT or RESIDENCE DISTRICT with unobstructed width for two or more lines of moving vehicles in the PASSER's direction OR on a HIGHWAY outside a BUSINESS DISTRICT or RESIDENCE DISTRICT with unobstructed width for two or more lines of moving vehicles in each direction OR on a ONE-WAY ROADWAY with unobstructed width for two or more lines of moving vehicles, the PASSER MAY ONLY PASS on the right.
- **PASS-USER-08** (exception; conditions and exceptions): C27 adds "UNLESS traffic or ROADWAY conditions prevent a three-foot clearance"; gold says "not pass until three feet of clearance can be given".
  - gold: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.
  - C27 (PASS-USER-02): WHEN passing a BICYCLE proceeding in the same direction, the DRIVER of a motor vehicle MUST NOT pass at a distance of less than three feet between any part of the motor vehicle and any part of the BICYCLE or the CYCLIST, UNLESS traffic or ROADWAY conditions prevent a three-foot clearance AND the DRIVER slows to a reasonable and prudent speed and passes only when doing so would not endanger the safety of the CYCLIST.
- **PASS-USER-16** (action; faithfulness): C36 requires changing lanes with "due caution" and slowing only when not moving over; gold says "MUST move over and slow down".
  - gold: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
  - C36 (PASS-USER-11): WHEN approaching a stationary AUTHORIZED EMERGENCY VEHICLE displaying emergency lights, OR a stationary tow truck or marked Caltrans vehicle displaying flashing amber warning lights, AND about to pass it in the lane immediately adjacent to it, the DRIVER MUST approach with due caution and change into an available lane not immediately adjacent to the stationary vehicle, with due regard for safety and traffic conditions, UNLESS the lane change would be unsafe or impracticable OR is prohibited by law OR a peace officer directs otherwise.
  - C37 (PASS-USER-12): WHEN passing a stationary AUTHORIZED EMERGENCY VEHICLE displaying emergency lights, OR a stationary tow truck or marked Caltrans vehicle displaying flashing amber warning lights, in the lane immediately adjacent to it because a lane change would be unsafe or impracticable, the DRIVER MUST slow to a reasonable and prudent speed that is safe for existing weather, road, and vehicular or pedestrian traffic conditions, UNLESS a peace officer directs otherwise.
- **PASS-USER-21** (action; faithfulness): C39 forbids cutting in "before there is enough room"; gold forbids moving in front "then suddenly slow down or stop, or change lanes" to exit.
  - gold: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
  - C39 (PASS-USER-14): WHEN returning to the lane in front of a large truck after passing it, the PASSER MUST NOT cut in front of the truck before there is enough room, such as before the front of the truck is visible in the rearview mirror.
- **PASS-BEING-01** (action; faithfulness): C43 says "MUST NOT increase speed"; gold says "allow the vehicle to pass and maintain speed".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST allow the vehicle to pass and maintain speed.
  - C43 (PASS-BEING-01): WHEN being passed by another vehicle, the OVERTAKEN DRIVER MUST NOT increase speed until completely passed by the PASSER.
- **PASS-BEING-04** (condition; conditions and exceptions): C44 applies when overtaker "gives an audible signal"; gold applies when another driver is "close behind" and "wishes to drive faster".
  - gold: WHEN another DRIVER is close behind the DRIVER's vehicle AND that other DRIVER wishes to drive faster, the DRIVER MUST move to the right.
  - C44 (PASS-BEING-02): WHEN the driver of an overtaking vehicle gives an audible signal, the OVERTAKEN DRIVER MUST safely move to the right-hand side of the HIGHWAY in favor of the overtaking vehicle, UNLESS passing on the right is permitted.

## Conflicting extracted rules (1)

- **C28 (PASS-USER-03): WHEN traffic or ROADWAY conditions prevent passing a BICYCLE with a clearance of at least three feet, the DRIVER of a motor vehicle MAY ONLY pass after slowing to a speed that is reasonable and prudent and when doing so would not endanger the safety of the CYCLIST, taking into account the size and speed of the motor vehicle and BICYCLE, traffic conditions, weather, visibility, and surface and width of the HIGHWAY.** (action; faithfulness): C28 "MAY ONLY pass after slowing" with under three feet; gold says "not pass until three feet of clearance can be given".
  - gold PASS-USER-08: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.

## Missing gold rules (26)

- PASS-GEN-01: WHEN approaching an oncoming vehicle or BICYCLIST OR a hill, curve, INTERSECTION, or road obstruction, the PASSER MUST judge whether there is enough space to pass.
- PASS-GEN-02: WHEN planning to pass on a road with a hill or curve ahead, the PASSER SHOULD NOT pass, UNLESS the hill or curve is at least one-third of a mile ahead.
- PASS-GEN-05: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-SIDE-02: WHEN the DRIVER ahead is signaling a left turn, the PASSER MUST NOT pass on the left.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-04: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
- PASS-USER-07: WHEN passing a BICYCLIST in the travel lane by changing to another lane, the PASSER MUST pass safely, then return to the original lane.
- PASS-USER-09: WHEN passing a BICYCLIST, the PASSER MUST give the BICYCLIST enough space so the BICYCLIST is not forced into parked vehicles or open vehicle doors.
- PASS-USER-10: WHEN approaching or passing a BICYCLIST on a two-lane road, the DRIVER SHOULD be careful.
- PASS-USER-11: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
- PASS-USER-12: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-15: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
- PASS-USER-17: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
- PASS-USER-18: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-02: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-06: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
- PASS-BEING-07: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.
- PASS-BEING-10: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.

## Duplicates (0)

None.

## Out of scope (1)

- C45 (PASS-BEING-03): WHEN driving at a speed less than the normal speed of traffic moving in the same direction, the DRIVER MUST drive in the right-hand lane for traffic or as close as practicable to the right-hand edge or curb, UNLESS passing another vehicle proceeding in the same direction OR preparing for a left turn. — slower traffic keeping right is out of scope per scope notes

## Extra (no gold equivalent) (15)

- C1 (PASS-GEN-01): WHEN overtaking a vehicle proceeding in the same direction, the PASSER MUST pass to the left of the OVERTAKEN VEHICLE at a safe distance and not drive back to the right side of the ROADWAY until safely clear of the OVERTAKEN VEHICLE, UNLESS passing on the right is permitted.
- C2 (PASS-GEN-02): WHEN on a TWO-LANE HIGHWAY, the DRIVER MUST NOT drive to the left of the center of the ROADWAY to PASS another vehicle, UNLESS the left side is clearly visible and free of oncoming traffic for a sufficient distance ahead to permit the PASS to be completed without interfering with the safe operation of any vehicle approaching from the opposite direction or of any OVERTAKEN VEHICLE.
- C5 (PASS-GEN-05): WHEN on a TWO-LANE HIGHWAY, the DRIVER SHOULD NOT PASS other vehicles, including MOTORCYCLES and BICYCLES.
- C7 (PASS-GEN-07): WHEN there is oncoming traffic on a TWO-LANE HIGHWAY, the PASSER SHOULD NOT count on having enough time to PASS several vehicles at once.
- C8 (PASS-GEN-08): WHEN about to return to the original lane after a PASS, the PASSER SHOULD make sure the PASSER is not dangerously close to the OVERTAKEN VEHICLE, for example by waiting until both headlights of the OVERTAKEN VEHICLE are visible in the inside rearview mirror.
- C14 (PASS-LOC-06): WHEN on a HIGHWAY with three lanes for two-way traffic whose center lane is not allocated exclusively to traffic in the DRIVER's direction, the DRIVER MAY ONLY drive in the center lane to PASS another vehicle where the ROADWAY ahead is clearly visible and the center lane is clear of traffic within a safe distance, or when preparing for a left turn.
- C19 (PASS-MARK-05): WHEN two sets of DOUBLE SOLID YELLOW LINES spaced two or more feet apart separate the ROADWAY, the DRIVER MUST NOT drive on or over them, including to PASS.
- C22 (PASS-MARK-08): WHEN a BICYCLE LANE is next to the DRIVER's lane, the DRIVER of a motor vehicle MUST NOT drive in the BICYCLE LANE to PASS.
- C25 (PASS-SIDE-03): WHEN there is a BICYCLE LANE or paved shoulder to the right of slower or stopped traffic, the CYCLIST MAY ride past that traffic in the BICYCLE LANE or on the paved shoulder.
- C29 (PASS-USER-04): WHEN passing a BICYCLE proceeding in the same direction AND another lane for traffic in the same direction is available, the DRIVER of a motor vehicle MUST change into the other lane before passing, with due regard for safety and traffic conditions, UNLESS the lane change is impracticable or prohibited by law.
- C32 (PASS-USER-07): WHEN overtaking a STREETCAR stopped or about to stop to receive or discharge passengers, the DRIVER MUST stop to the rear of the nearest running board or door of the STREETCAR and remain stopped until all passengers have boarded or have reached a place of safety, UNLESS a SAFETY ZONE has been established at the stop.
- C33 (PASS-USER-08): WHEN a STREETCAR is stopped to receive or discharge passengers AND a SAFETY ZONE has been established at the stop, the DRIVER MAY pass the STREETCAR without stopping, at a speed not greater than is reasonable and proper and with due caution for the safety of PEDESTRIANS.
- C35 (PASS-USER-10): WHEN approaching or passing a horse-drawn vehicle, a ridden animal, or livestock, the DRIVER MUST exercise proper control of the vehicle and reduce speed or stop as appears necessary, or as signalled or requested by the person in charge of the animal, to avoid frightening the animal and to ensure the safety of the animal and of the persons with it.
- C41 (PASS-USER-16): WHEN riding a two-wheeled MOTORCYCLE among slower or stopped traffic, the MOTORCYCLIST MAY engage in LANE SPLITTING.
- C42 (PASS-USER-17): WHEN a MOTORCYCLIST is passing between lanes of traffic, the DRIVER MUST NOT intentionally block or impede the MOTORCYCLIST in a manner that could cause harm.

## Covered gold rules (13)

- PASS-GEN-03 ← C4
- PASS-MARK-01 ← C16, C18
- PASS-MARK-03 ← C17
- PASS-MARK-04 ← C20
- PASS-LOC-04 ← C30
- PASS-LOC-06 ← C21
- PASS-LOC-07 ← C13
- PASS-USER-03 ← C38
- PASS-USER-05 ← C34
- PASS-USER-06 ← C40
- PASS-USER-19 ← C26
- PASS-USER-20 ← C31
- PASS-BEING-03 ← C46

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| OVERTAKEN VEHICLE | (no gold equivalent) |
| OVERTAKEN DRIVER | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| TWO-LANE HIGHWAY | (no gold equivalent) |
| ONE-WAY ROADWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| RAILROAD GRADE CROSSING | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| SOLID LINE | (no gold equivalent) |
| BROKEN LINE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| BICYCLE LANE | (no gold equivalent) |
| BICYCLE | (no gold equivalent) |
| CYCLIST | BICYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| STREETCAR | LIGHT RAIL VEHICLE |
| SAFETY ZONE | SAFETY ZONE |
| AUTHORIZED EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| SLOW-MOVING VEHICLE | (no gold equivalent) |
| TURNOUT | TURNOUT |
| MOTORCYCLE | (no gold equivalent) |
| MOTORCYCLIST | MOTORCYCLIST |
| LANE SPLITTING | (no gold equivalent) |
