# Semantic match: ca_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 24 covered, 12 partial, 16 missing |
| Extracted rules (60) | 38 match, 0 conflict, 0 duplicate, 1 out of scope, 21 extra |

## Partial gold rules (12)

- **PASS-GEN-01** (condition; conditions and exceptions): C10 only addresses "free of oncoming traffic"; gold also covers "hill, curve, INTERSECTION, or road obstruction".
  - gold: WHEN approaching an oncoming vehicle or BICYCLIST OR a hill, curve, INTERSECTION, or road obstruction, the PASSER MUST judge whether there is enough space to pass.
  - C10 (PASS-LOC-01): WHEN overtaking another vehicle on a two-lane highway, the DRIVER MUST NOT drive left of the center of the ROADWAY to PASS, UNLESS the left side is clearly visible and free of oncoming traffic far enough ahead to complete the PASS without interfering with the safe operation of any approaching vehicle.
- **PASS-MARK-02** (condition; conditions and exceptions): C19 only forbids crossing "to PASS"; gold says "stay to the right" and not pass over them generally, with exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C19 (PASS-MARK-02): WHEN double parallel solid yellow lines separate the driver's lane from opposing traffic, the DRIVER MUST NOT drive to the left of the lines to PASS.
- **PASS-LOC-02** (condition; conditions and exceptions): C13-C15 add "two-way ROADWAY"/"view is obstructed" and omit "other hazardous area"; gold forbids passing within 100 feet generally.
  - gold: WHEN within 100 feet of an INTERSECTION, bridge, tunnel, railroad crossing, or other hazardous area, the PASSER MUST NOT pass.
  - C13 (PASS-LOC-04): WHEN approaching within 100 feet of a bridge, viaduct, or tunnel on a two-way ROADWAY AND the view is obstructed, the DRIVER MUST NOT drive on the left side of the ROADWAY to PASS.
  - C14 (PASS-LOC-05): WHEN approaching within 100 feet of or traversing a railroad grade crossing on a two-way ROADWAY, the DRIVER MUST NOT drive on the left side of the ROADWAY to PASS.
  - C15 (PASS-LOC-06): WHEN approaching within 100 feet of or traversing an intersection on a two-way ROADWAY, the DRIVER MUST NOT drive on the left side of the ROADWAY to PASS.
- **PASS-PROC-02** (condition; conditions and exceptions): C28 applies only when "overtaking another vehicle on the right"; gold forbids leaving the paved road for any pass.
  - gold: WHEN passing, the PASSER MUST NOT drive off the paved or main-traveled part of the road to pass.
  - C28 (PASS-SIDE-02): WHEN overtaking another vehicle on the right, the DRIVER MUST NOT PASS if the movement cannot be made safely or requires driving off the paved or main-traveled portion of the ROADWAY, UNLESS the driver is a CYCLIST lawfully using a bicycle lane or shoulder.
- **PASS-USER-08** (exception; conditions and exceptions): C33 adds "UNLESS traffic or roadway conditions prevent that clearance"; gold says "not pass until three feet of clearance can be given".
  - gold: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.
  - C33 (PASS-BIKE-03): WHEN passing a CYCLIST proceeding in the same direction on a highway, the DRIVER of a motor vehicle MUST NOT PASS with less than 3 feet between any part of the motor vehicle and any part of the bicycle or its rider, UNLESS traffic or roadway conditions prevent that clearance AND the driver slows to a reasonable and prudent speed AND passing does not endanger the CYCLIST after accounting for vehicle and bicycle size and speed, traffic, weather, visibility, and the surface and width of the highway.
- **PASS-USER-15** (condition; conditions and exceptions): C53 applies to a stopped vehicle in the adjacent lane; gold applies whenever "emergency flashers are seen ahead".
  - gold: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
  - C53 (PASS-USER-11): WHEN approaching a MOVE-OVER VEHICLE on or adjacent to the highway AND the current lane is immediately adjacent to that vehicle, the DRIVER MUST approach with due caution and change to an available nonadjacent lane before passing if safe, practicable, and lawful, or otherwise slow to a reasonable and prudent speed for the conditions, UNLESS a peace officer directs otherwise OR a protective physical barrier separates the stopped vehicle from the highway.
- **PASS-USER-18** (condition; conditions and exceptions): C50 forbids driving through "to PASS"; gold forbids driving through the SAFETY ZONE under any condition when approaching or passing.
  - gold: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
  - C50 (PASS-USER-08): WHEN the proposed passing path enters a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE to PASS.
- **PASS-USER-20** (condition; conditions and exceptions): C44 applies only when "overtaking a school bus"; gold applies to a bus "ahead or approaching" from either direction.
  - gold: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
  - C44 (PASS-USER-02): WHEN overtaking a school bus stopped to load or unload schoolchildren AND the bus is displaying flashing red lights and its stop signal arm if equipped, the DRIVER MUST stop before passing the bus and remain stopped until the flashing red lights and the stop signal arm if equipped cease operating.
- **PASS-BEING-01** (strength; strength): C55 says "SHOULD ... avoid speeding up"; gold says "MUST allow the vehicle to pass and maintain speed".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST allow the vehicle to pass and maintain speed.
  - C55 (PASS-BEING-02): WHEN another vehicle is passing or signals its intent to PASS, the DRIVER of the overtaken vehicle SHOULD maintain lane position and avoid speeding up, UNLESS the law requires moving right or otherwise yielding to the overtaking vehicle.
  - C54 (PASS-BEING-01): WHEN an overtaking vehicle gives an audible signal, the DRIVER of the overtaken vehicle MUST safely move to the right-hand side of the highway to let it PASS and refrain from increasing speed until completely passed, UNLESS passing on the right is permitted.
- **PASS-BEING-02** (condition; conditions and exceptions): C57 requires "at least five vehicles" and "passing is unsafe"; gold applies whenever the DRIVER is slower than cars behind.
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C57 (PASS-BEING-04): WHEN traveling below the normal flow of traffic on a two-lane highway AND at least five vehicles are lined up behind AND passing is unsafe because of opposing traffic or other conditions, the DRIVER MUST turn off the ROADWAY at the nearest signed turnout or other place with sufficient area for a safe turnout so the following vehicles can proceed.
- **PASS-BEING-04** (condition; conditions and exceptions): C54 triggers "when an overtaking vehicle gives an audible signal"; gold when another driver "is close behind" and wishes to go faster.
  - gold: WHEN another DRIVER is close behind the DRIVER's vehicle AND that other DRIVER wishes to drive faster, the DRIVER MUST move to the right.
  - C54 (PASS-BEING-01): WHEN an overtaking vehicle gives an audible signal, the DRIVER of the overtaken vehicle MUST safely move to the right-hand side of the highway to let it PASS and refrain from increasing speed until completely passed, UNLESS passing on the right is permitted.
- **PASS-BEING-10** (strength; strength): C55 says "SHOULD maintain lane position"; gold says "MUST maintain lane position".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C55 (PASS-BEING-02): WHEN another vehicle is passing or signals its intent to PASS, the DRIVER of the overtaken vehicle SHOULD maintain lane position and avoid speeding up, UNLESS the law requires moving right or otherwise yielding to the overtaking vehicle.

## Conflicting extracted rules (0)


## Missing gold rules (16)

- PASS-GEN-05: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-09: WHEN passing a BICYCLIST, the PASSER MUST give the BICYCLIST enough space so the BICYCLIST is not forced into parked vehicles or open vehicle doors.
- PASS-USER-10: WHEN approaching or passing a BICYCLIST on a two-lane road, the DRIVER SHOULD be careful.
- PASS-USER-11: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
- PASS-USER-12: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-17: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-06: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
- PASS-BEING-07: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.

## Duplicates (0)

None.

## Out of scope (1)

- C56 (PASS-BEING-03): WHEN traveling slower than the normal speed of traffic moving in the same direction, the DRIVER MUST use the right-hand traffic lane or drive as close as practicable to the right-hand edge or curb, UNLESS overtaking and passing a vehicle proceeding in the same direction OR preparing for a left turn at an intersection or into a private road or driveway. — slower traffic keeping right is out of scope per scope notes

## Extra (no gold equivalent) (21)

- C1 (PASS-GEN-01): WHEN overtaking another vehicle proceeding in the same direction, the DRIVER MUST PASS on the left at a safe distance without interfering with the safe operation of the overtaken vehicle, UNLESS passing on the right is permitted by law OR the overtaken vehicle is subject to a special rule requiring a different passing side.
- C2 (PASS-GEN-02): WHEN preparing to PASS OR passing another vehicle, the DRIVER MUST NOT exceed the applicable maximum speed or drive faster than is reasonable or prudent for the conditions.
- C8 (PASS-PROC-06): WHEN changing lanes on a freeway to begin or finish a PASS, the DRIVER MUST signal at least 5 seconds before changing lanes.
- C9 (PASS-PROC-07): WHEN preparing to PASS OR passing another vehicle, the DRIVER of a motor vehicle MUST give an audible warning with the horn if reasonably necessary for safe operation.
- C17 (PASS-LOC-08): WHEN overtaking a vehicle traveling less than 20 miles per hour on a grade outside a BUSINESS DISTRICT and outside a RESIDENCE DISTRICT, the DRIVER MUST NOT attempt to PASS, UNLESS the passing vehicle travels at least 10 miles per hour faster than the overtaken vehicle AND the PASS is completed within one-quarter mile.
- C23 (PASS-MARK-06): WHEN a broken white line separates lanes moving in the same direction AND the lane change can be made safely and lawfully, the DRIVER MAY cross the broken white line to PASS.
- C25 (PASS-MARK-08): WHEN opposing roadways are separated by a barrier or a dividing section at least 2 feet wide, the DRIVER MUST NOT drive on, over, or across the barrier or dividing section to PASS.
- C30 (PASS-SIDE-04): WHEN passing another vehicle on a highway with two or more lanes in the direction of travel, the DRIVER of a LANE-RESTRICTED VEHICLE MUST use a lane designated for the vehicle, the lane immediately left of the rightmost traffic lane, or the rightmost traffic lane, as otherwise permitted by law.
- C34 (PASS-BIKE-04): WHEN overtaking a CYCLIST at an intersection, the DRIVER MUST NOT PASS the CYCLIST before clearing the intersection.
- C35 (PASS-BIKE-05): WHEN a bicycle lane is beside the traffic lane, the DRIVER of a motor vehicle MUST NOT drive in the bicycle lane to PASS another vehicle.
- C36 (PASS-BIKE-06): WHEN traveling slower than the normal speed of traffic AND overtaking a bicycle or vehicle proceeding in the same direction, the CYCLIST MAY move away from the right-hand curb or edge of the ROADWAY as needed to PASS safely.
- C37 (PASS-BIKE-07): WHEN overtaking another bicycle or vehicle in or about to enter the bicycle lane AND the PASS cannot safely be made within the bicycle lane AND leaving the lane can be done with reasonable safety, the CYCLIST MAY leave the bicycle lane to PASS after signaling if any vehicle may be affected.
- C38 (PASS-MOTO-01): WHEN the motorcycle has two wheels in contact with the ground AND there are rows of stopped or moving vehicles AND the maneuver is otherwise lawful, the DRIVER of a motorcycle MAY PASS by LANE SPLITTING.
- C40 (PASS-MOTO-03): WHEN passing by LANE SPLITTING, the DRIVER of a motorcycle SHOULD NOT ride alongside large vehicles such as trucks, buses, or motorhomes.
- C41 (PASS-MOTO-04): WHEN choosing where to PASS by LANE SPLITTING on a roadway with several lanes in the same direction, the DRIVER of a motorcycle SHOULD prefer the gap between the two far-left lanes over gaps between other lanes.
- C42 (PASS-MOTO-05): WHEN traveling in the far-left lane AND a motorcyclist is approaching from behind by LANE SPLITTING to the right, the DRIVER SHOULD move toward the left side of the lane when it can be done safely to give the motorcyclist room to PASS.
- C45 (PASS-USER-03): WHEN approaching from behind a school bus displaying flashing yellow lights, the DRIVER MUST slow down and prepare to stop.
- C47 (PASS-USER-05): WHEN overtaking a streetcar or interurban electric car stopped or about to stop to receive or discharge passengers, the DRIVER MUST stop behind the nearest running board or door and remain stopped until boarding passengers are aboard and alighting passengers have reached a place of safety, UNLESS a SAFETY ZONE has been established at the stop OR the stop is at an intersection controlled by a police officer or traffic signal.
- C52 (PASS-USER-10): WHEN overtaking a horse-drawn vehicle, a ridden animal, or livestock, the DRIVER MUST exercise proper control and slow down or stop as necessary or as signaled or requested by the person in charge of the animal to avoid frightening it and safeguard the animal and people.
- C59 (PASS-BEING-06): WHEN driving in an exclusive or preferential-use lane AND an AUTHORIZED EMERGENCY VEHICLE giving an audible siren signal and showing a lighted red lamp visible from the front is immediately approaching from behind, the DRIVER MUST exit the lane immediately upon determining that the exit can be accomplished with reasonable safety, UNLESS a traffic officer directs otherwise.
- C60 (PASS-BEING-07): WHEN traffic is passing or approaching to PASS on the traffic side of the vehicle, the DRIVER MUST NOT open a door on that side, UNLESS opening it is reasonably safe AND opening it does not interfere with moving traffic.

## Covered gold rules (24)

- PASS-GEN-02 ← C12
- PASS-GEN-03 ← C5
- PASS-GEN-04 ← C6
- PASS-MARK-01 ← C22, C20
- PASS-MARK-03 ← C21
- PASS-MARK-04 ← C24
- PASS-LOC-01 ← C11
- PASS-LOC-03 ← C16
- PASS-LOC-04 ← C43
- PASS-LOC-06 ← C26
- PASS-LOC-07 ← C18
- PASS-PROC-01 ← C4, C5, C7
- PASS-SIDE-01 ← C27
- PASS-SIDE-02 ← C29
- PASS-USER-03 ← C51
- PASS-USER-04 ← C48, C49
- PASS-USER-05 ← C46
- PASS-USER-06 ← C39
- PASS-USER-07 ← C32, C3
- PASS-USER-16 ← C53
- PASS-USER-19 ← C31
- PASS-BEING-03 ← C57
- PASS-BEING-08 ← C58
- PASS-BEING-09 ← C58

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| ROADWAY | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| CYCLIST | BICYCLIST |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| LANE SPLITTING | (no gold equivalent) |
| LANE-RESTRICTED VEHICLE | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| MOVE-OVER VEHICLE | (no gold equivalent) |
