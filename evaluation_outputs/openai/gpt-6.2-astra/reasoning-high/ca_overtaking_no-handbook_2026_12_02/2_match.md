# Semantic match: ca_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 22 covered, 14 partial, 16 missing |
| Extracted rules (60) | 33 match, 0 conflict, 2 duplicate, 0 out of scope, 25 extra |

## Partial gold rules (14)

- **PASS-GEN-05** (condition; conditions and exceptions): C23 applies only "when choosing a lane to PASS on the left"; gold applies to any pass on a multilane road.
  - gold: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
  - C23 (PASS-LANE-01): WHEN choosing a lane to PASS on the left on a multilane road, the DRIVER MUST use an available lawful passing lane to the left.
- **PASS-MARK-02** (exception; conditions and exceptions): C20 excepts only "officer or temporary traffic control"; gold adds HOV entrance and left-turn exceptions and bans any crossing.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C20 (PASS-MARK-05): WHEN two solid yellow lines separate the vehicle from opposing traffic, the DRIVER MUST NOT drive left of the lines to PASS, UNLESS an authorized officer or temporary traffic control directs traffic onto that side.
- **PASS-LOC-01** (condition; conditions and exceptions): C10 bans only "drive on the left side of the ROADWAY" on a two-way roadway; gold bans any pass near a blind hill or curve.
  - gold: WHEN approaching a hill or curve AND the PASSER cannot see if other traffic is approaching, the PASSER MUST NOT pass.
  - C10 (PASS-LOC-01): WHEN approaching or on a crest or curve on a two-way ROADWAY AND the view is obstructed enough to create a hazard if a vehicle approaches from the other direction, the DRIVER MUST NOT drive on the left side of the ROADWAY to PASS.
- **PASS-PROC-02** (condition; conditions and exceptions): C31 applies only "when moving to the right to PASS"; gold applies to every pass.
  - gold: WHEN passing, the PASSER MUST NOT drive off the paved or main-traveled part of the road to pass.
  - C31 (PASS-SIDE-02): WHEN moving to the right to PASS, the MOTORIST MUST NOT drive off the paved or main-traveled portion of the ROADWAY to get by.
- **PASS-USER-04** (strength; strength): C53 says "MAY PASS ... at no more than 10 miles per hour"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C53 (PASS-TRANS-03): WHEN a streetcar, trolley, or bus is stopped at a SAFETY ZONE or at an intersection controlled by an officer or traffic signal AND the traffic control permits proceeding, the DRIVER MAY PASS without stopping at no more than 10 miles per hour and with due caution for pedestrians.
- **PASS-USER-08** (exception; conditions and exceptions): C40 adds "UNLESS traffic or roadway conditions prevent compliance" with slowing; gold says "not pass until three feet of clearance can be given".
  - gold: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.
  - C40 (PASS-BIKE-03): WHEN overtaking a CYCLIST traveling in the same direction on a highway, the MOTORIST MUST NOT PASS with less than 3 feet between any part of the motor vehicle and any part of the bicycle or its rider, UNLESS traffic or roadway conditions prevent compliance AND the MOTORIST slows to a reasonable and prudent speed AND passing will not endanger the rider.
- **PASS-USER-14** (actor; scope): C36 puts the keep-right duty on any slower "DRIVER"; gold states it specifically for the "BICYCLIST".
  - gold: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
  - C36 (PASS-BEING-04): WHEN traveling slower than the normal speed of traffic moving in the same direction at that time, the DRIVER MUST use the right-hand traffic lane or drive as close as practicable to the right-hand edge or curb, UNLESS overtaking and passing a vehicle traveling in the same direction OR preparing for a left turn at an intersection or into a private road or driveway.
  - C41 (PASS-BIKE-04): WHEN traveling slower than normal traffic AND overtaking another bicycle or vehicle traveling in the same direction, the CYCLIST MAY move out from the right-hand edge or leave a bicycle lane to PASS when the movement can be made with reasonable safety and after signaling if another vehicle may be affected.
- **PASS-USER-15** (condition; conditions and exceptions): C58 covers only a "stationary vehicle displaying hazard lights ... beside the highway"; gold covers any vehicle with emergency flashers ahead.
  - gold: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
  - C58 (PASS-SPEC-02): WHEN approaching a stationary emergency vehicle displaying emergency lights, a tow truck or marked transportation department vehicle displaying flashing amber lights, or another stationary vehicle displaying hazard lights or another warning device beside the highway, the DRIVER MUST approach with due caution and before passing change to an available lane not immediately adjacent to the stopped vehicle if practicable and lawful, otherwise slow to a reasonable and prudent speed safe for the conditions, UNLESS a peace officer directs otherwise OR a protective physical barrier separates the stopped vehicle from the highway.
- **PASS-USER-16** (exception; conditions and exceptions): C58 adds "UNLESS a peace officer directs otherwise OR a protective physical barrier"; gold simply says "MUST move over and slow down".
  - gold: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
  - C58 (PASS-SPEC-02): WHEN approaching a stationary emergency vehicle displaying emergency lights, a tow truck or marked transportation department vehicle displaying flashing amber lights, or another stationary vehicle displaying hazard lights or another warning device beside the highway, the DRIVER MUST approach with due caution and before passing change to an available lane not immediately adjacent to the stopped vehicle if practicable and lawful, otherwise slow to a reasonable and prudent speed safe for the conditions, UNLESS a peace officer directs otherwise OR a protective physical barrier separates the stopped vehicle from the highway.
- **PASS-USER-18** (condition; conditions and exceptions): C54 applies only "when passing a stopped transit vehicle beside a SAFETY ZONE"; gold applies when approaching or passing any safety zone.
  - gold: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
  - C54 (PASS-TRANS-04): WHEN passing a stopped transit vehicle beside a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- **PASS-USER-20** (condition; conditions and exceptions): C56 applies only "when overtaking a school bus"; gold also covers a bus "approaching" from the other direction.
  - gold: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
  - C56 (PASS-BUS-02): WHEN overtaking a school bus stopped to load or unload schoolchildren and displaying its flashing red-light signal, the DRIVER MUST stop before reaching the bus and remain stopped until the red-light signal and the stop arm if equipped cease operating.
- **PASS-BEING-02** (condition; conditions and exceptions): C37 requires "five or more vehicles" and passing unsafe; gold requires merging into a TURNOUT whenever slower with cars behind.
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C37 (PASS-BEING-05): WHEN on a two-lane highway AND passing is unsafe because of opposing traffic or other conditions AND the vehicle is traveling below the normal speed of traffic in its direction AND five or more vehicles are lined up behind it, the DRIVER MUST turn off at the nearest signed turnout or wherever sufficient area for a safe turnout exists to let the following vehicles proceed.
- **PASS-BEING-04** (condition; conditions and exceptions): C33 triggers on "an audible signal or a momentary flash of headlights"; gold triggers when a driver close behind wishes to drive faster.
  - gold: WHEN another DRIVER is close behind the DRIVER's vehicle AND that other DRIVER wishes to drive faster, the DRIVER MUST move to the right.
  - C33 (PASS-BEING-01): WHEN an overtaking vehicle gives an audible signal or a momentary flash of headlights, the DRIVER MUST safely move to the right-hand side of the highway in favor of the overtaking vehicle, UNLESS passing on the right is permitted.
- **PASS-BEING-10** (exception; conditions and exceptions): C35 excepts "moving right or taking other action is required for safety or by law"; gold excepts a passing motorcycle.
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C35 (PASS-BEING-03): WHEN another vehicle is passing or signals an intention to PASS, the DRIVER MUST allow it to PASS and maintain lane position and speed, UNLESS moving right or taking other action is required for safety or by law.

## Conflicting extracted rules (0)


## Missing gold rules (16)

- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-07: WHEN passing a BICYCLIST in the travel lane by changing to another lane, the PASSER MUST pass safely, then return to the original lane.
- PASS-USER-09: WHEN passing a BICYCLIST, the PASSER MUST give the BICYCLIST enough space so the BICYCLIST is not forced into parked vehicles or open vehicle doors.
- PASS-USER-10: WHEN approaching or passing a BICYCLIST on a two-lane road, the DRIVER SHOULD be careful.
- PASS-USER-11: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
- PASS-USER-12: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-06: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
- PASS-BEING-07: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (2)

- C14 (PASS-LOC-05): WHEN approaching from the rear a vehicle stopped at a marked CROSSWALK or at an unmarked CROSSWALK at an intersection to permit a pedestrian to cross, the DRIVER MUST NOT PASS the stopped vehicle. — narrower restatement of C15
- C34 (PASS-BEING-02): WHEN being overtaken by another vehicle, the DRIVER MUST NOT increase speed until completely passed, UNLESS passing on the right is permitted. — repeats C35's maintain-speed duty when being passed

## Out of scope (0)

None.

## Extra (no gold equivalent) (25)

- C1 (PASS-GEN-01): WHEN overtaking another vehicle traveling in the same direction, the DRIVER MUST PASS on the left at a safe distance without interfering with the safe operation of the overtaken vehicle, UNLESS a different passing rule applies to the maneuver.
- C2 (PASS-GEN-02): WHEN considering crossing the center of a two-lane highway to PASS, the DRIVER MUST NOT drive left of center, UNLESS the left side is clearly visible AND it is free of oncoming traffic far enough ahead to complete the maneuver without interfering with the safe operation of an approaching vehicle.
- C3 (PASS-GEN-03): WHEN accelerating to PASS, the DRIVER MUST NOT exceed the applicable speed limit or drive faster than is reasonable or prudent for conditions.
- C5 (PASS-PROC-02): WHEN planning to use the opposing lane to PASS at 50 to 55 miles per hour, the DRIVER SHOULD allow a gap of at least 10 to 12 seconds in oncoming traffic.
- C7 (PASS-PROC-04): WHEN planning to PASS, the DRIVER MUST NOT count on having time to PASS several vehicles at once or on another driver making room for the return to the lane.
- C11 (PASS-LOC-02): WHEN approaching within 100 feet of a bridge, viaduct, or tunnel on a two-way ROADWAY AND the view is obstructed, the DRIVER MUST NOT drive on the left side of the ROADWAY to PASS.
- C12 (PASS-LOC-03): WHEN approaching within 100 feet of or traversing an intersection or railroad grade crossing on a two-way ROADWAY, the DRIVER MUST NOT drive on the left side of the ROADWAY to PASS.
- C21 (PASS-MARK-06): WHEN two sets of double solid yellow lines spaced 2 feet or more apart form a barrier, the DRIVER MUST NOT drive on or across the barrier to PASS.
- C24 (PASS-LANE-02): WHEN a keep-right-except-to-pass sign applies AND the vehicle has finished passing, the DRIVER MUST keep right once a safe return is possible.
- C25 (PASS-LANE-03): WHEN on a two-way three-lane highway with a shared middle lane open to passing AND the ROADWAY is clearly visible AND the middle lane is clear of traffic for a safe distance, the DRIVER MAY ONLY use the shared middle lane to PASS.
- C27 (PASS-LANE-05): WHEN a bicycle lane runs alongside a vehicle ahead, the MOTORIST MUST NOT drive in the bicycle lane to PASS.
- C28 (PASS-LANE-06): WHEN overtaking another vehicle on a multilane highway subject to heavy-vehicle lane restrictions, the DRIVER of a RESTRICTED HEAVY VEHICLE MUST use only a designated lane, the right-hand traffic lane, or the lane immediately to its left as permitted by the lane restrictions.
- C29 (PASS-LANE-07): WHEN a lane is reserved by signs for specified vehicles during the time of travel AND the vehicle is not authorized to use the lane, the DRIVER MUST NOT use the reserved lane even briefly to PASS.
- C39 (PASS-BIKE-02): WHEN overtaking a CYCLIST traveling in the same direction AND another same-direction traffic lane is available, the MOTORIST MUST change lanes into an available lane with due regard for safety and traffic conditions to PASS, UNLESS the lane change is impracticable or prohibited by law.
- C43 (PASS-MOTO-02): WHEN rows of vehicles are stopped or moving AND there is room to proceed safely and lawfully between them, the MOTORCYCLIST MAY PASS by LANE SPLITTING.
- C44 (PASS-MOTO-03): WHEN a MOTORCYCLIST is overtaking by LANE SPLITTING, the DRIVER MUST NOT intentionally block or impede the MOTORCYCLIST in a way that could cause harm, including by opening a vehicle door.
- C45 (PASS-MOTO-04): WHEN in the far-left lane AND a MOTORCYCLIST is approaching between lanes, the DRIVER SHOULD move toward the left of the lane to give the MOTORCYCLIST ample room to PASS.
- C46 (PASS-MOTO-05): WHEN preparing to PASS a vehicle by going into the lane on its left, the MOTORCYCLIST MUST start from the left portion of the lane at a safe following distance, signal, check mirrors and look back, then move out when safe and ride past without crowding the vehicle or lingering in its BLIND SPOT.
- C47 (PASS-MOTO-06): WHEN another vehicle is passing the motorcycle from behind in an adjacent lane, the MOTORCYCLIST MUST ride in the center portion of the lane rather than moving toward the passing vehicle or to the far edge to invite it into the lane.
- C49 (PASS-LARGE-02): WHEN moving back in front of a large truck or bus after passing, the DRIVER MUST NOT cut in closely or move back before the front of the large vehicle is visible in the inside rearview mirror.
- C50 (PASS-LARGE-03): WHEN a large truck ahead is signaling a right turn and has swung left to make it, the DRIVER MUST NOT try to PASS between the truck and the right curb.
- C52 (PASS-TRANS-02): WHEN coming up behind a streetcar or passenger bus stopped to receive or discharge passengers who board or alight in the ROADWAY, the DRIVER MUST stop behind the nearest running board or door and remain stopped until all boarding passengers are aboard and all alighting passengers have reached a place of safety, UNLESS there is a SAFETY ZONE OR the stop is at an intersection where an officer or traffic signal controls traffic.
- C55 (PASS-BUS-01): WHEN approaching a school bus ahead displaying flashing yellow lights, the DRIVER SHOULD slow down and prepare to stop rather than hurry past.
- C59 (PASS-SPEC-03): WHEN overtaking a waste service vehicle stopped on the side of the road displaying flashing amber warning lights, the DRIVER MUST PASS at a safe distance without interfering with the safe operation of the waste service vehicle, having due regard for traffic and roadway conditions.
- C60 (PASS-SPEC-04): WHEN approaching from behind to PASS a horse-drawn vehicle, ridden animal, or livestock, the DRIVER MUST keep the vehicle under proper control and slow down or stop as necessary or as signaled or requested by the person riding, driving, or in charge of the animals.

## Covered gold rules (22)

- PASS-GEN-01 ← C4
- PASS-GEN-02 ← C6
- PASS-GEN-03 ← C4
- PASS-GEN-04 ← C4
- PASS-MARK-01 ← C18, C19
- PASS-MARK-03 ← C17
- PASS-MARK-04 ← C22
- PASS-LOC-02 ← C13
- PASS-LOC-03 ← C13
- PASS-LOC-04 ← C15
- PASS-LOC-06 ← C26
- PASS-LOC-07 ← C16
- PASS-PROC-01 ← C8, C9
- PASS-SIDE-01 ← C30, C51
- PASS-SIDE-02 ← C32
- PASS-USER-03 ← C48
- PASS-USER-05 ← C51
- PASS-USER-06 ← C42
- PASS-USER-17 ← C57
- PASS-USER-19 ← C38
- PASS-BEING-01 ← C35
- PASS-BEING-03 ← C37

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| MOTORIST | DRIVER |
| CYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| ROADWAY | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| BLIND SPOT | (no gold equivalent) |
| LANE SPLITTING | (no gold equivalent) |
| RESTRICTED HEAVY VEHICLE | (no gold equivalent) |
