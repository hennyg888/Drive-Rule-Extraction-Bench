# Semantic match: mto_parking_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 74 covered, 9 partial, 7 missing |
| Extracted rules (89) | 73 match, 0 conflict, 1 duplicate, 6 out of scope, 9 extra |

## Partial gold rules (9)

- **PARK-GEN-02** (exception; conditions and exceptions): C26 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C26 (PARK-VEH-06): WHEN leaving the vehicle after parking, the DRIVER MUST turn off the ignition and lights, remove the key and lock the vehicle.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-LOC-02): WHEN parking along a road, the DRIVER MUST NOT park on the travelled part of the road.
- **PARK-LOC-02** (exception; conditions and exceptions): C3 has no exceptions; gold excludes "EMERGENCY VEHICLE is approaching OR ... watch an animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C3 (PARK-LOC-03): WHEN a roadside stop is necessary, the DRIVER MUST drive off the travelled part of the road onto the shoulder.
- **PARK-LOC-17** (condition; conditions and exceptions): C54 only bars "start across unless there is enough room"; gold says "SHOULD NOT stop in the middle of the tracks" whenever crossing.
  - gold: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
  - C54 (PARK-SPEC-01): WHEN approaching a railway crossing, the DRIVER SHOULD NOT start across unless there is enough room to clear all the tracks without stopping on them.
- **PARK-DOOR-02** (action; faithfulness): C23 says "checking behind ... check for passing cyclists"; gold also requires to "check the mirrors and blind spots".
  - gold: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
  - C23 (PARK-VEH-03): WHEN about to open a door of a parked vehicle, the OCCUPANT MUST NOT open the door before checking behind and making sure it will not endanger any person or vehicle or interfere with traffic, taking extra care to check for passing cyclists.
- **PARK-SEC-01** (condition; conditions and exceptions): C36/C40 apply only to "final parallel parking position" and "parking on a hill"; gold applies whenever "properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C36 (PARK-PARA-07): WHEN the vehicle is in its final parallel parking position, the DRIVER MUST set the parking brake and select park in an automatic vehicle or first or reverse gear in a manual vehicle.
  - C40 (PARK-HILL-04): WHEN parking on a hill, the DRIVER MUST set the parking brake and select park in an automatic vehicle or first or reverse gear in a manual vehicle.
- **PARK-COND-04** (strength; strength): C70 says "SHOULD look for an opportunity to pull off"; gold says "MUST look for an opportunity to pull off".
  - gold: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
  - C70 (PARK-SPEC-17): WHEN driving in blowing snow or a whiteout AND visibility is near zero or decreasing rapidly, the DRIVER SHOULD look for an opportunity to pull off the road into a safe parking area and wait for conditions to improve.
- **PARK-COND-05** (action; faithfulness): C71 omits gold's "turn off the ignition and not drive away" after stopping.
  - gold: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
  - C71 (PARK-SPEC-18): WHEN the accelerator remains stuck after trying to lift it with the foot, the DRIVER MUST turn on the hazard lights, shift to neutral and stop as soon as safely possible, preferably off the road.
- **PARK-PULL-07** (strength; strength): C66 says "SHOULD stop ... on the shoulder where possible"; gold says "MUST bring the vehicle to a safe stop on the shoulder".
  - gold: WHEN the vehicle is being pulled over by a police officer or other enforcement officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS the officer directs the DRIVER to stop elsewhere OR the DRIVER turns and stops on a side street with less traffic in the immediate vicinity.
  - C66 (PARK-SPEC-13): WHEN a police or other enforcement officer signals the driver to pull over, the DRIVER SHOULD stop outside the traffic lanes, on the shoulder where possible or on an immediately nearby side street with less traffic, UNLESS the officer directs a different stopping location.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-PULL-05: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
- PARK-PULL-12: WHEN in an intersection AND preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.

## Duplicates (1)

- C45 (PARK-ROAD-05): WHEN positioning the vehicle at a short roadside stop, the DRIVER SHOULD NOT stop more than about 30 centimetres from the curb or road edge. — repeats C79's 30 cm limit at the weaker SHOULD strength

## Out of scope (6)

- C21 (PARK-VEH-01): WHEN reversing during a parking manoeuvre, the DRIVER MAY remove the seatbelt to turn and see properly. — seatbelt removal to turn and look is a human task, not parking
- C22 (PARK-VEH-02): WHEN the seatbelt was removed to reverse during a parking manoeuvre AND the vehicle is about to move forward, the DRIVER MUST refasten the seatbelt before moving forward. — refastening the seatbelt is a human task, not parking
- C24 (PARK-VEH-04): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD use the DUTCH REACH. — Dutch reach is a hand technique only a human can carry out
- C59 (PARK-SPEC-06): WHEN experiencing a warning sign of serious drowsiness while driving, the DRIVER MUST pull off the road and park in a safe, secure place, using a well-lit rest stop or truck stop on a busy road. — triggered by the driver's drowsiness, a human state
- C88 (PARK-SNOW-01): WHEN a stop on the trail is necessary, the DRIVER of a snowmobile MUST choose a location where the snowmobile will be visible and pull over as far to the right as possible. — snowmobile stopping on trails is out of scope per scope notes
- C89 (PARK-SNOW-02): WHEN stopping on a trail while riding in a group, the DRIVER of a snowmobile SHOULD park in single file and leave the snowmobile running at night to remain visible. — snowmobile stopping on trails is out of scope per scope notes

## Extra (no gold equivalent) (9)

- C16 (PARK-ACCS-01): WHEN displaying an ACCESSIBLE PARKING PERMIT for a person travelling in the vehicle, the DRIVER MAY display the permit on the dashboard or turned-down sun visor with its display side clearly visible from outside.
- C17 (PARK-ACCS-02): WHEN the vehicle carries the holder of an unexpired Disabled Person Parking Permit, the DRIVER MAY continue to use that permit until it expires.
- C18 (PARK-ACCS-03): WHEN using an accessible traveller permit to leave the vehicle parked at an Ontario airport, the DRIVER MUST display the traveller permit on the dashboard or sun visor with the regular permit travelling with its holder.
- C29 (PARK-VEH-09): WHEN the vehicle is parked for more than 10 seconds, the DRIVER SHOULD turn off the vehicle.
- C61 (PARK-SPEC-08): WHEN a call or text needs to be made or answered during a trip, the DRIVER SHOULD carefully pull over to a safe area before doing so.
- C77 (PARK-SPEC-24): WHEN holding up a line of traffic, the DRIVER towing a trailer MUST signal, pull over and let the other vehicles pass.
- C82 (PARK-TEST-05): WHEN setting up to reverse into a parallel parking space, the DRIVER taking the Level Two road test MUST stop parallel to the real or imaginary parked vehicle ahead of the space, leaving at least 60 centimetres between vehicles, with the vehicle completely in front of the empty space.
- C85 (PARK-TEST-08): WHEN parallel parking where there is no curb, the DRIVER taking the Level Two road test MUST park off the travelled part of the road.
- C86 (PARK-TEST-09): WHEN finishing a parallel park in a manual vehicle, the DRIVER taking the Level Two road test MUST set the parking brake and select neutral if leaving the engine running or low or reverse gear if turning the engine off.

## Covered gold rules (74)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C27
- PARK-LOC-03 ← C4
- PARK-LOC-04 ← C5
- PARK-LOC-05 ← C6
- PARK-LOC-06 ← C7
- PARK-LOC-07 ← C8
- PARK-LOC-08 ← C9
- PARK-LOC-09 ← C9
- PARK-LOC-10 ← C10
- PARK-LOC-11 ← C11
- PARK-LOC-12 ← C60
- PARK-LOC-13 ← C74
- PARK-LOC-14 ← C58
- PARK-LOC-15 ← C67, C69
- PARK-LOC-18 ← C55
- PARK-SIGN-01 ← C12
- PARK-SIGN-02 ← C13
- PARK-SIGN-03 ← C14
- PARK-SIGN-04 ← C15
- PARK-ACC-01 ← C19
- PARK-ACC-02 ← C20
- PARK-DOOR-01 ← C23
- PARK-DOOR-03 ← C25
- PARK-PAR-01 ← C30
- PARK-PAR-02 ← C31
- PARK-PAR-03 ← C32
- PARK-PAR-04 ← C33
- PARK-PAR-05 ← C33, C80
- PARK-PAR-06 ← C33
- PARK-PAR-07 ← C83
- PARK-PAR-08 ← C34, C35
- PARK-PAR-09 ← C84
- PARK-PAR-10 ← C81
- PARK-PAR-11 ← C81
- PARK-HILL-01 ← C37
- PARK-HILL-02 ← C38
- PARK-HILL-03 ← C39
- PARK-RS-01 ← C41, C78
- PARK-RS-02 ← C42
- PARK-RS-03 ← C44, C79
- PARK-RS-04 ← C79
- PARK-RS-05 ← C46
- PARK-RS-06 ← C47
- PARK-RS-07 ← C48
- PARK-RS-08 ← C49
- PARK-RS-10 ← C78
- PARK-RS-11 ← C43
- PARK-RS-12 ← C44
- PARK-OUT-01 ← C28
- PARK-OUT-02 ← C50
- PARK-OUT-03 ← C50
- PARK-OUT-04 ← C51
- PARK-OUT-05 ← C52, C87
- PARK-OUT-06 ← C53
- PARK-OUT-07 ← C87
- PARK-OUT-08 ← C87
- PARK-OUT-09 ← C87
- PARK-COND-01 ← C68
- PARK-COND-02 ← C68
- PARK-COND-03 ← C73
- PARK-COND-06 ← C72
- PARK-COND-07 ← C71
- PARK-COND-08 ← C75
- PARK-COND-09 ← C76
- PARK-PULL-01 ← C62
- PARK-PULL-02 ← C62
- PARK-PULL-03 ← C64
- PARK-PULL-04 ← C63
- PARK-PULL-06 ← C65
- PARK-PULL-08 ← C63
- PARK-PULL-09 ← C66
- PARK-PULL-10 ← C56
- PARK-PULL-11 ← C57

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OCCUPANT | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARK | PARALLEL PARKING |
| BLIND SPOT | (no gold equivalent) |
| DUTCH REACH | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
