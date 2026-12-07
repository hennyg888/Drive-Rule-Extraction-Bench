# Semantic match: ca_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 15 covered, 12 partial, 25 missing |
| Extracted rules (47) | 28 match, 0 conflict, 0 duplicate, 2 out of scope, 17 extra |

## Partial gold rules (12)

- **PASS-GEN-01** (condition; conditions and exceptions): C6 only covers "check for oncoming traffic"; gold also covers "a hill, curve, INTERSECTION, or road obstruction".
  - gold: WHEN approaching an oncoming vehicle or BICYCLIST OR a hill, curve, INTERSECTION, or road obstruction, the PASSER MUST judge whether there is enough space to pass.
  - C6 (PASS-PROC-01): WHEN preparing to pass another vehicle, the DRIVER MUST check for oncoming traffic and make sure there is enough space to return to the original lane.
- **PASS-MARK-01** (condition; conditions and exceptions): C17 only applies to "a solid-and-broken yellow centerline"; gold applies to any "solid yellow line is on the DRIVER's side".
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C17 (PASS-MARK-04): WHEN a solid-and-broken yellow centerline has its solid line on the DRIVER's side, the DRIVER MUST NOT cross the centerline to pass.
- **PASS-MARK-02** (condition; conditions and exceptions): C15 bars crossing only "to overtake another vehicle"; gold requires to "stay to the right of the double solid yellow lines" generally.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C15 (PASS-MARK-02): WHEN double parallel solid yellow lines separate opposing traffic, the DRIVER MUST NOT drive to the left of the lines to overtake another vehicle.
- **PASS-LOC-01** (condition; scope): C9 limits it to "a two-way ROADWAY" and driving on the left; gold says "MUST NOT pass" on any road.
  - gold: WHEN approaching a hill or curve AND the PASSER cannot see if other traffic is approaching, the PASSER MUST NOT pass.
  - C9 (PASS-LOC-01): WHEN overtaking on a two-way ROADWAY while approaching or upon a hillcrest or curve AND the view is obstructed within a distance that would create a hazard if another vehicle approached from the opposite direction, the DRIVER MUST NOT drive on the left side of the ROADWAY.
- **PASS-SIDE-01** (condition; conditions and exceptions): C22 omits "overtaking a LIGHT RAIL VEHICLE" and adds a grade case "slowed to 20 miles per hour or less".
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C22 (PASS-SIDE-01): WHEN the overtaken vehicle is making or about to make a left turn OR the highway is in a business or residence district with unobstructed pavement wide enough for two or more lines of moving vehicles in the direction of travel OR the highway is outside a business or residence district with unobstructed pavement wide enough and clearly marked for two or more lines of moving traffic in the direction of travel OR the street is one-way OR the highway is divided into two roadways with traffic restricted to one direction on each ROADWAY OR the overtaken vehicle is slowed to 20 miles per hour or less by a grade of sufficient length and steepness, the DRIVER of a motor vehicle MAY ONLY pass on the right when the movement can be made safely without leaving the paved or main-traveled portion of the ROADWAY.
- **PASS-USER-04** (condition; scope): C34 covers only "interurban electric car or streetcar"; gold also covers a stopped "bus".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C34 (PASS-USER-09): WHEN overtaking an interurban electric car or streetcar stopped or about to stop for passengers at an established safety zone OR overtaking one stopped or about to stop for passengers at an intersection controlled by a peace officer or official traffic control signal, the DRIVER MAY proceed past without stopping at no more than 10 miles per hour and with due caution for pedestrian safety.
- **PASS-USER-08** (exception; conditions and exceptions): C27 adds "UNLESS ... clearance impossible AND the DRIVER slows"; gold says "not pass until three feet of clearance can be given".
  - gold: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.
  - C27 (PASS-USER-02): WHEN overtaking or passing a bicycle proceeding in the same direction on a highway, the DRIVER of a motor vehicle MUST keep at least 3 feet between every part of the motor vehicle and every part of the bicycle or its operator, UNLESS traffic or ROADWAY conditions make that clearance impossible AND the DRIVER slows to a reasonable and prudent speed AND the pass does not endanger the BICYCLIST.
- **PASS-USER-15** (condition; conditions and exceptions): C37 applies only to a "stationary vehicle" passed in the adjacent lane; gold applies whenever "emergency flashers are seen ahead".
  - gold: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
  - C37 (PASS-USER-12): WHEN approaching a stationary vehicle displaying emergency lights, flashing warning or hazard lights, or a qualifying warning device AND the DRIVER would pass in the lane immediately adjacent to that vehicle, the DRIVER MUST approach with due caution and move to an available nonadjacent lane when safe, practicable, and permitted, or otherwise slow to a reasonable and prudent speed safe for existing conditions, UNLESS a peace officer directs otherwise OR the stationary vehicle is not adjacent to the highway OR a protective physical barrier separates it from the highway.
- **PASS-USER-16** (exception; conditions and exceptions): C37 says move over "when safe, practicable" "or otherwise slow"; gold says "MUST move over and slow down".
  - gold: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
  - C37 (PASS-USER-12): WHEN approaching a stationary vehicle displaying emergency lights, flashing warning or hazard lights, or a qualifying warning device AND the DRIVER would pass in the lane immediately adjacent to that vehicle, the DRIVER MUST approach with due caution and move to an available nonadjacent lane when safe, practicable, and permitted, or otherwise slow to a reasonable and prudent speed safe for existing conditions, UNLESS a peace officer directs otherwise OR the stationary vehicle is not adjacent to the highway OR a protective physical barrier separates it from the highway.
- **PASS-BEING-02** (condition; conditions and exceptions): C45 requires "five or more vehicles" and passing unsafe; gold applies whenever slower than "cars behind".
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C45 (PASS-BEING-04): WHEN traveling on a two-lane highway at less than the normal flow of traffic at that time and place AND five or more vehicles are lined up behind the vehicle AND passing is unsafe because of opposing traffic or other conditions, the DRIVER of the slower-moving vehicle MUST turn off the ROADWAY at the nearest signed turnout or wherever sufficient area for a safe turnoff exists and let the following vehicles proceed.
- **PASS-BEING-04** (condition; conditions and exceptions): C42 triggers on "hearing the overtaking vehicle's audible signal"; gold triggers when a driver "close behind" "wishes to drive faster".
  - gold: WHEN another DRIVER is close behind the DRIVER's vehicle AND that other DRIVER wishes to drive faster, the DRIVER MUST move to the right.
  - C42 (PASS-BEING-01): WHEN hearing the overtaking vehicle's audible signal OR observing the overtaking vehicle, the DRIVER of the overtaken vehicle MUST safely move to the right-hand side of the highway in favor of the overtaking vehicle, UNLESS passing on the right is permitted OR moving to the right-hand side is unsafe.
- **PASS-BEING-10** (exception; conditions and exceptions): C44's exception is "safety or a legal duty requires"; gold's exception is "the passing vehicle is a motorcycle".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C44 (PASS-BEING-03): WHEN another vehicle is passing OR another vehicle signals that it plans to pass, the DRIVER MUST allow the vehicle to pass and maintain lane position and speed, UNLESS safety or a legal duty requires changing position or speed.

## Conflicting extracted rules (0)


## Missing gold rules (25)

- PASS-GEN-02: WHEN planning to pass on a road with a hill or curve ahead, the PASSER SHOULD NOT pass, UNLESS the hill or curve is at least one-third of a mile ahead.
- PASS-GEN-03: WHEN about to pass, the PASSER MUST look ahead for road conditions that may cause other vehicles to move into the PASSER's lane.
- PASS-GEN-05: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-SIDE-02: WHEN the DRIVER ahead is signaling a left turn, the PASSER MUST NOT pass on the left.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-03: WHEN passing a LARGE VEHICLE, the PASSER MUST move ahead of it after passing and not drive next to it longer than needed.
- PASS-USER-06: WHEN a MOTORCYCLIST is in the same lane as the DRIVER, the DRIVER MUST NOT try to pass the motorcycle in that lane.
- PASS-USER-07: WHEN passing a BICYCLIST in the travel lane by changing to another lane, the PASSER MUST pass safely, then return to the original lane.
- PASS-USER-09: WHEN passing a BICYCLIST, the PASSER MUST give the BICYCLIST enough space so the BICYCLIST is not forced into parked vehicles or open vehicle doors.
- PASS-USER-10: WHEN approaching or passing a BICYCLIST on a two-lane road, the DRIVER SHOULD be careful.
- PASS-USER-11: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
- PASS-USER-12: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-17: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
- PASS-USER-18: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-06: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
- PASS-BEING-07: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (2)

- C32 (PASS-USER-07): WHEN approaching a school bus displaying flashing yellow lights, the DRIVER MUST slow down and prepare to stop. — slowing for a school bus's yellow lights is not about passing
- C47 (PASS-BEING-06): WHEN another road user is passing on the side of the vehicle available to moving traffic, the DRIVER MUST NOT open a door on that side before it is reasonably safe and the door can be opened without interfering with moving traffic. — opening a vehicle door is not overtaking

## Extra (no gold equivalent) (17)

- C1 (PASS-GEN-01): WHEN overtaking another vehicle proceeding in the same direction, the DRIVER MUST pass to its left at a safe distance without interfering with its safe operation, UNLESS passing on the right is permitted by law.
- C2 (PASS-GEN-02): WHEN overtaking a vehicle proceeding in the same direction, the DRIVER MUST NOT drive left of the center of the ROADWAY, UNLESS the left side is clearly visible AND it is free of oncoming traffic for a sufficient distance to complete the pass without interfering with the safe operation of an approaching or overtaken vehicle.
- C3 (PASS-GEN-03): WHEN moving out of a marked lane to pass OR moving back into a marked lane after passing, the DRIVER MUST NOT move from the lane before the movement can be made with reasonable safety.
- C5 (PASS-GEN-05): WHEN overtaking another vehicle, the DRIVER MUST NOT exceed the applicable speed limit or drive faster than is reasonable or prudent for the conditions.
- C19 (PASS-MARK-06): WHEN overtaking on a highway divided by a barrier or a marked or unpaved dividing section at least 2 feet wide, the DRIVER MUST NOT drive over, upon, or across the barrier or dividing section to pass.
- C21 (PASS-MARK-08): WHEN a two-way ROADWAY has three marked lanes AND the middle lane is not reserved by markings or signs for another use AND the ROADWAY is clearly visible AND the middle lane is clear of traffic within a safe distance AND the pass is otherwise lawful, the DRIVER MAY use the middle lane to overtake a vehicle proceeding in the same direction.
- C24 (PASS-LANE-01): WHEN overtaking another vehicle proceeding in the same direction on a highway, the DRIVER of a vehicle subject to the speed restriction in Vehicle Code section 22406 MUST use a lane designated for those vehicles, the right-hand traffic lane, or the lane immediately to its left, as permitted by law and applicable signs.
- C25 (PASS-LANE-02): WHEN driving more slowly than the normal speed of traffic moving in the same direction at that time and place AND overtaking and passing another vehicle proceeding in the same direction, the DRIVER MAY leave the right-hand traffic lane or the right-hand edge position to make a lawful pass.
- C26 (PASS-USER-01): WHEN overtaking or passing a bicycle proceeding in the same direction and in the same lane of travel, the DRIVER of a motor vehicle MUST change into another available lane before passing, with due regard for safety and traffic conditions, UNLESS the lane change is not practicable OR the lane change is prohibited by law.
- C29 (PASS-USER-04): WHEN overtaking a bicycle or vehicle proceeding in the same direction AND the movement can be made with reasonable safety, the BICYCLIST MAY move away from the right edge of the ROADWAY or leave a designated bicycle lane to make the pass.
- C33 (PASS-USER-08): WHEN overtaking an interurban electric car or streetcar stopped or about to stop to receive or discharge passengers, the DRIVER MUST stop behind its nearest running board or door and remain stopped until boarding passengers are aboard and alighting passengers have reached a place of safety, UNLESS an established safety zone serves the stop OR the stop is at an intersection controlled by a peace officer or official traffic control signal.
- C36 (PASS-USER-11): WHEN approaching a horse-drawn vehicle, ridden animal, or livestock being driven on a public highway to overtake it, the DRIVER MUST keep the vehicle under proper control and slow or stop as necessary or as signaled or requested by the person in charge to avoid frightening the animals and to protect the animals and people.
- C38 (PASS-MOTO-01): WHEN passing between rows of stopped or moving vehicles traveling in the same direction AND the movement is otherwise lawful, the DRIVER of a motorcycle with two wheels in contact with the ground MAY ride between the rows of vehicles.
- C39 (PASS-MOTO-02): WHEN choosing where to lane split among multiple lanes traveling in the same direction, the DRIVER of a motorcycle SHOULD prefer the space between the two leftmost lanes when conditions allow.
- C40 (PASS-MOTO-03): WHEN considering a lane-splitting pass next to a large vehicle such as a tractor-trailer, bus, or motorhome, the DRIVER of a motorcycle SHOULD NOT lane split next to that vehicle.
- C41 (PASS-MOTO-04): WHEN lane splitting past other vehicles, the DRIVER of a motorcycle SHOULD NOT remain in another vehicle's blind spot or linger between vehicles.
- C46 (PASS-BEING-05): WHEN a motorcyclist is passing between rows of traffic, the DRIVER MUST NOT intentionally block or impede the motorcyclist in a way that could cause harm.

## Covered gold rules (15)

- PASS-GEN-04 ← C6
- PASS-MARK-03 ← C16
- PASS-MARK-04 ← C18
- PASS-LOC-02 ← C13, C10, C11, C12
- PASS-LOC-03 ← C13
- PASS-LOC-04 ← C30
- PASS-LOC-06 ← C20
- PASS-LOC-07 ← C14
- PASS-PROC-01 ← C4, C7, C8
- PASS-PROC-02 ← C23
- PASS-USER-05 ← C35
- PASS-USER-19 ← C28
- PASS-USER-20 ← C31
- PASS-BEING-01 ← C44, C43
- PASS-BEING-03 ← C45

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| ROADWAY | (no gold equivalent) |
