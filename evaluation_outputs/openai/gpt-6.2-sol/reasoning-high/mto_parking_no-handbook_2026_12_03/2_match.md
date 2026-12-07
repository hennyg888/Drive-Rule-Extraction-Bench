# Semantic match: mto_parking_no-handbook_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_parking_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 25 covered, 10 partial, 55 missing |
| Extracted rules (45) | 32 match, 0 conflict, 1 duplicate, 1 out of scope, 11 extra |

## Partial gold rules (10)

- **PARK-GEN-04** (condition; conditions and exceptions): C40 applies only "when leaving a parked motor vehicle unattended"; gold applies whenever "parked for more than 10 seconds".
  - gold: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
  - C40 (PARK-EXIT-02): WHEN leaving a parked motor vehicle unattended, the DRIVER MUST NOT leave the engine running.
- **PARK-LOC-01** (condition; conditions and exceptions): C1 adds "AND it is practicable to halt the vehicle off the ROADWAY"; gold forbids parking on the travelled part without that condition.
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C1 (PARK-ROAD-01): WHEN on a ROADWAY to which the provincial roadway parking restriction applies AND it is practicable to halt the vehicle off the ROADWAY, the DRIVER MUST NOT PARK, STAND or STOP on the ROADWAY, UNLESS the vehicle is so disabled that stopping and temporarily leaving it in that position cannot be avoided.
- **PARK-LOC-02** (exception; conditions and exceptions): C4 lacks gold's exceptions "UNLESS an EMERGENCY VEHICLE is approaching OR ... watch an animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C4 (PARK-ROAD-04): WHEN a roadside stop is necessary AND a usable shoulder is available AND the stop is not prohibited there, the DRIVER MUST drive off the travelled part of the road onto the shoulder before halting.
- **PARK-LOC-13** (condition; conditions and exceptions): C6 applies only "AND the vehicle can still be moved"; gold forbids stopping in driving lanes whenever the vehicle has trouble on a freeway.
  - gold: WHEN the vehicle has trouble on a freeway, the DRIVER MUST NOT stop in the driving lanes.
  - C6 (PARK-ROAD-06): WHEN an emergency requires a STOP on a FREEWAY AND the vehicle can still be moved, the DRIVER MUST pull off the ROADWAY as far as possible and turn on the hazard warning lights.
- **PARK-PAR-01** (condition; conditions and exceptions): C30 requires parallel parking only "along a two-way road"; gold applies "on a road where parking is allowed".
  - gold: WHEN parking on a road where parking is allowed, the DRIVER MUST PARK parallel to the curb, UNLESS signs say that vehicles should be PARKED at an angle.
  - C30 (PARK-CURB-01): WHEN parking along a two-way road, the DRIVER MUST park parallel on the right-hand side, facing the direction of traffic on that side, UNLESS signs or marked parking spaces direct a different parking arrangement.
- **PARK-PAR-05** (action; faithfulness): C34 says "check the mirrors and blind spot"; gold also requires checking traffic beside and behind, mirror "before slowing down".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
  - C34 (PARK-MOVE-01): WHEN preparing to pull over for a roadside stop or to enter a curbside parking space, the DRIVER MUST check the mirrors and blind spot and signal toward the side of the road before moving over.
- **PARK-PAR-07** (action; faithfulness): C35 only says "check for traffic and pedestrians"; gold requires looking all around, mirrors and "both blind spots" and way clear.
  - gold: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
  - C35 (PARK-MOVE-02): WHEN backing into a parallel parking space between vehicles, the DRIVER MUST check for traffic and pedestrians, back slowly toward the curb, steer away from the curb as the front clears the vehicle ahead and centre the vehicle in the space.
- **PARK-SEC-01** (exception; conditions and exceptions): C39 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C39 (PARK-EXIT-01): WHEN securing a parked motor vehicle, the DRIVER MUST set the parking brake and select park for an automatic transmission or first gear or reverse for a manual transmission.
- **PARK-RS-01** (action; faithfulness): C34 only says "check the mirrors and blind spot"; gold also requires to "scan for signs" and scan traffic front and rear.
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C34 (PARK-MOVE-01): WHEN preparing to pull over for a roadside stop or to enter a curbside parking space, the DRIVER MUST check the mirrors and blind spot and signal toward the side of the road before moving over.
- **PARK-COND-03** (action; faithfulness): C6 says "pull off the ROADWAY ... hazard warning lights"; gold also requires to "check the mirrors" and take foot off gas.
  - gold: WHEN there is a first sign of vehicle trouble on a freeway, the DRIVER MUST check the mirrors, put on the HAZARD LIGHTS, take the foot off the gas pedal and pull over to the nearest shoulder as quickly as possible.
  - C6 (PARK-ROAD-06): WHEN an emergency requires a STOP on a FREEWAY AND the vehicle can still be moved, the DRIVER MUST pull off the ROADWAY as far as possible and turn on the hazard warning lights.

## Conflicting extracted rules (0)


## Missing gold rules (55)

- PARK-GEN-01: WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking.
- PARK-GEN-02: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
- PARK-GEN-03: WHEN the vehicle has been parked, the DRIVER MUST NOT leave children or animals in the vehicle.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-15: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-ACC-02: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-02: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-04: WHEN choosing a space for PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle.
- PARK-PAR-06: WHEN getting into position for PARALLEL PARKING, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle.
- PARK-PAR-08: WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels while continuing to reverse when the outside rear corner of the parked vehicle in front of the space can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.
- PARK-PAR-09: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
- PARK-PAR-10: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-02: WHEN making a ROADSIDE STOP, the DRIVER MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-RS-03: WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres from it.
- PARK-RS-04: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
- PARK-RS-05: WHEN making a ROADSIDE STOP, the DRIVER MUST NOT stop where the vehicle will block an entrance or other traffic.
- PARK-RS-06: WHEN stopped for a ROADSIDE STOP, the DRIVER MUST turn off the turn signal and turn on the HAZARD LIGHTS.
- PARK-RS-07: WHEN stopped for a ROADSIDE STOP in a vehicle with an automatic transmission, the DRIVER MUST put the gear selector in P and set the parking brake.
- PARK-RS-08: WHEN stopped for a ROADSIDE STOP in a vehicle with a manual transmission, the DRIVER MUST set the parking brake and shift into neutral if not turning off the engine, or into low or reverse if turning off the engine.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-11: WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-12: WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.
- PARK-OUT-02: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.
- PARK-OUT-03: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST turn off the HAZARD LIGHTS and turn on the left-turn signal.
- PARK-OUT-05: WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.
- PARK-OUT-06: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST turn off the left-turn signal as soon as the vehicle is back on the road.
- PARK-OUT-07: WHEN the DRIVER has left a parallel-parking space, the DRIVER MUST turn off the turn signal.
- PARK-OUT-08: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
- PARK-COND-01: WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift.
- PARK-COND-02: WHEN stopped completely off the road because the fog is too dense to continue, the DRIVER MUST turn on the HAZARD LIGHTS and keep the low-beam headlights on.
- PARK-COND-04: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
- PARK-COND-05: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
- PARK-COND-06: WHEN the headlights go out and stay out, the DRIVER MUST turn on the HAZARD LIGHTS and bring the vehicle to a safe stop off the road.
- PARK-COND-07: WHEN the gas pedal sticks, the DRIVER SHOULD stop off the road where possible.
- PARK-COND-08: WHEN a tire blows out, the DRIVER MUST take the foot off the gas pedal to slow down, steer the vehicle firmly in the intended direction and bring the vehicle to a stop off the road.
- PARK-COND-09: WHEN in a collision where no one is injured AND the vehicles are drivable, the DRIVER MUST move the vehicles as far off the road as possible.
- PARK-PULL-01: WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is bringing the vehicle to a stop, the DRIVER MUST stop as near as is practical to the right-hand curb or edge of the roadway, UNLESS the road is a one-way road or a divided highway having more than two lanes of traffic.
- PARK-PULL-02: WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is on a one-way road or a divided highway having more than two lanes of traffic, the DRIVER MUST stop as near as is practical to the closest curb or edge of the roadway.
- PARK-PULL-03: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER SHOULD stop parallel to the roadway and clear of any intersections, including highway on and off ramps.
- PARK-PULL-04: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder of the roadway, UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over.
- PARK-PULL-05: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
- PARK-PULL-06: WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop.
- PARK-PULL-07: WHEN the vehicle is being pulled over by a police officer or other enforcement officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS the officer directs the DRIVER to stop elsewhere OR the DRIVER turns and stops on a side street with less traffic in the immediate vicinity.
- PARK-PULL-08: WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder.
- PARK-PULL-09: WHEN the vehicle is being pulled over by a police officer or other enforcement officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street, UNLESS the officer directs the DRIVER to stop elsewhere.
- PARK-PULL-10: WHEN in a roundabout AND an EMERGENCY VEHICLE approaches, the DRIVER MUST exit at the DRIVER's intended exit and proceed beyond the traffic island at that exit before pulling over.
- PARK-PULL-11: WHEN approaching a roundabout that the DRIVER has not yet entered AND an EMERGENCY VEHICLE approaches, the DRIVER MUST pull over to the right if possible and wait until the EMERGENCY VEHICLE has passed.
- PARK-PULL-12: WHEN in an intersection AND preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.

## Duplicates (1)

- C2 (PARK-ROAD-02): WHEN on a ROADWAY to which the provincial roadway parking restriction applies AND the vehicle would obstruct traffic, the DRIVER MUST NOT PARK, STAND or STOP on the ROADWAY, UNLESS the vehicle is so disabled that stopping and temporarily leaving it in that position cannot be avoided. — repeats C3's ban on parking where it would obstruct traffic

## Out of scope (1)

- C44 (PARK-EXIT-06): WHEN preparing to open the driver's door of a parked vehicle, the DRIVER SHOULD use the hand farthest from the door and look over the shoulder for cyclists and other traffic. — Dutch reach is a human hand technique for opening the door

## Extra (no gold equivalent) (11)

- C16 (PARK-LOC-10): WHEN the proposed parking place is within 150 metres of the point on the HIGHWAY where a fire department vehicle has stopped in answer to an alarm, the DRIVER MUST NOT PARK there.
- C18 (PARK-SIGN-02): WHEN a no parking sign applies at the vehicle's location and time AND no other restriction prohibits the halt, the DRIVER MAY halt temporarily for the purpose of and while actually loading or unloading passengers or merchandise.
- C20 (PARK-SIGN-04): WHEN a no standing sign applies at the vehicle's location and time AND no other restriction prohibits the halt, the DRIVER MAY halt temporarily for the purpose of and while actually receiving or discharging passengers.
- C24 (PARK-SIGN-08): WHEN payment or a permit is required to park at the vehicle's location and time, the DRIVER MUST NOT PARK without meeting the applicable payment or permit requirement, UNLESS an exemption applies to the vehicle.
- C25 (PARK-SIGN-09): WHEN a sign reserves the curb space at that time for a class of vehicle or an activity, the DRIVER MUST NOT use the curb space in a manner prohibited by the reservation.
- C26 (PARK-SIGN-10): WHEN the proposed parking place is in a designated fire route where parking is prohibited, the DRIVER MUST NOT PARK there.
- C27 (PARK-SIGN-11): WHEN parking in a marked parking space, the DRIVER MUST position the vehicle within the lines of the space.
- C29 (PARK-ACCS-02): WHEN using an ACCESSIBLE PARKING PERMIT to park, the DRIVER of a motor vehicle with a dashboard or sun visor MUST display the permit on the dashboard or sun visor so that the accessibility symbol, permit number and expiry date are clearly visible from outside the vehicle.
- C32 (PARK-CURB-03): WHEN parallel parking beside a curb, the DRIVER MUST leave the vehicle parallel to and no more than 30 centimetres from the curb.
- C33 (PARK-CURB-04): WHEN parking along a road with no curb and no designated on-road parking space, the DRIVER MUST pull off the travelled part of the road.
- C41 (PARK-EXIT-03): WHEN leaving a parked motor vehicle unattended, the DRIVER MUST lock the ignition and take the keys.

## Covered gold rules (25)

- PARK-LOC-03 ← C7
- PARK-LOC-04 ← C8, C9
- PARK-LOC-05 ← C10
- PARK-LOC-06 ← C11
- PARK-LOC-07 ← C12
- PARK-LOC-08 ← C13
- PARK-LOC-09 ← C14
- PARK-LOC-10 ← C15
- PARK-LOC-11 ← C3
- PARK-LOC-14 ← C5
- PARK-SIGN-01 ← C22, C23
- PARK-SIGN-02 ← C21
- PARK-SIGN-03 ← C19
- PARK-SIGN-04 ← C17
- PARK-ACC-01 ← C28
- PARK-DOOR-01 ← C42
- PARK-DOOR-03 ← C43
- PARK-PAR-02 ← C30
- PARK-PAR-03 ← C31
- PARK-HILL-01 ← C36
- PARK-HILL-02 ← C37
- PARK-HILL-03 ← C38
- PARK-OUT-01 ← C45
- PARK-OUT-04 ← C45
- PARK-OUT-09 ← C45

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | TRAVELLED PART OF THE ROAD |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PERSON OPENING A DOOR | (no gold equivalent) |
