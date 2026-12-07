# Semantic match: mto_parking_full-corpus_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 36 covered, 10 partial, 44 missing |
| Extracted rules (45) | 42 match, 0 conflict, 0 duplicate, 1 out of scope, 2 extra |

## Partial gold rules (10)

- **PARK-GEN-02** (exception; conditions and exceptions): C6 has no exceptions; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C6 (PARK-GEN-06): WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the doors.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-GEN-02): WHEN parking a vehicle on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART of the road.
- **PARK-LOC-02** (exception; conditions and exceptions): C3 "stop for any reason" lacks gold's exceptions "UNLESS an EMERGENCY VEHICLE is approaching OR ... animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C3 (PARK-GEN-03): WHEN a vehicle must stop for any reason, the DRIVER MUST drive off the road onto the shoulder.
- **PARK-SIGN-01** (condition; conditions and exceptions): C42 allows parking "during the times posted" only; gold adds "for no longer than any time limit posted".
  - gold: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
  - C42 (PARK-SIGN-01): WHEN an area is marked by a PARKING PERMITTED SIGN, the DRIVER MAY PARK in the area between the signs during the times posted.
- **PARK-ACC-02** (exception; conditions and exceptions): C21 exempts any permit-displaying vehicle; gold also requires "the stop is to pick up or drop off passengers with disabilities".
  - gold: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
  - C21 (PARK-DISA-02): WHEN parking, standing or stopping at a space designated for people with disabilities, or at a curb area reserved for picking up or dropping off passengers with disabilities, the DRIVER MUST NOT PARK, STAND or STOP the vehicle there, UNLESS the vehicle displays in the windshield a valid ACCESSIBLE PARKING PERMIT that belongs to the DRIVER or one of the passengers.
- **PARK-ACC-03** (condition; conditions and exceptions): C20 requires only the named person "travelling in the vehicle"; gold also requires "the permit is displayed in the vehicle".
  - gold: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
  - C20 (PARK-DISA-01): WHEN a person named on a valid ACCESSIBLE PARKING PERMIT is travelling in the vehicle, the DRIVER MAY PARK, STAND or STOP the vehicle in designated accessible parking, standing and stopping areas.
- **PARK-SEC-01** (exception; conditions and exceptions): C9 applies to all parking incl. roadside stop; gold adds "UNLESS the stop is a ROADSIDE STOP".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C9 (PARK-GEN-09): WHEN parking a vehicle, the DRIVER MUST set the parking brake and move the gear selector to park, or to first or reverse if the vehicle has a manual transmission.
- **PARK-RS-01** (action; faithfulness): C30 only "check the mirrors and the blind spot"; gold also says "scan for signs" and "scan the road ... front and rear".
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C30 (PARK-ROAD-01): WHEN making a ROADSIDE STOP, the DRIVER MUST check the mirrors and the blind spot before slowing down.
- **PARK-RS-03** (strength; strength): C33 "SHOULD NOT stop more than about 30 centimetres"; gold "MUST stop ... not more than about 30 centimetres".
  - gold: WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres from it.
  - C32 (PARK-ROAD-03): WHEN making a ROADSIDE STOP, the DRIVER MUST stop parallel to the curb or edge of the road, or, where there is no curb, as far as possible off the TRAVELLED PART of the road.
  - C33 (PARK-ROAD-04): WHEN making a ROADSIDE STOP at a curb, the DRIVER SHOULD NOT stop more than about 30 centimetres away from the curb.
- **PARK-OUT-05** (condition; conditions and exceptions): C40 applies only "pulling out from a ROADSIDE STOP"; gold also covers "or a parallel-parking space".
  - gold: WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.
  - C40 (PARK-RESUME-04): WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST accelerate smoothly to return to normal traffic speed and blend with the traffic around the vehicle.

## Conflicting extracted rules (0)


## Missing gold rules (44)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-13: WHEN the vehicle has trouble on a freeway, the DRIVER MUST NOT stop in the driving lanes.
- PARK-LOC-14: WHEN the DRIVER misses a freeway exit, the DRIVER MUST NOT stop on the freeway.
- PARK-LOC-15: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-DOOR-02: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-05: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
- PARK-PAR-06: WHEN getting into position for PARALLEL PARKING, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle.
- PARK-PAR-07: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
- PARK-PAR-08: WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels while continuing to reverse when the outside rear corner of the parked vehicle in front of the space can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.
- PARK-PAR-09: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
- PARK-PAR-10: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-12: WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.
- PARK-OUT-07: WHEN the DRIVER has left a parallel-parking space, the DRIVER MUST turn off the turn signal.
- PARK-OUT-08: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
- PARK-OUT-09: WHEN just before pulling out of a parallel-parking space, the DRIVER MUST check the mirrors and blind spot.
- PARK-COND-01: WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift.
- PARK-COND-02: WHEN stopped completely off the road because the fog is too dense to continue, the DRIVER MUST turn on the HAZARD LIGHTS and keep the low-beam headlights on.
- PARK-COND-03: WHEN there is a first sign of vehicle trouble on a freeway, the DRIVER MUST check the mirrors, put on the HAZARD LIGHTS, take the foot off the gas pedal and pull over to the nearest shoulder as quickly as possible.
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

## Out of scope (1)

- C17 (PARK-DOOR-02): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD use the DUTCH REACH METHOD, opening the door with the right hand so that the driver looks over the shoulder. — Dutch reach is a hand technique only a human can carry out

## Extra (no gold equivalent) (2)

- C18 (PARK-DOOR-03): WHEN opening a door of a parked vehicle next to traffic, the DRIVER SHOULD NOT open the door in the path of cyclists.
- C26 (PARK-PARA-05): WHEN parallel parking, the DRIVER MUST NOT hit the curb or touch another vehicle while entering the parking space.

## Covered gold rules (36)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C7
- PARK-LOC-03 ← C10
- PARK-LOC-04 ← C4
- PARK-LOC-05 ← C11
- PARK-LOC-06 ← C12
- PARK-LOC-07 ← C13
- PARK-LOC-08 ← C14
- PARK-LOC-09 ← C14
- PARK-LOC-10 ← C15
- PARK-LOC-11 ← C5
- PARK-SIGN-02 ← C43
- PARK-SIGN-03 ← C44
- PARK-SIGN-04 ← C45
- PARK-ACC-01 ← C21
- PARK-DOOR-01 ← C16
- PARK-DOOR-03 ← C19
- PARK-PAR-01 ← C22
- PARK-PAR-02 ← C23
- PARK-PAR-03 ← C24
- PARK-PAR-04 ← C25
- PARK-HILL-01 ← C27
- PARK-HILL-02 ← C28
- PARK-HILL-03 ← C29
- PARK-RS-02 ← C31
- PARK-RS-04 ← C32
- PARK-RS-05 ← C34
- PARK-RS-06 ← C35
- PARK-RS-07 ← C36
- PARK-RS-08 ← C36
- PARK-RS-11 ← C31
- PARK-OUT-01 ← C8
- PARK-OUT-02 ← C37
- PARK-OUT-03 ← C38
- PARK-OUT-04 ← C39
- PARK-OUT-06 ← C41

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| TRAVELLED PART | TRAVELLED PART OF THE ROAD |
| ROADSIDE STOP | ROADSIDE STOP |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DUTCH REACH METHOD | (no gold equivalent) |
| PARKING PERMITTED SIGN | (no gold equivalent) |
| NO STOPPING SIGN | (no gold equivalent) |
| NO STANDING SIGN | (no gold equivalent) |
| NO PARKING SIGN | (no gold equivalent) |
