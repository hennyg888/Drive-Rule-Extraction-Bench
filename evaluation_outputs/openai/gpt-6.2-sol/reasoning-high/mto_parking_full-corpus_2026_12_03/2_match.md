# Semantic match: mto_parking_full-corpus_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_parking_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 71 covered, 15 partial, 4 missing |
| Extracted rules (102) | 72 match, 0 conflict, 1 duplicate, 12 out of scope, 17 extra |

## Partial gold rules (15)

- **PARK-GEN-02** (exception; conditions and exceptions): C12 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C12 (PARK-BASE-12): WHEN leaving a parked vehicle, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the vehicle.
  - C45 (PARK-HILL-04): WHEN securing a vehicle parked on a hill, the DRIVER MUST set the parking brake, select park in an automatic vehicle or first or reverse gear in a manual vehicle, turn off the engine, remove the key, check for traffic before opening the door and lock the vehicle.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-BASE-02): WHEN parking along a road, the DRIVER MUST NOT park on the travelled part of the road.
- **PARK-LOC-02** (exception; conditions and exceptions): C3 has no exceptions; gold excepts "an EMERGENCY VEHICLE is approaching OR ... watch an animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C3 (PARK-BASE-03): WHEN needing to make a ROADSIDE STOP on a road with a shoulder, the DRIVER MUST drive off the travelled part of the road onto the shoulder.
- **PARK-LOC-17** (condition; conditions and exceptions): C65 applies only "when there is not enough room beyond the tracks"; gold says generally "SHOULD NOT stop in the middle of the tracks".
  - gold: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
  - C65 (PARK-LOC-02): WHEN approaching a railway crossing AND there is not enough room beyond the tracks to clear them completely, the DRIVER SHOULD NOT begin crossing and risk stopping on the tracks.
- **PARK-PAR-05** (condition; conditions and exceptions): Mirror and blind-spot checks appear only in C36 "during a road test"; gold applies "WHEN about to pull over for PARALLEL PARKING".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
  - C32 (PARK-PARA-04): WHEN preparing for PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST choose a space about one and a half times the vehicle's length, check traffic beside and behind the vehicle, signal, then pull alongside the vehicle ahead of the space with about 1 metre between the vehicles and stop with the rear bumpers aligned.
  - C36 (PARK-TEST-01): WHEN approaching a space for PARALLEL PARKING during a road test, the DRIVER MUST check the mirror for traffic behind before slowing, check the blind spot before pulling into position, and signal before slowing or wait to signal until after passing intervening side roads or driveways where vehicles are waiting to enter.
- **PARK-PAR-07** (condition; conditions and exceptions): C39 applies only "during a road test"; gold applies whenever "about to reverse into a parallel-parking space".
  - gold: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
  - C39 (PARK-TEST-04): WHEN about to reverse into a space for PARALLEL PARKING during a road test, the DRIVER MUST look all around the vehicle, check the mirrors and both blind spots, and wait to reverse until the way is clear or traffic has stopped to let the vehicle park.
- **PARK-PAR-09** (condition; conditions and exceptions): C40 applies only "during a road test"; gold applies whenever "entering a parallel-parking space".
  - gold: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
  - C40 (PARK-TEST-05): WHEN entering a space for PARALLEL PARKING during a road test, the DRIVER MUST reverse toward the curb, steer to line up with it when about halfway into the space, and adjust forward or backward as needed to fit within the pavement markings or leave room for adjacent vehicles to pull out, without hitting the curb or touching another vehicle.
- **PARK-PAR-10** (condition; conditions and exceptions): C36 signal timing applies only "during a road test"; gold applies whenever "about to pull over for PARALLEL PARKING".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
  - C36 (PARK-TEST-01): WHEN approaching a space for PARALLEL PARKING during a road test, the DRIVER MUST check the mirror for traffic behind before slowing, check the blind spot before pulling into position, and signal before slowing or wait to signal until after passing intervening side roads or driveways where vehicles are waiting to enter.
- **PARK-PAR-11** (condition; conditions and exceptions): C36 delayed signalling applies only "during a road test"; gold applies to all parallel parking.
  - gold: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C36 (PARK-TEST-01): WHEN approaching a space for PARALLEL PARKING during a road test, the DRIVER MUST check the mirror for traffic behind before slowing, check the blind spot before pulling into position, and signal before slowing or wait to signal until after passing intervening side roads or driveways where vehicles are waiting to enter.
- **PARK-SEC-01** (condition; conditions and exceptions): C34 and C45 cover only "after PARALLEL PARKING" and hill parking; gold applies whenever "the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C34 (PARK-PARA-06): WHEN the vehicle is properly positioned after PARALLEL PARKING, the DRIVER MUST set the parking brake and select park in an automatic vehicle or first or reverse gear in a manual vehicle.
  - C45 (PARK-HILL-04): WHEN securing a vehicle parked on a hill, the DRIVER MUST set the parking brake, select park in an automatic vehicle or first or reverse gear in a manual vehicle, turn off the engine, remove the key, check for traffic before opening the door and lock the vehicle.
- **PARK-RS-01** (condition; conditions and exceptions): Sign check and front-and-rear scan only in C56 "during a road test"; gold requires them for every ROADSIDE STOP.
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C49 (PARK-STOP-04): WHEN preparing for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot before slowing down to see when the way is clear.
  - C56 (PARK-STOP-11): WHEN preparing for a ROADSIDE STOP during a road test, the DRIVER MUST check the mirrors and signs before slowing, scan for approaching traffic in front and behind, and check the right blind spot just before pulling over if traffic or pedestrians could overtake on the right.
- **PARK-RS-03** (strength; strength): C52 says "SHOULD stop no more than about 30 centimetres" generally (MUST only in road test); gold says "MUST".
  - gold: WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres from it.
  - C51 (PARK-STOP-06): WHEN pulling in for a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reduce speed and stop parallel to the curb or the edge of the road.
  - C52 (PARK-STOP-07): WHEN positioning the vehicle for a ROADSIDE STOP, the DRIVER SHOULD stop no more than about 30 centimetres from the curb or edge of the road.
  - C58 (PARK-STOP-13): WHEN positioning the vehicle for a ROADSIDE STOP during a road test, the DRIVER MUST stop parallel to and no more than about 30 centimetres from the curb, or stop as far as possible off the travelled part of the road if there is no curb.
- **PARK-RS-04** (condition; conditions and exceptions): C58 applies "as far as possible off" only "during a road test"; gold applies to every ROADSIDE STOP without a curb.
  - gold: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
  - C58 (PARK-STOP-13): WHEN positioning the vehicle for a ROADSIDE STOP during a road test, the DRIVER MUST stop parallel to and no more than about 30 centimetres from the curb, or stop as far as possible off the travelled part of the road if there is no curb.
- **PARK-RS-10** (condition; conditions and exceptions): C56 right blind-spot check applies only "during a road test"; gold applies to every ROADSIDE STOP.
  - gold: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
  - C56 (PARK-STOP-11): WHEN preparing for a ROADSIDE STOP during a road test, the DRIVER MUST check the mirrors and signs before slowing, scan for approaching traffic in front and behind, and check the right blind spot just before pulling over if traffic or pedestrians could overtake on the right.
- **PARK-OUT-08** (condition; conditions and exceptions): C63 applies only "during a road test" and "AND the engine is off"; gold applies whenever moving back from a parallel-parking space.
  - gold: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
  - C63 (PARK-JOIN-05): WHEN preparing during a road test to leave a ROADSIDE STOP or a parallel parking space AND the engine is off, the DRIVER MUST start the engine before releasing the parking brake and selecting the gear for moving off.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-PULL-05: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.

## Duplicates (1)

- C46 (PARK-STOP-01): WHEN preparing to slow down, leave the road or stop for a ROADSIDE STOP, the DRIVER MUST give the appropriate visible signal with the turn signals or brake lights well before acting and check that the way is clear, UNLESS an intervening entrance with waiting traffic calls for delaying the turn signal. — repeats C50's signal-before-slowing rule for a roadside stop

## Out of scope (12)

- C19 (PARK-SIGN-05): WHEN stopped to load or unload passengers in a signed school bus loading zone, the DRIVER of a school bus MUST NOT use the alternating red lights or the stop arm. — school bus signalling equipment, not parking or stopping location
- C27 (PARK-DOOR-03): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD use the right hand to open the door so that the movement prompts a shoulder check. — which hand opens the door is a human-only action
- C37 (PARK-TEST-02): WHEN slowing to pull into position for PARALLEL PARKING during a road test, the DRIVER MUST reduce speed steadily without coasting with a foot on the clutch pedal in a manual vehicle. — coasting and clutch use are out of scope
- C47 (PARK-STOP-02): WHEN signalling slowing or stopping for a ROADSIDE STOP AND the brake lights are not working, the DRIVER MUST extend the left arm outward and bend it downward at a right angle. — hand-and-arm signal
- C48 (PARK-STOP-03): WHEN signalling movement to or from the roadside or a parking place AND the relevant turn signal is not working, the DRIVER MUST extend the left arm straight outward to signal left or extend it outward and bend it upward at a right angle to signal right. — hand-and-arm signal
- C57 (PARK-STOP-12): WHEN slowing for a ROADSIDE STOP during a road test, the DRIVER of a manual vehicle MUST NOT coast with a foot on the clutch pedal. — coasting with the clutch is out of scope
- C72 (PARK-PULL-03): WHEN stopped after a police officer has signalled the driver to pull over, the DRIVER MUST stay in the vehicle and wait for the officer. — staying in the vehicle is out of scope
- C75 (PARK-PULL-06): WHEN experiencing a warning sign of serious drowsiness while driving, the DRIVER MUST pull off the road, park in a safe, secure place, use a well-lit rest stop or truck stop on a busy road, then lock the doors, roll up the windows and take a nap. — triggered by driver drowsiness
- C87 (PARK-WEAT-05): WHEN stuck or stranded in severe weather, the DRIVER MUST stay with the vehicle until help arrives and use the emergency flashers. — being stranded in severe weather is out of scope
- C95 (PARK-FAIL-08): WHEN waiting for help after stopping for vehicle trouble on a FREEWAY, the DRIVER MUST stay in the vehicle with the doors locked. — staying in the vehicle is out of scope
- C101 (PARK-TRAIL-01): WHEN needing to stop on a trail, the DRIVER of a snowmobile MUST choose a location where the snowmobile will be visible and pull over as far to the right as possible. — snowmobile stopping on trails is out of scope
- C102 (PARK-TRAIL-02): WHEN stopping on a trail while riding in a group, the DRIVER of a snowmobile SHOULD park the snowmobiles in single file and leave them running to remain visible at night. — snowmobile stopping on trails is out of scope

## Extra (no gold equivalent) (17)

- C14 (PARK-BASE-14): WHEN parked for more than 10 seconds, the DRIVER SHOULD turn off the vehicle.
- C20 (PARK-ACC-01): WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle, the DRIVER MAY display the permit on the dashboard or turned-down sun visor so that it can be seen through the windshield.
- C21 (PARK-ACC-02): WHEN the driver or a passenger holds an unexpired Disabled Person Parking Permit, the DRIVER MAY continue to use that permit until it expires.
- C22 (PARK-ACC-03): WHEN leaving the vehicle parked at an Ontario airport while flying from that airport, the DRIVER who holds a traveller permit MUST display the traveller permit on the vehicle's dashboard or sun visor and take the regular permit along.
- C35 (PARK-PARA-07): WHEN performing PARALLEL PARKING during a road test, the DRIVER MUST NOT use an automatic parallel-parking system or rely on other electronic driving aids such as a backup camera.
- C38 (PARK-TEST-03): WHEN pulling into position to reverse into a space for PARALLEL PARKING during a road test, the DRIVER MUST stop beside the real or imaginary parked vehicle ahead of the space, at least 60 centimetres away from it, with the vehicle completely in front of the empty space.
- C41 (PARK-TEST-06): WHEN securing the vehicle after PARALLEL PARKING during a road test, the DRIVER MUST set the parking brake and select park in an automatic vehicle, or select neutral in a manual vehicle if leaving the engine running and low or reverse gear if turning it off.
- C69 (PARK-LOC-06): WHEN needing to make or respond to a call or send or respond to a text while on a trip, the DRIVER SHOULD pull over carefully to a safe area before handling the call or text.
- C71 (PARK-PULL-02): WHEN a police or other enforcement officer directs where to stop, the DRIVER MUST stop where the officer directs.
- C79 (PARK-PULL-10): WHEN pulling over to let an approaching EMERGENCY VEHICLE pass, the DRIVER MUST check traffic in front, behind and on both sides, signal well in advance, allow other vehicles room to pull over, adjust speed to move to the side and brake gradually without sudden steering or excessive braking.
- C81 (PARK-PULL-12): WHEN stopped to let an EMERGENCY VEHICLE pass, the DRIVER MUST wait for it to pass, watch for additional emergency vehicles, then check that the way is clear and signal before merging back into traffic.
- C82 (PARK-PULL-13): WHEN holding up a line of traffic, the DRIVER MUST signal, pull over and let the other vehicles pass.
- C88 (PARK-FAIL-01): WHEN the brakes failed AND the vehicle has been brought to a stop, the DRIVER MUST NOT drive away.
- C94 (PARK-FAIL-07): WHEN stopped for vehicle trouble on a FREEWAY, the DRIVER MUST NOT raise the hood.
- C97 (PARK-CRSH-01): WHEN coming upon a collision without being personally involved AND police or other officials have not arrived, the DRIVER SHOULD stop to offer help.
- C98 (PARK-CRSH-02): WHEN the collision involves injuries, a possible fuel leak or serious vehicle damage, the DRIVER involved in a collision MUST turn off all engines and turn on the emergency flashers.
- C100 (PARK-CRSH-04): WHEN no one is injured AND the vehicles cannot be moved off the road, the DRIVER involved in a collision MUST set up warning signals or flares far enough away to give approaching traffic time to slow down or stop.

## Covered gold rules (71)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C13
- PARK-LOC-03 ← C4
- PARK-LOC-04 ← C5
- PARK-LOC-05 ← C6
- PARK-LOC-06 ← C7
- PARK-LOC-07 ← C8
- PARK-LOC-08 ← C9
- PARK-LOC-09 ← C9
- PARK-LOC-10 ← C10
- PARK-LOC-11 ← C11
- PARK-LOC-12 ← C68
- PARK-LOC-13 ← C92
- PARK-LOC-14 ← C67
- PARK-LOC-15 ← C84, C86
- PARK-LOC-16 ← C64
- PARK-LOC-18 ← C66
- PARK-SIGN-01 ← C15
- PARK-SIGN-02 ← C16
- PARK-SIGN-03 ← C17
- PARK-SIGN-04 ← C18
- PARK-ACC-01 ← C23
- PARK-ACC-02 ← C24
- PARK-DOOR-01 ← C26
- PARK-DOOR-02 ← C25
- PARK-DOOR-03 ← C28
- PARK-DOOR-04 ← C93
- PARK-PAR-01 ← C29
- PARK-PAR-02 ← C30
- PARK-PAR-03 ← C31
- PARK-PAR-04 ← C32
- PARK-PAR-06 ← C32
- PARK-PAR-08 ← C33
- PARK-HILL-01 ← C42
- PARK-HILL-02 ← C43
- PARK-HILL-03 ← C44
- PARK-RS-02 ← C50
- PARK-RS-05 ← C53
- PARK-RS-06 ← C54
- PARK-RS-07 ← C55
- PARK-RS-08 ← C55
- PARK-RS-11 ← C50
- PARK-RS-12 ← C51
- PARK-OUT-01 ← C59
- PARK-OUT-02 ← C60
- PARK-OUT-03 ← C60
- PARK-OUT-04 ← C59
- PARK-OUT-05 ← C61
- PARK-OUT-06 ← C62
- PARK-OUT-07 ← C62
- PARK-OUT-09 ← C59
- PARK-COND-01 ← C83
- PARK-COND-02 ← C83
- PARK-COND-03 ← C91
- PARK-COND-04 ← C85
- PARK-COND-05 ← C89
- PARK-COND-06 ← C90
- PARK-COND-07 ← C89
- PARK-COND-08 ← C96
- PARK-COND-09 ← C99
- PARK-PULL-01 ← C76
- PARK-PULL-02 ← C76
- PARK-PULL-03 ← C77
- PARK-PULL-04 ← C78
- PARK-PULL-06 ← C70
- PARK-PULL-07 ← C70
- PARK-PULL-08 ← C78
- PARK-PULL-09 ← C70
- PARK-PULL-10 ← C73
- PARK-PULL-11 ← C74
- PARK-PULL-12 ← C80

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| BIKE BOX | BIKE BOX |
| ROUNDABOUT | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| PARKING PERMISSION SIGN | (no gold equivalent) |
| NO STOPPING SIGN | (no gold equivalent) |
| NO STANDING SIGN | (no gold equivalent) |
| NO PARKING SIGN | (no gold equivalent) |
