# Semantic match: mto_parking_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_parking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 60 covered, 11 partial, 19 missing |
| Extracted rules (73) | 68 match, 0 conflict, 0 duplicate, 2 out of scope, 3 extra |

## Partial gold rules (11)

- **PARK-GEN-02** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C2 (PARK-GEN-02): WHEN the DRIVER has parked the vehicle, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door.
- **PARK-LOC-01** (exception; conditions and exceptions): C8 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C8 (PARK-LOC-01): WHEN the DRIVER parks, the DRIVER MUST NOT park on the travelled part of a road.
- **PARK-LOC-02** (exception; conditions and exceptions): C9 lacks gold's exceptions "UNLESS an EMERGENCY VEHICLE is approaching OR ... watch an animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C9 (PARK-LOC-02): WHEN the DRIVER must stop for some reason, the DRIVER MUST drive off the road onto the shoulder.
- **PARK-ACC-01** (exception; conditions and exceptions): C26 requires permit "displayed in the windshield"; gold says "displayed in the vehicle".
  - gold: WHEN at a parking space designated for people with disabilities, the DRIVER MUST NOT PARK there, UNLESS a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle.
  - C26 (PARK-ACC-01): WHEN a parking space is designated for people with disabilities, the DRIVER MUST NOT park in it, UNLESS an ACCESSIBLE PARKING PERMIT belonging to the DRIVER or one of the DRIVER's passengers is displayed in the windshield of the vehicle.
- **PARK-ACC-02** (exception; conditions and exceptions): C27 exception only needs the permit; gold also requires "the stop is to pick up or drop off passengers with disabilities".
  - gold: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
  - C27 (PARK-ACC-02): WHEN a curb area is reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stand or stop there, UNLESS an ACCESSIBLE PARKING PERMIT belonging to the DRIVER or one of the DRIVER's passengers is displayed in the vehicle.
- **PARK-ACC-03** (condition; conditions and exceptions): C28 requires permit "on the dashboard or turned-down sun visor"; gold says "displayed in the vehicle".
  - gold: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
  - C28 (PARK-ACC-03): WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed on the dashboard or turned-down sun visor, the DRIVER MAY park, stand or stop the vehicle in designated disabled parking, standing and stopping areas.
- **PARK-PAR-05** (action; faithfulness): C33 checks traffic and blind spot but omits gold's "check the mirror before slowing down".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
  - C33 (PARK-PAR-05): WHEN the DRIVER is about to pull over to PARALLEL PARK, the DRIVER MUST check the traffic beside and behind, check the blind spot, and signal the wish to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the stopping point, in which case the DRIVER waits until past those entrances before signalling.
- **PARK-SEC-01** (exception; conditions and exceptions): C40 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C40 (PARK-PAR-12): WHEN the vehicle is properly parked, the DRIVER MUST set the parking brake and move the gear selector into park, or shift into first or reverse gear if the vehicle has a manual transmission.
  - C44 (PARK-HILL-04): WHEN parking on a hill, the DRIVER MUST set the parking brake and move the gear selector into park, or shift into first or reverse gear if the vehicle has a manual transmission.
- **PARK-OUT-08** (action; faithfulness): C57 releases brake and selects gear but omits gold's "turn on the engine".
  - gold: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
  - C57 (PARK-OUT-02): WHEN the DRIVER is pulling out from a ROADSIDE STOP or parking space, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.
- **PARK-COND-04** (strength; strength): C66 says "SHOULD try to pull off the road"; gold says "MUST look for an opportunity to pull off".
  - gold: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
  - C66 (PARK-HAZ-05): WHEN driving in blowing snow or a whiteout AND visibility is near zero OR decreasing rapidly, the DRIVER SHOULD try to pull off the road into a safe parking area and wait for conditions to improve.
- **PARK-COND-05** (action; faithfulness): C70 omits gold's "turn off the ignition and not drive away".
  - gold: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
  - C70 (PARK-HAZ-09): WHEN the gas pedal sticks AND lifting it with the foot does not work, the DRIVER MUST turn on the hazard lights, shift to neutral and stop as soon as the DRIVER safely can, preferably off the road.

## Conflicting extracted rules (0)


## Missing gold rules (19)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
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

- C7 (PARK-GEN-07): WHEN the DRIVER has one of the warning signs of serious drowsiness, the DRIVER MUST pull off the road and park the vehicle in a safe, secure place. — triggered by the driver's drowsiness, a human state
- C22 (PARK-DOOR-02): WHEN the DRIVER opens the driver's door of a parked vehicle, the DRIVER SHOULD use the DUTCH REACH. — which hand opens the door is a human-only action

## Extra (no gold equivalent) (3)

- C4 (PARK-GEN-04): WHEN the vehicle is parked for more than 10 seconds, the DRIVER SHOULD turn off the vehicle.
- C39 (PARK-PAR-11): WHEN the DRIVER PARALLEL PARKs where there is no curb, the DRIVER MUST park off the travelled part of the road.
- C46 (PARK-RSS-02): WHEN the DRIVER intends to make a ROADSIDE STOP, the DRIVER SHOULD make the stop when there is a 150-metre gap in traffic in both directions.

## Covered gold rules (60)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C3
- PARK-LOC-03 ← C10
- PARK-LOC-04 ← C11
- PARK-LOC-05 ← C12
- PARK-LOC-06 ← C13
- PARK-LOC-07 ← C14
- PARK-LOC-08 ← C15
- PARK-LOC-09 ← C16
- PARK-LOC-10 ← C17
- PARK-LOC-11 ← C18
- PARK-LOC-12 ← C5, C6
- PARK-LOC-13 ← C68
- PARK-LOC-14 ← C69
- PARK-LOC-15 ← C62, C65
- PARK-LOC-16 ← C20
- PARK-LOC-17 ← C19
- PARK-DOOR-01 ← C21
- PARK-DOOR-02 ← C23, C24
- PARK-DOOR-03 ← C25
- PARK-PAR-01 ← C29
- PARK-PAR-02 ← C30
- PARK-PAR-03 ← C31
- PARK-PAR-04 ← C32
- PARK-PAR-06 ← C34
- PARK-PAR-07 ← C35
- PARK-PAR-08 ← C36, C37
- PARK-PAR-09 ← C37, C38
- PARK-PAR-10 ← C33
- PARK-PAR-11 ← C33
- PARK-HILL-01 ← C41
- PARK-HILL-02 ← C42
- PARK-HILL-03 ← C43
- PARK-RS-01 ← C45
- PARK-RS-02 ← C48
- PARK-RS-03 ← C49
- PARK-RS-04 ← C50
- PARK-RS-05 ← C51
- PARK-RS-06 ← C52
- PARK-RS-07 ← C53
- PARK-RS-08 ← C54
- PARK-RS-09 ← C55
- PARK-RS-10 ← C47
- PARK-RS-11 ← C48
- PARK-RS-12 ← C49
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
- PARK-COND-03 ← C67
- PARK-COND-06 ← C71
- PARK-COND-07 ← C70
- PARK-COND-08 ← C72
- PARK-COND-09 ← C73

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DUTCH REACH | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
| FREEWAY | (no gold equivalent) |
