# Semantic match: mto_parking_no-images_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_parking_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 58 covered, 23 partial, 9 missing |
| Extracted rules (102) | 73 match, 0 conflict, 0 duplicate, 14 out of scope, 15 extra |

## Partial gold rules (23)

- **PARK-GEN-02** (exception; conditions and exceptions): C17 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C17 (PARK-EXIT-04): WHEN finished parking the vehicle, the DRIVER MUST turn off the ignition and lights, remove the key and lock the door.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-SITE-02): WHEN on the travelled part of a road, the DRIVER MUST NOT park there.
- **PARK-LOC-02** (exception; conditions and exceptions): C34 lacks gold's exceptions "UNLESS an EMERGENCY VEHICLE is approaching OR ... watch an animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C34 (PARK-STOP-04): WHEN a ROADSIDE STOP is needed on a road with a shoulder, the DRIVER MUST pull off the travelled part onto the shoulder to stop.
- **PARK-LOC-17** (condition; conditions and exceptions): C47 applies only "when there is not enough room to cross"; gold says generally "SHOULD NOT stop in the middle of the tracks".
  - gold: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
  - C47 (PARK-NOST-01): WHEN approaching a railway crossing AND there is not enough room to cross the tracks completely, the DRIVER SHOULD NOT enter the crossing where the vehicle would have to stop on the tracks.
- **PARK-ACC-02** (exception; conditions and exceptions): C11 exempts any permit-displaying vehicle; gold also requires "the stop is to pick up or drop off passengers with disabilities".
  - gold: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
  - C11 (PARK-ACCS-01): WHEN in a parking space designated for people with disabilities OR at a curb area reserved for picking up or dropping off passengers with disabilities, the DRIVER MUST NOT park in the designated space or stand or stop at the reserved curb, UNLESS an ACCESSIBLE PARKING PERMIT belonging to the DRIVER or a passenger is displayed in the windshield.
- **PARK-DOOR-02** (action; faithfulness): C14 says "checked for passing traffic, including cyclists"; gold requires "look behind, and check the mirrors and blind spots".
  - gold: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
  - C14 (PARK-EXIT-01): WHEN about to open a parked vehicle's door, the DRIVER MUST NOT open the door, UNLESS the DRIVER has checked for passing traffic, including cyclists, and made sure opening the door will not endanger any person or vehicle or interfere with traffic.
- **PARK-PAR-05** (actor; scope): Mirror and blind-spot checks only in C89 for "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
  - C23 (PARK-PARA-04): WHEN preparing for PARALLEL PARKING on the right side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle, check traffic beside and behind, signal, and pull alongside the vehicle ahead of the space with about 1 metre between the vehicles before stopping with the rear bumper in line with the other vehicle.
  - C89 (PARK-TEST-04): WHEN approaching a parallel parking space, the DRIVER on a road test MUST check the mirror for traffic behind before slowing, check the blind spot before pulling into position and signal before slowing, UNLESS vehicles are waiting to enter from intervening side roads or driveways, in which case delay the signal until past those entrances.
- **PARK-PAR-07** (actor; scope): C91 limited to "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
  - C91 (PARK-TEST-06): WHEN about to reverse into a parallel parking space, the DRIVER on a road test MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER park.
- **PARK-PAR-09** (actor; scope): C92/C93 limited to "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
  - C92 (PARK-TEST-07): WHEN reversing into a parallel parking space, the DRIVER on a road test MUST steer toward the curb, steer to line up with it when about halfway into the space, and adjust forward or backward to fit within the markings or leave room for the vehicle ahead or behind to pull out.
  - C93 (PARK-TEST-08): WHEN entering a parallel parking space, the DRIVER on a road test MUST NOT hit the curb or touch another vehicle.
- **PARK-PAR-10** (actor; scope): Signal timing and exception only in C89 for "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
  - C23 (PARK-PARA-04): WHEN preparing for PARALLEL PARKING on the right side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle, check traffic beside and behind, signal, and pull alongside the vehicle ahead of the space with about 1 metre between the vehicles before stopping with the rear bumper in line with the other vehicle.
  - C89 (PARK-TEST-04): WHEN approaching a parallel parking space, the DRIVER on a road test MUST check the mirror for traffic behind before slowing, check the blind spot before pulling into position and signal before slowing, UNLESS vehicles are waiting to enter from intervening side roads or driveways, in which case delay the signal until past those entrances.
- **PARK-PAR-11** (actor; scope): C89 limited to "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C89 (PARK-TEST-04): WHEN approaching a parallel parking space, the DRIVER on a road test MUST check the mirror for traffic behind before slowing, check the blind spot before pulling into position and signal before slowing, UNLESS vehicles are waiting to enter from intervening side roads or driveways, in which case delay the signal until past those entrances.
- **PARK-SEC-01** (condition; conditions and exceptions): C26/C30 apply only to "final parallel parking position" and "parking on a hill"; gold applies whenever "properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C26 (PARK-PARA-07): WHEN the vehicle is in its final parallel parking position, the DRIVER MUST set the parking brake and select park in an automatic vehicle or first or reverse gear in a manual vehicle.
  - C30 (PARK-HILL-04): WHEN parking on a hill, the DRIVER MUST set the parking brake and select park in an automatic vehicle or first or reverse gear in a manual vehicle.
- **PARK-RS-01** (actor; scope): Sign check and front-rear scan only in C86 for "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C35 (PARK-STOP-05): WHEN preparing for a ROADSIDE STOP, the DRIVER MUST check mirrors and the blind spot before slowing to see when the way is clear.
  - C86 (PARK-TEST-01): WHEN preparing for a ROADSIDE STOP, the DRIVER on a road test MUST check mirrors and signs before slowing, scan ahead and behind for approaching traffic and check the right blind spot just before pulling over if traffic or pedestrians could overtake on the right.
- **PARK-RS-04** (actor; scope): C88 limited to "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
  - C88 (PARK-TEST-03): WHEN making a ROADSIDE STOP AND there is no curb, the DRIVER on a road test MUST stop as far as possible off the travelled part of the road.
- **PARK-RS-10** (actor; scope): C86 limited to "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
  - C86 (PARK-TEST-01): WHEN preparing for a ROADSIDE STOP, the DRIVER on a road test MUST check mirrors and signs before slowing, scan ahead and behind for approaching traffic and check the right blind spot just before pulling over if traffic or pedestrians could overtake on the right.
- **PARK-OUT-05** (actor; scope): Parallel-parking case only in C97 for "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.
  - C44 (PARK-STOP-14): WHEN re-entering traffic from a ROADSIDE STOP, the DRIVER MUST accelerate smoothly to blend with traffic, accelerating moderately in light traffic and shifting gears as speed increases in a manual vehicle.
  - C97 (PARK-TEST-12): WHEN pulling onto the road from a parallel parking space, the DRIVER on a road test MUST accelerate smoothly to blend with traffic, shift gears as speed increases in a manual vehicle and turn off the signal after leaving the space.
- **PARK-OUT-07** (actor; scope): C97 limited to "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN the DRIVER has left a parallel-parking space, the DRIVER MUST turn off the turn signal.
  - C97 (PARK-TEST-12): WHEN pulling onto the road from a parallel parking space, the DRIVER on a road test MUST accelerate smoothly to blend with traffic, shift gears as speed increases in a manual vehicle and turn off the signal after leaving the space.
- **PARK-OUT-08** (actor; scope): C96 limited to "the DRIVER on a road test"; gold applies to every DRIVER.
  - gold: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
  - C96 (PARK-TEST-11): WHEN preparing to drive away from a ROADSIDE STOP or parallel parking space, the DRIVER on a road test MUST start the engine if it is off, release the parking brake and select the correct gear to move back onto the road.
- **PARK-COND-05** (condition; conditions and exceptions): C75 adds "AND an attempt to lift it with the foot has failed"; gold applies whenever "the gas pedal sticks".
  - gold: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
  - C75 (PARK-BRDN-02): WHEN the accelerator pedal is stuck AND an attempt to lift it with the foot has failed, the DRIVER MUST turn on the hazard lights, shift to neutral, stop as soon as safely possible, preferably off the road, then turn off the ignition and call for help rather than drive away.
- **PARK-COND-07** (condition; conditions and exceptions): C75 adds "AND an attempt to lift it with the foot has failed"; gold applies whenever "the gas pedal sticks".
  - gold: WHEN the gas pedal sticks, the DRIVER SHOULD stop off the road where possible.
  - C75 (PARK-BRDN-02): WHEN the accelerator pedal is stuck AND an attempt to lift it with the foot has failed, the DRIVER MUST turn on the hazard lights, shift to neutral, stop as soon as safely possible, preferably off the road, then turn off the ignition and call for help rather than drive away.
- **PARK-PULL-04** (exception; conditions and exceptions): C58 has no exception; gold adds "UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over".
  - gold: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder of the roadway, UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over.
  - C58 (PARK-PULL-08): WHEN making way for an EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder or block an intersection or highway ramp.
- **PARK-PULL-06** (exception; conditions and exceptions): C51 adds "UNLESS the officer directs the DRIVER to stop somewhere else"; gold states no exception.
  - gold: WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop.
  - C51 (PARK-PULL-01): WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as can be done safely and come to a complete stop, UNLESS the officer directs the DRIVER to stop somewhere else, in which case follow the officer's directions.
- **PARK-PULL-07** (exception; conditions and exceptions): C62 lacks gold's exception "OR the DRIVER turns and stops on a side street with less traffic".
  - gold: WHEN the vehicle is being pulled over by a police officer or other enforcement officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS the officer directs the DRIVER to stop elsewhere OR the DRIVER turns and stops on a side street with less traffic in the immediate vicinity.
  - C62 (PARK-PULL-12): WHEN a police or other enforcement officer is pulling the DRIVER over AND the shoulder can be used safely, the DRIVER MUST stop on the shoulder away from traffic, UNLESS the officer directs a different stopping place.

## Conflicting extracted rules (0)


## Missing gold rules (9)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-PULL-05: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
- PARK-PULL-09: WHEN the vehicle is being pulled over by a police officer or other enforcement officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street, UNLESS the officer directs the DRIVER to stop elsewhere.

## Duplicates (0)

None.

## Out of scope (14)

- C15 (PARK-EXIT-02): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD use the DUTCH REACH. — hand technique for opening the door, human-only
- C31 (PARK-STOP-01): WHEN parking the vehicle, the DRIVER MAY ONLY use the parking lights on their own. — parking lights use, which the scope notes put out of scope
- C33 (PARK-STOP-03): WHEN signalling a stop, a pull-off or departure from a parked position AND the turn signals and brake lights are not working, the DRIVER MUST use hand and arm signals. — hand-and-arm signals are human-only
- C52 (PARK-PULL-02): WHEN stopped after a police officer has signalled the DRIVER to pull over, the DRIVER MUST stay in the vehicle and wait for the officer. — staying in the vehicle is out of scope per scope notes
- C55 (PARK-PULL-05): WHEN an EMERGENCY VEHICLE approaches from any direction with flashing red or red-and-blue lights or with a siren or bell sounding, the DRIVER MUST bring the vehicle to an immediate stop. — duty to stop for an emergency vehicle is out of scope
- C63 (PARK-SAFE-01): WHEN experiencing a warning sign of serious drowsiness while driving, the DRIVER MUST pull off the road and park in a safe, secure place, using a well-lit rest stop or truck stop on a busy road. — triggered by driver drowsiness
- C66 (PARK-SAFE-04): WHEN stopped to watch an animal near the road, the DRIVER MUST stay in the vehicle. — staying in the vehicle is out of scope
- C73 (PARK-WX-06): WHEN stuck or stranded in severe weather, the DRIVER MUST stay with the vehicle until help arrives, open a window slightly for ventilation, run the motor sparingly and use the hazard lights. — being stranded in severe weather is out of scope
- C80 (PARK-BRDN-07): WHEN waiting for help after stopping for vehicle trouble on a freeway, the DRIVER MUST stay in the vehicle with the doors locked. — staying in the vehicle is out of scope
- C84 (PARK-COLL-03): WHEN no one is injured AND the vehicles cannot be moved off the road, the DRIVER involved in the collision MUST set up warning signals or flares far enough away for approaching traffic to slow or stop. — setting up flares is a task outside the vehicle
- C87 (PARK-TEST-02): WHEN slowing for a ROADSIDE STOP or PARALLEL PARKING, the DRIVER on a road test in a manual vehicle MUST NOT coast with the foot on the clutch pedal. — coasting and clutch use is out of scope
- C100 (PARK-SNOW-01): WHEN needing to stop on a trail, the DRIVER of a snowmobile MUST choose a location where the stopped snowmobile will be visible and pull to the right as far as possible. — snowmobiles stopping on trails are out of scope
- C101 (PARK-SNOW-02): WHEN parking on a trail with a riding group, the DRIVER of a snowmobile SHOULD park in single file. — snowmobiles parking on trails are out of scope
- C102 (PARK-SNOW-03): WHEN stopped on a trail with a riding group at night, the DRIVER of a snowmobile SHOULD leave the snowmobile running so it remains visible. — snowmobiles stopped on trails are out of scope

## Extra (no gold equivalent) (15)

- C12 (PARK-ACCS-02): WHEN leaving the vehicle parked at an Ontario airport using the traveller permit, the DRIVER with a traveller permit MUST display the traveller permit on the dashboard or sun visor and take the regular permit along.
- C13 (PARK-ACCS-03): WHEN aware of misuse or abuse of an ACCESSIBLE PARKING PERMIT, the DRIVER SHOULD report it to the police.
- C46 (PARK-IDLE-01): WHEN parked for more than 10 seconds, the DRIVER SHOULD turn off the vehicle.
- C59 (PARK-PULL-09): WHEN pulling over to stop for an approaching EMERGENCY VEHICLE, the DRIVER MUST check ahead, to both sides and behind, signal well in advance, adjust speed to merge to the side, let other vehicles pull over and brake gradually to a safe stop without sudden steering or excessive braking.
- C61 (PARK-PULL-11): WHEN stopped to let an EMERGENCY VEHICLE pass, the DRIVER MUST wait for it to pass, watch for additional emergency vehicles, make sure the way is clear and signal before merging back into traffic.
- C67 (PARK-SAFE-05): WHEN needing to attend personally to a call or text that cannot wait while driving, the DRIVER MUST carefully pull over to a safe area before doing so.
- C74 (PARK-BRDN-01): WHEN the brakes have failed AND the vehicle has been brought to a stop, the DRIVER MUST NOT drive away.
- C79 (PARK-BRDN-06): WHEN stopped because of vehicle trouble on a freeway, the DRIVER MUST NOT raise the hood.
- C82 (PARK-COLL-01): WHEN coming upon a collision the DRIVER was not involved in AND police or other officials have not arrived, the DRIVER SHOULD stop to offer help.
- C85 (PARK-TOW-01): WHEN holding up a line of traffic, the DRIVER towing a trailer MUST signal, pull over and let the other vehicles pass.
- C90 (PARK-TEST-05): WHEN lining up to reverse into a parallel parking space, the DRIVER on a road test MUST stop parallel to the real or imaginary vehicle in front of the space, at least 60 centimetres away from it and completely in front of the empty space.
- C94 (PARK-TEST-09): WHEN parallel parking where there is no curb, the DRIVER on a road test MUST park off the travelled part of the road.
- C95 (PARK-TEST-10): WHEN the vehicle is positioned in a parallel parking space, the DRIVER on a road test MUST set the parking brake and select park in an automatic vehicle or neutral in a manual vehicle if leaving the engine running and low or reverse if turning it off.
- C98 (PARK-TEST-13): WHEN pulling over to stop before a three-point turn AND there is a curb, the DRIVER on a road test MUST stop parallel to and no more than 30 centimetres from the curb.
- C99 (PARK-TEST-14): WHEN pulling over to stop before a three-point turn AND there is no curb, the DRIVER on a road test MUST stop as far as possible off the travelled part of the road.

## Covered gold rules (58)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C18
- PARK-LOC-03 ← C3
- PARK-LOC-04 ← C4
- PARK-LOC-05 ← C5
- PARK-LOC-06 ← C6
- PARK-LOC-07 ← C7
- PARK-LOC-08 ← C8
- PARK-LOC-09 ← C8
- PARK-LOC-10 ← C9
- PARK-LOC-11 ← C10
- PARK-LOC-12 ← C64, C65
- PARK-LOC-13 ← C50
- PARK-LOC-14 ← C49
- PARK-LOC-15 ← C70, C72
- PARK-LOC-18 ← C48
- PARK-ACC-01 ← C11
- PARK-DOOR-01 ← C14
- PARK-DOOR-03 ← C16
- PARK-DOOR-04 ← C78
- PARK-PAR-01 ← C20
- PARK-PAR-02 ← C21
- PARK-PAR-03 ← C22
- PARK-PAR-04 ← C23
- PARK-PAR-06 ← C23
- PARK-PAR-08 ← C24, C25
- PARK-HILL-01 ← C27
- PARK-HILL-02 ← C28
- PARK-HILL-03 ← C29
- PARK-RS-02 ← C32
- PARK-RS-03 ← C36, C37
- PARK-RS-05 ← C38
- PARK-RS-06 ← C39
- PARK-RS-07 ← C40
- PARK-RS-08 ← C40
- PARK-RS-09 ← C41
- PARK-RS-11 ← C32
- PARK-RS-12 ← C36
- PARK-OUT-01 ← C19
- PARK-OUT-02 ← C42
- PARK-OUT-03 ← C42
- PARK-OUT-04 ← C43
- PARK-OUT-06 ← C45
- PARK-OUT-09 ← C19
- PARK-COND-01 ← C68
- PARK-COND-02 ← C69
- PARK-COND-03 ← C77
- PARK-COND-04 ← C71
- PARK-COND-06 ← C76
- PARK-COND-08 ← C81
- PARK-COND-09 ← C83
- PARK-PULL-01 ← C56
- PARK-PULL-02 ← C56
- PARK-PULL-03 ← C57
- PARK-PULL-08 ← C58
- PARK-PULL-10 ← C53
- PARK-PULL-11 ← C54
- PARK-PULL-12 ← C60

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ROADSide STOP | ROADSIDE STOP |
| PARALLEL PARKING | PARALLEL PARKING |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DUTCH REACH | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
