# Semantic match: mto_parking_no-handbook_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_parking_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 39 covered, 12 partial, 39 missing |
| Extracted rules (50) | 41 match, 0 conflict, 0 duplicate, 0 out of scope, 9 extra |

## Partial gold rules (12)

- **PARK-GEN-02** (action; faithfulness): C46 says "turn off the ignition, take the key and lock"; gold also requires turning off "the lights".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C46 (PARK-SEC-04): WHEN leaving a vehicle parked and unattended, the DRIVER MUST turn off the ignition, take the key and lock the vehicle.
- **PARK-LOC-01** (condition; conditions and exceptions): C14/C15 limit the ban to an "open HIGHWAY" with sight-distance exceptions; gold bans parking "on the TRAVELLED PART OF THE ROAD" on any road.
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C14 (PARK-LOC-01): WHEN on an open HIGHWAY where the roadway parking restriction applies AND it is practicable to get the vehicle off the ROADWAY, the DRIVER MUST NOT PARK, STAND or STOP on the ROADWAY, UNLESS stopping is necessary to avoid conflict with traffic or to comply with a traffic control or police direction.
  - C15 (PARK-LOC-02): WHEN on an open HIGHWAY where the roadway parking restriction applies AND it is not practicable to get the vehicle off the ROADWAY, the DRIVER MUST NOT PARK, STAND or STOP on the ROADWAY, UNLESS there is a clear view of the vehicle and of the ROADWAY for at least 125 metres beyond it from a distance of at least 125 metres from it in each direction OR disablement makes it impossible to avoid stopping and temporarily leaving the vehicle there OR the stop is required by traffic or a lawful direction.
- **PARK-SIGN-01** (strength; strength): C4 says "MUST NOT leave the vehicle parked longer than the indicated limit"; gold grants a permission "MAY PARK there during the times posted".
  - gold: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
  - C4 (PARK-SIGN-04): WHEN parking during the hours when a posted parking time limit applies, the DRIVER MUST NOT leave the vehicle parked longer than the indicated limit, UNLESS a posted or legally applicable exemption covers the vehicle.
- **PARK-DOOR-02** (strength; strength): C49 says "SHOULD ... look over the left shoulder for approaching cyclists"; gold says "MUST check traffic, look behind".
  - gold: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
  - C49 (PARK-DOOR-02): WHEN opening the left driver's door after parking, the DRIVER SHOULD use the right hand to open it and look over the left shoulder for approaching cyclists and other traffic.
- **PARK-PAR-05** (action; faithfulness): C33 only says "check traffic beside and behind"; gold adds "check the mirror before slowing down and check the blind spot".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
  - C33 (PARK-PROC-02): WHEN preparing to pull over to park or make a roadside stop, the DRIVER MUST check traffic beside and behind the vehicle and signal toward the side of the intended stop before slowing down.
- **PARK-PAR-07** (action; faithfulness): C35 says only "check that the way is clear"; gold requires having "looked all around ... checked the mirrors and both blind spots".
  - gold: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
  - C35 (PARK-PROC-04): WHEN reversing into a right-side parallel parking space, the DRIVER MUST check that the way is clear and back slowly steering toward the curb, straightening the wheels as the vehicle enters the space and steering left once its front clears the vehicle ahead.
- **PARK-PAR-10** (exception; conditions and exceptions): C33 has no exception; gold adds "UNLESS vehicles are waiting to enter the road from side roads or driveways".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
  - C33 (PARK-PROC-02): WHEN preparing to pull over to park or make a roadside stop, the DRIVER MUST check traffic beside and behind the vehicle and signal toward the side of the intended stop before slowing down.
- **PARK-RS-01** (action; faithfulness): C33 says "check traffic beside and behind"; gold also requires to "scan for signs" and scan traffic "from the front and rear".
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C33 (PARK-PROC-02): WHEN preparing to pull over to park or make a roadside stop, the DRIVER MUST check traffic beside and behind the vehicle and signal toward the side of the intended stop before slowing down.
- **PARK-RS-02** (exception; conditions and exceptions): C33 has no exception; gold adds "UNLESS vehicles are waiting to enter the road from side roads or driveways".
  - gold: WHEN making a ROADSIDE STOP, the DRIVER MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
  - C33 (PARK-PROC-02): WHEN preparing to pull over to park or make a roadside stop, the DRIVER MUST check traffic beside and behind the vehicle and signal toward the side of the intended stop before slowing down.
- **PARK-RS-03** (action; faithfulness): C37 says "stop parallel to the curb"; gold adds "not more than about 30 centimetres from it".
  - gold: WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres from it.
  - C37 (PARK-PROC-06): WHEN pulling over for a temporary roadside stop at a permitted location, the DRIVER MUST slow down steadily and stop parallel to the curb or roadside edge without blocking traffic or an entrance.
- **PARK-OUT-02** (action; faithfulness): C39 says "release the parking brake"; gold also requires to "move the gear selector to drive or shift into first gear".
  - gold: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.
  - C39 (PARK-PROC-08): WHEN preparing to re-enter traffic from a parked position or roadside stop, the DRIVER MUST turn off any hazard lights, check the mirrors and the BLIND SPOT toward traffic, signal, release the parking brake and move out only when the way is clear.
- **PARK-COND-03** (action; faithfulness): C28 says "pull as far off the ROADWAY as possible and turn on the hazard lights"; gold adds "check the mirrors", "foot off the gas".
  - gold: WHEN there is a first sign of vehicle trouble on a freeway, the DRIVER MUST check the mirrors, put on the HAZARD LIGHTS, take the foot off the gas pedal and pull over to the nearest shoulder as quickly as possible.
  - C28 (PARK-LOC-15): WHEN a vehicle problem makes it necessary to stop on a freeway before reaching an exit or service area, the DRIVER MUST pull as far off the ROADWAY as possible and turn on the hazard lights.

## Conflicting extracted rules (0)


## Missing gold rules (39)

- PARK-GEN-01: WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking.
- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-14: WHEN the DRIVER misses a freeway exit, the DRIVER MUST NOT stop on the freeway.
- PARK-LOC-15: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-04: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-11: WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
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

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (9)

- C5 (PARK-SIGN-05): WHEN parking in a space subject to a parking charge during charging hours, the DRIVER MUST pay for the parking period and display proof of payment if required by the posted instructions, UNLESS a legally applicable exemption covers the vehicle.
- C6 (PARK-SIGN-06): WHEN a curb space is signed for a particular class of vehicle or use at the time in question, the DRIVER MUST NOT use the space contrary to the posted restriction.
- C7 (PARK-SIGN-07): WHEN a fire route is designated and signed as a no-parking area, the DRIVER MUST NOT PARK in the fire route.
- C8 (PARK-SIGN-08): WHEN a snow-route parking prohibition is in effect, the DRIVER MUST NOT PARK on the restricted part of the route.
- C10 (PARK-SPEC-02): WHEN using an Ontario ACCESSIBLE PARKING PERMIT for accessible parking, the DRIVER MUST display it on the dashboard or sun visor with the accessibility symbol, permit number and expiry date visible from outside the vehicle.
- C12 (PARK-SPEC-04): WHEN a striped access aisle adjoins an accessible parking space, the DRIVER MUST NOT PARK in the access aisle.
- C13 (PARK-SPEC-05): WHEN an electric vehicle charging station is identified by the prescribed charging-station parking sign, the DRIVER MUST NOT PARK at the station, UNLESS the vehicle is an ELECTRIC VEHICLE AND it is attached to the station's electric vehicle charging equipment.
- C27 (PARK-LOC-14): WHEN travelling on a freeway, the DRIVER MUST NOT STOP on the shoulder, UNLESS there is an emergency OR a police officer directs the stop.
- C31 (PARK-POS-03): WHEN parking along an uncurbed two-way road where parking is permitted, the DRIVER MUST pull as far off the ROADWAY as possible on the right facing the direction of traffic.

## Covered gold rules (39)

- PARK-GEN-03 ← C47
- PARK-LOC-03 ← C16
- PARK-LOC-04 ← C23, C24, C25
- PARK-LOC-05 ← C17
- PARK-LOC-06 ← C18
- PARK-LOC-07 ← C19
- PARK-LOC-08 ← C20
- PARK-LOC-09 ← C21
- PARK-LOC-10 ← C22
- PARK-LOC-11 ← C26
- PARK-LOC-13 ← C28
- PARK-SIGN-02 ← C3
- PARK-SIGN-03 ← C2
- PARK-SIGN-04 ← C1
- PARK-ACC-01 ← C9
- PARK-ACC-02 ← C11
- PARK-ACC-03 ← C9, C11
- PARK-DOOR-01 ← C48
- PARK-DOOR-03 ← C50
- PARK-PAR-01 ← C29
- PARK-PAR-02 ← C29, C30
- PARK-PAR-03 ← C30
- PARK-PAR-04 ← C32
- PARK-PAR-06 ← C34
- PARK-PAR-08 ← C35, C36
- PARK-PAR-09 ← C36
- PARK-SEC-01 ← C43, C44
- PARK-HILL-01 ← C40, C42
- PARK-HILL-02 ← C41
- PARK-HILL-03 ← C42
- PARK-RS-05 ← C37
- PARK-RS-06 ← C38
- PARK-RS-07 ← C43
- PARK-RS-08 ← C44, C45
- PARK-RS-12 ← C37
- PARK-OUT-01 ← C39
- PARK-OUT-03 ← C39
- PARK-OUT-04 ← C39
- PARK-OUT-09 ← C39

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OCCUPANT | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | TRAVELLED PART OF THE ROAD |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| ELECTRIC VEHICLE | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
