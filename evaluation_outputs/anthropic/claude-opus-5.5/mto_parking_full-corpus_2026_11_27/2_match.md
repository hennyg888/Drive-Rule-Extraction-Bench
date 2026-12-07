# Semantic match: mto_parking_full-corpus_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_parking_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 55 covered, 13 partial, 22 missing |
| Extracted rules (65) | 61 match, 0 conflict, 0 duplicate, 2 out of scope, 2 extra |

## Partial gold rules (13)

- **PARK-GEN-02** (exception; conditions and exceptions): C3 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C3 (PARK-GEN-03): WHEN the vehicle has been PARKED, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door.
- **PARK-GEN-04** (exception; conditions and exceptions): C6 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... stranded in severe weather".
  - gold: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
  - C6 (PARK-GEN-06): WHEN the vehicle is PARKED for more than 10 seconds, the DRIVER MUST turn off the vehicle.
- **PARK-LOC-01** (exception; conditions and exceptions): C7 lacks gold's "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C7 (PARK-LOC-01): WHEN stopping to PARK, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD.
- **PARK-LOC-02** (exception; conditions and exceptions): C8 has no exception; gold adds "UNLESS an EMERGENCY VEHICLE is approaching OR ... watch an animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C8 (PARK-LOC-02): WHEN the DRIVER must stop for some reason, the DRIVER MUST drive off the road onto the shoulder.
- **PARK-SIGN-01** (strength; strength): C22 says "MAY ONLY PARK there during the times posted"; gold says "MAY PARK ... for no longer than any time limit".
  - gold: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
  - C22 (PARK-SIGN-01): WHEN in the area between permissive parking signs (a green circle around a P), the DRIVER MAY ONLY PARK there during the times posted.
- **PARK-DOOR-03** (condition; conditions and exceptions): C32 applies to "the PARKED vehicle"; gold applies to "the stopped vehicle", including stops to load passengers.
  - gold: WHEN a door of the stopped vehicle needs to be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.
  - C32 (PARK-DOOR-04): WHEN a door of the PARKED vehicle must be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.
- **PARK-PAR-02** (exception; conditions and exceptions): C34 exception is just "one-way road"; gold requires "one-way road AND no signs say otherwise".
  - gold: WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise.
  - C34 (PARK-PAR-02): WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road.
- **PARK-PAR-10** (exception; conditions and exceptions): C37 says "signal the intention to pull over" with no exception; gold adds "UNLESS vehicles are waiting to enter".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
  - C37 (PARK-PAR-05): WHEN about to pull over to PARALLEL PARK, the DRIVER MUST check the traffic beside and behind, signal the intention to pull over and stop, check the mirror before slowing down and check the blind spot before pulling into position.
- **PARK-SEC-01** (exception; conditions and exceptions): C42 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C42 (PARK-SEC-01): WHEN properly PARKED, including on a hill, the DRIVER MUST set the parking brake and move the gear selector into park, or shift into first or reverse gear if the vehicle has a manual transmission.
- **PARK-RS-01** (action; faithfulness): C46 omits gold's "scan the road for traffic approaching from the front and rear".
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C46 (PARK-RS-01): WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, and scan for signs to see whether the stop is legal.
- **PARK-RS-12** (condition; conditions and exceptions): C48 applies steering and slowing only "where there is a curb"; gold applies to every ROADSIDE STOP.
  - gold: WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.
  - C48 (PARK-RS-03): WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST steer to the side, steadily reducing speed, and stop parallel to the curb and not more than about 30 centimetres from it.
- **PARK-OUT-08** (action; faithfulness): C57 says "release the parking brake and move the gear selector"; gold also requires "turn on the engine".
  - gold: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
  - C57 (PARK-OUT-02): WHEN pulling out from a ROADSIDE STOP or a parking space, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.
- **PARK-COND-04** (condition; conditions and exceptions): C63 covers "visibility is decreasing rapidly in ... blowing snow"; gold also covers whiteouts and visibility "near zero".
  - gold: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
  - C63 (PARK-COND-02): WHEN the fog is too dense to continue OR visibility is decreasing rapidly in fog or blowing snow, the DRIVER MUST pull completely off the road into a safe parking area if possible, and wait for conditions to improve.

## Conflicting extracted rules (0)


## Missing gold rules (22)

- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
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

## Out of scope (2)

- C5 (PARK-GEN-05): WHEN driving in low light, the DRIVER MUST NOT use parking lights instead of headlights. — parking lights while driving are out of scope per scope notes
- C62 (PARK-COND-01): WHEN the DRIVER has any warning sign of serious drowsiness, the DRIVER MUST pull off the road, PARK in a safe, secure place such as a well-lit rest stop or truck stop on a busy road, lock the doors, roll up the windows and take a nap. — triggered by the driver's drowsiness, a human state

## Extra (no gold equivalent) (2)

- C2 (PARK-GEN-02): WHEN choosing where to PARK, the DRIVER SHOULD be aware that not all parking by-laws are posted on signs.
- C30 (PARK-DOOR-02): WHEN opening the driver's door of a PARKED vehicle, the DRIVER SHOULD use the DUTCH REACH.

## Covered gold rules (55)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C4
- PARK-LOC-03 ← C9
- PARK-LOC-04 ← C10
- PARK-LOC-05 ← C11
- PARK-LOC-06 ← C12
- PARK-LOC-07 ← C13
- PARK-LOC-08 ← C14
- PARK-LOC-09 ← C15
- PARK-LOC-10 ← C16
- PARK-LOC-11 ← C17
- PARK-LOC-12 ← C18
- PARK-LOC-13 ← C19
- PARK-LOC-14 ← C20
- PARK-LOC-15 ← C21
- PARK-SIGN-02 ← C23
- PARK-SIGN-03 ← C24
- PARK-SIGN-04 ← C25
- PARK-ACC-01 ← C26
- PARK-ACC-02 ← C27
- PARK-ACC-03 ← C28
- PARK-DOOR-01 ← C29
- PARK-DOOR-02 ← C31
- PARK-PAR-01 ← C33
- PARK-PAR-03 ← C35
- PARK-PAR-04 ← C36
- PARK-PAR-05 ← C37
- PARK-PAR-06 ← C38
- PARK-PAR-07 ← C39
- PARK-PAR-08 ← C40
- PARK-PAR-09 ← C41
- PARK-HILL-01 ← C43
- PARK-HILL-02 ← C44
- PARK-HILL-03 ← C45
- PARK-RS-02 ← C47
- PARK-RS-03 ← C48
- PARK-RS-04 ← C49
- PARK-RS-05 ← C50
- PARK-RS-06 ← C51
- PARK-RS-07 ← C52
- PARK-RS-08 ← C53
- PARK-RS-09 ← C54
- PARK-RS-10 ← C55
- PARK-RS-11 ← C47
- PARK-OUT-01 ← C56
- PARK-OUT-02 ← C57
- PARK-OUT-03 ← C58
- PARK-OUT-04 ← C59
- PARK-OUT-05 ← C60
- PARK-OUT-06 ← C61
- PARK-OUT-07 ← C61
- PARK-OUT-09 ← C59
- PARK-COND-01 ← C63
- PARK-COND-02 ← C64
- PARK-COND-03 ← C65

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | PARK |
| STAND | STAND |
| TRAVELLED PART OF THE ROAD | TRAVELLED PART OF THE ROAD |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| HAZARD LIGHTS | HAZARD LIGHTS |
| DUTCH REACH | (no gold equivalent) |
