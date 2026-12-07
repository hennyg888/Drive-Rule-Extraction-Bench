# Semantic match: mto_parking_no-images_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 74 covered, 7 partial, 9 missing |
| Extracted rules (96) | 78 match, 0 conflict, 1 duplicate, 5 out of scope, 12 extra |

## Partial gold rules (7)

- **PARK-GEN-02** (exception; conditions and exceptions): C22 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C22 (PARK-SEC-01): WHEN after parking the vehicle, the DRIVER MUST turn off the ignition and lights, remove the key and lock the door.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-LOC-02): WHEN choosing where to park, the DRIVER MUST NOT park on the travelled part of the road.
- **PARK-LOC-02** (exception; conditions and exceptions): C3 omits gold's exceptions for "EMERGENCY VEHICLE is approaching" and "fog, blowing snow or a whiteout".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C3 (PARK-LOC-03): WHEN a stop at the side of the road is necessary, the DRIVER MUST drive off the travelled part of the road onto the shoulder to stop.
- **PARK-ACC-02** (exception; conditions and exceptions): C17 allows any stop with a permit; gold also requires "the stop is to pick up or drop off passengers with disabilities".
  - gold: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
  - C17 (PARK-ACC-05): WHEN a curb area is reserved for picking up or dropping off passengers with disabilities, the DRIVER MUST NOT stand or stop in the curb area, UNLESS an ACCESSIBLE PARKING PERMIT belonging to the driver or a passenger is displayed in the windshield.
- **PARK-SEC-01** (condition; conditions and exceptions): C30 and C34 apply only "after PARALLEL PARKING" or "on a hill"; gold applies whenever "the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C30 (PARK-PARA-06): WHEN the vehicle is properly positioned after PARALLEL PARKING, the DRIVER MUST set the parking brake and select park in an automatic vehicle or first or reverse gear in a manual vehicle.
  - C34 (PARK-HILL-04): WHEN parking on a hill, the DRIVER MUST set the parking brake and select park in an automatic vehicle or first or reverse gear in a manual vehicle.
- **PARK-PULL-06** (exception; conditions and exceptions): C62 adds "UNLESS the officer directs the driver to a different stopping location"; gold states no exception.
  - gold: WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop.
  - C62 (PARK-PULL-01): WHEN a police officer signals the driver to pull over, the DRIVER MUST pull over as far to the right as is safe and come to a complete stop, UNLESS the officer directs the driver to a different stopping location.
- **PARK-PULL-08** (condition; conditions and exceptions): C66 applies only "when pulling over to clear the way"; gold forbids driving on or blocking the shoulder whenever an emergency vehicle approaches on a freeway.
  - gold: WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder.
  - C66 (PARK-PULL-05): WHEN pulling over to clear the way for an approaching emergency vehicle, the DRIVER MUST NOT move onto or stop on the shoulder, UNLESS an enforcement officer is directing the driver to pull over.

## Conflicting extracted rules (0)


## Missing gold rules (9)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PULL-05: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.

## Duplicates (1)

- C38 (PARK-STOP-04): WHEN positioning the vehicle for a ROADSIDE STOP, the DRIVER SHOULD NOT stop more than about 30 centimetres from the curb or road edge. — repeats C83's 30 cm limit at the weaker SHOULD strength

## Out of scope (5)

- C20 (PARK-DOOR-03): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD use the DUTCH REACH. — hand technique for opening the door, only a human can do
- C53 (PARK-HAZ-04): WHEN a warning sign of serious drowsiness is present while driving, the DRIVER MUST pull off the road and park in a safe, secure place, using a well-lit rest stop or truck stop on a busy road. — triggered by the driver's drowsiness, a human state
- C82 (PARK-TEST-02): WHEN slowing for a ROADSIDE STOP or PARALLEL PARKING, the TEST DRIVER of a manual vehicle MUST NOT coast with a foot on the clutch pedal. — coasting and clutch use are out of scope per scope notes
- C95 (PARK-TRAIL-01): WHEN a stop on a snowmobile trail is necessary, the SNOWMOBILE DRIVER MUST choose a location where the snowmobile will be visible and pull over as far to the right as possible. — snowmobile stopping on trails is out of scope
- C96 (PARK-TRAIL-02): WHEN parking snowmobiles on a trail while riding in a group, the SNOWMOBILE DRIVER SHOULD park in single file and leave the snowmobiles running to remain visible at night. — snowmobile parking on trails is out of scope

## Extra (no gold equivalent) (12)

- C13 (PARK-ACC-01): WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle, the DRIVER MAY display the permit on the dashboard or turned-down sun visor.
- C14 (PARK-ACC-02): WHEN the old Disabled Person Parking Permit has not expired, the PERMIT HOLDER MAY continue to use that permit.
- C15 (PARK-ACC-03): WHEN leaving the vehicle parked at an Ontario airport using a TRAVELLER PERMIT, the PERMIT HOLDER MUST place the TRAVELLER PERMIT on the dashboard or sun visor and take the regular permit along.
- C24 (PARK-SEC-03): WHEN parked for more than 10 seconds, the DRIVER SHOULD turn off the vehicle.
- C56 (PARK-HAZ-07): WHEN a call or text needs to be made or answered during the trip, the DRIVER SHOULD carefully pull over to a safe area before making or answering it.
- C71 (PARK-BRK-01): WHEN the vehicle has been brought to a stop after brake failure, the DRIVER MUST NOT drive away.
- C79 (PARK-BRK-09): WHEN involved in a collision with no injuries AND the vehicles cannot be moved off the road, the DRIVER MUST set up warning signals or flares far enough away to give approaching traffic time to slow down or stop.
- C80 (PARK-BRK-10): WHEN towing a trailer AND holding up a line of traffic, the DRIVER MUST signal, pull over and let the other vehicles pass.
- C85 (PARK-TEST-05): WHEN lining up to reverse into a PARALLEL PARKING space during a road test, the TEST DRIVER MUST stop beside the real or imaginary parked vehicle ahead of the space with at least 60 centimetres between the vehicles and with the test vehicle completely in front of the space.
- C89 (PARK-TEST-09): WHEN performing PARALLEL PARKING during a road test AND there is no curb, the TEST DRIVER MUST park off the travelled part of the road.
- C90 (PARK-TEST-10): WHEN the vehicle has been positioned in the PARALLEL PARKING space during a road test, the TEST DRIVER MUST set the parking brake and select park in an automatic vehicle, or select neutral in a manual vehicle if leaving the engine on and low or reverse gear if turning it off.
- C94 (PARK-TEST-14): WHEN making the initial roadside stop for an examiner-directed three-point turn, the TEST DRIVER MUST stop parallel to and no more than 30 centimetres from the curb, or stop as far as possible off the travelled part of the road if there is no curb.

## Covered gold rules (74)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C23
- PARK-LOC-03 ← C4
- PARK-LOC-04 ← C5
- PARK-LOC-05 ← C6
- PARK-LOC-06 ← C7
- PARK-LOC-07 ← C8
- PARK-LOC-08 ← C9
- PARK-LOC-09 ← C10
- PARK-LOC-10 ← C11
- PARK-LOC-11 ← C12
- PARK-LOC-12 ← C54, C55
- PARK-LOC-13 ← C76
- PARK-LOC-14 ← C52
- PARK-LOC-15 ← C59, C61
- PARK-LOC-17 ← C50
- PARK-LOC-18 ← C51
- PARK-ACC-01 ← C16
- PARK-DOOR-01 ← C19
- PARK-DOOR-02 ← C18
- PARK-DOOR-03 ← C21
- PARK-PAR-01 ← C25
- PARK-PAR-02 ← C26
- PARK-PAR-03 ← C26
- PARK-PAR-04 ← C27
- PARK-PAR-05 ← C28, C84
- PARK-PAR-06 ← C28
- PARK-PAR-07 ← C86
- PARK-PAR-08 ← C29
- PARK-PAR-09 ← C87, C88
- PARK-PAR-10 ← C28, C84
- PARK-PAR-11 ← C84
- PARK-HILL-01 ← C31
- PARK-HILL-02 ← C32
- PARK-HILL-03 ← C33
- PARK-RS-01 ← C35, C81
- PARK-RS-02 ← C36
- PARK-RS-03 ← C37, C83
- PARK-RS-04 ← C83
- PARK-RS-05 ← C39
- PARK-RS-06 ← C40
- PARK-RS-07 ← C41
- PARK-RS-08 ← C42
- PARK-RS-09 ← C43
- PARK-RS-10 ← C81
- PARK-RS-11 ← C36
- PARK-RS-12 ← C37
- PARK-OUT-01 ← C44
- PARK-OUT-02 ← C45
- PARK-OUT-03 ← C46
- PARK-OUT-04 ← C47
- PARK-OUT-05 ← C48, C93
- PARK-OUT-06 ← C49
- PARK-OUT-07 ← C93
- PARK-OUT-08 ← C91
- PARK-OUT-09 ← C92
- PARK-COND-01 ← C57
- PARK-COND-02 ← C58
- PARK-COND-03 ← C75
- PARK-COND-04 ← C60
- PARK-COND-05 ← C72, C73
- PARK-COND-06 ← C74
- PARK-COND-07 ← C72
- PARK-COND-08 ← C77
- PARK-COND-09 ← C78
- PARK-PULL-01 ← C64
- PARK-PULL-02 ← C64
- PARK-PULL-03 ← C65
- PARK-PULL-04 ← C66
- PARK-PULL-07 ← C67, C63
- PARK-PULL-09 ← C67
- PARK-PULL-10 ← C68
- PARK-PULL-11 ← C69
- PARK-PULL-12 ← C70

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| TRAVELLER PERMIT | (no gold equivalent) |
| PERMIT HOLDER | (no gold equivalent) |
| DUTCH REACH | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| SNOWMOBILE DRIVER | (no gold equivalent) |
| TEST DRIVER | DRIVER |
