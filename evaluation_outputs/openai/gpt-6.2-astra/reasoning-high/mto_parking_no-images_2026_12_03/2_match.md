# Semantic match: mto_parking_no-images_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_parking_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 74 covered, 9 partial, 7 missing |
| Extracted rules (136) | 72 match, 0 conflict, 0 duplicate, 39 out of scope, 25 extra |

## Partial gold rules (9)

- **PARK-GEN-02** (exception; conditions and exceptions): C54 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C54 (PARK-LEFT-05): WHEN leaving the vehicle after parking, the DRIVER MUST turn off the ignition and lights, remove the key and lock the door.
  - C36 (PARK-HILL-04): WHEN leaving the vehicle parked on a hill, the DRIVER MUST set the parking brake, select park in an automatic or first or reverse in a manual, turn off the engine, remove the key, check traffic before opening the door and lock the vehicle.
- **PARK-GEN-04** (exception; conditions and exceptions): C56 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... stranded in severe weather".
  - gold: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
  - C56 (PARK-LEFT-07): WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-SITE-02): WHEN parking along a road, the DRIVER MUST NOT park on its travelled part.
- **PARK-LOC-02** (exception; conditions and exceptions): C3 has no exception; gold adds "UNLESS an EMERGENCY VEHICLE is approaching OR ... watch an animal OR ... fog".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C3 (PARK-SITE-03): WHEN a roadside stop is necessary, the DRIVER MUST drive off the road onto the shoulder to stop.
- **PARK-ACC-02** (exception; conditions and exceptions): C17 exception only needs a displayed permit; gold also requires "the stop is to pick up or drop off passengers with disabilities".
  - gold: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
  - C17 (PARK-PER-05): WHEN a curb area is reserved for picking up or dropping off passengers with disabilities, the DRIVER MUST NOT stand or stop in that area, UNLESS an ACCESSIBLE PARKING PERMIT belonging to the DRIVER or a passenger is displayed in the windshield.
- **PARK-SEC-01** (condition; conditions and exceptions): C31 applies only "WHEN the vehicle is parallel parked" and C36 on a hill; gold applies whenever "the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C31 (PARK-PAR-14): WHEN the vehicle is parallel parked, the DRIVER MUST set the parking brake and select park in an automatic, or first or reverse in a manual vehicle being shut down.
  - C36 (PARK-HILL-04): WHEN leaving the vehicle parked on a hill, the DRIVER MUST set the parking brake, select park in an automatic or first or reverse in a manual, turn off the engine, remove the key, check traffic before opening the door and lock the vehicle.
- **PARK-COND-05** (condition; conditions and exceptions): C118 adds "AND trying to lift it with the foot has not worked"; gold applies simply "WHEN the gas pedal sticks".
  - gold: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
  - C118 (PARK-SPEC-13): WHEN the accelerator is stuck AND trying to lift it with the foot has not worked, the DRIVER MUST turn on the hazard lights, shift to neutral and stop as soon as safely possible, preferably off the road, then turn off the ignition, stay stopped and call for help.
- **PARK-COND-07** (condition; conditions and exceptions): C118 adds "AND trying to lift it with the foot has not worked"; gold applies simply "WHEN the gas pedal sticks".
  - gold: WHEN the gas pedal sticks, the DRIVER SHOULD stop off the road where possible.
  - C118 (PARK-SPEC-13): WHEN the accelerator is stuck AND trying to lift it with the foot has not worked, the DRIVER MUST turn on the hazard lights, shift to neutral and stop as soon as safely possible, preferably off the road, then turn off the ignition, stay stopped and call for help.
- **PARK-PULL-08** (condition; conditions and exceptions): C102 applies only "WHEN pulling over" for the EMERGENCY VEHICLE; gold forbids driving on or blocking the freeway shoulder whenever one approaches.
  - gold: WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder.
  - C102 (PARK-EMER-07): WHEN pulling over to let an approaching EMERGENCY VEHICLE pass, the DRIVER MUST NOT move onto or stop on the shoulder or block an intersection or highway ramp.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-PULL-05: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.

## Duplicates (0)

None.

## Out of scope (39)

- C23 (PARK-PAR-06): WHEN slowing to take up position for PARALLEL PARKING, the DRIVER MUST reduce speed steadily without coasting with the clutch pedal depressed in a manual vehicle. — about coasting with the clutch, which the scope notes exclude
- C24 (PARK-PAR-07): WHEN slowing for PARALLEL PARKING, the DRIVER of a manual vehicle MAY downshift into a lower gear. — about downshifting, gear shifting is out of scope
- C41 (PARK-ROAD-05): WHEN slowing for a roadside stop, the DRIVER of a manual vehicle MUST NOT coast with the clutch pedal depressed. — about coasting with the clutch, excluded by scope notes
- C42 (PARK-ROAD-06): WHEN slowing for a roadside stop, the DRIVER of a manual vehicle MAY downshift into a lower gear. — about downshifting, gear shifting is out of scope
- C50 (PARK-LEFT-01): WHEN driving in low light rather than parking, the DRIVER MUST NOT use parking lights instead of headlights. — parking lights while driving are out of scope
- C52 (PARK-LEFT-03): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD use the right hand so that opening the door also produces a shoulder check. — which hand opens the door is a human-only action
- C66 (PARK-STOP-05): WHEN facing a yield sign at an intersection, the DRIVER MUST slow down or stop if necessary and wait until the way is clear of conflicting traffic in the intersection or on the intersecting road. — duty to stop at a yield sign is out of scope
- C68 (PARK-STOP-07): WHEN operating the pedals for a normal stop, the DRIVER MUST use the right foot for both brake and gas pedals and press the brake pedal firmly and evenly. — foot use on pedals is a human-only action
- C69 (PARK-STOP-08): WHEN facing a stop sign or steady red traffic light at an intersection, the DRIVER MUST come to a complete stop and, if first in line, stop behind the STOP LINE, or if none at the marked or unmarked CROSSWALK, or if none at the sidewalk edge, or if there is no sidewalk at the intersection edge, UNLESS a police officer directing traffic gives a different direction. — duty to stop at stop signs and red lights is out of scope
- C70 (PARK-STOP-09): WHEN stopped facing a steady red traffic light, the DRIVER MUST wait until the light is green and the intersection is clear, UNLESS a permitted turn on red can be made after yielding OR a traffic arrow permits the movement OR a police officer directs otherwise. — stopping at traffic signals is out of scope
- C74 (PARK-STOP-13): WHEN facing a steady yellow traffic light, the DRIVER MUST stop, UNLESS a safe stop is not possible, in which case proceed with caution. — stopping at signals is out of scope
- C75 (PARK-STOP-14): WHEN a yellow arrow follows the left-turn green arrow, the DRIVER MUST refrain from starting a left turn and stop if a safe stop is possible, otherwise complete the turn with caution. — stopping at signals is out of scope
- C76 (PARK-STOP-15): WHEN facing a flashing red traffic light OR facing a flashing red beacon above an intersection or stop sign, the DRIVER MUST come to a complete stop and proceed only when safe. — stopping at signals is out of scope
- C77 (PARK-STOP-16): WHEN power loss has blanked an intersection's traffic lights, the DRIVER MUST use the intersection as an all-way stop, yielding to vehicles already in it and to vehicles entering from the right, and proceed cautiously. — intersection right-of-way at blank signals, out of scope
- C81 (PARK-CROSS-01): WHEN pedestrians are crossing at a PEDESTRIAN CROSSOVER, a school crossing or another crossing with a crossing guard, the DRIVER including a cyclist MUST stop before the crossing line and yield the whole roadway until pedestrians and any crossing guard have crossed and are safely on the sidewalk. — duty to stop for pedestrians at crossings, not parking
- C82 (PARK-CROSS-02): WHEN a school-crossing guard displays a red and white stop sign, the DRIVER MUST stop before reaching the crossing and remain stopped until everyone including the guard has cleared the entire roadway and it is safe to proceed. — duty to stop for a crossing guard's sign is out of scope
- C83 (PARK-CROSS-03): WHEN approaching a railway crossing, the DRIVER MUST watch for red and white X signs, be prepared to stop, slow down, listen and look both ways before crossing. — railway crossing approach, duty to stop, out of scope
- C84 (PARK-CROSS-04): WHEN at a railway crossing AND a train is coming, the DRIVER MUST stop at least 5 metres from the nearest rail or gate and wait until sure all trains have passed. — duty to stop for trains is out of scope
- C85 (PARK-CROSS-05): WHEN railway crossing lights are flashing OR a crossing gate or barrier is down, lowering or rising, the DRIVER MUST wait without crossing until the lights have stopped flashing and any gate or barrier has risen. — duty to stop at railway signals is out of scope
- C88 (PARK-CROSS-08): WHEN approaching any railway crossing, the DRIVER of a SCHOOL BUS MUST stop whether or not the crossing has gates or signal lights. — school bus railway stop duty is out of scope
- C89 (PARK-CROSS-09): WHEN a railway crossing is not protected by gates, signal lights or a stop sign, the DRIVER of a bus or other public vehicle subject to the railway-stop requirement MUST stop at the crossing. — duty of buses to stop at crossings is out of scope
- C90 (PARK-CROSS-10): WHEN following a bus or other public vehicle that may have to stop at a railway crossing, the DRIVER MUST watch for the vehicle to stop and be prepared to stop behind it. — duty to stop behind a bus at a crossing is out of scope
- C91 (PARK-CROSS-11): WHEN approaching a railway crossing with a stop sign, the DRIVER MUST stop, UNLESS a flagman directs otherwise. — duty to stop at a stop sign is out of scope
- C92 (PARK-BUS-01): WHEN approaching a SCHOOL BUS from either direction AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop, UNLESS approaching from the front on a road with a MEDIAN. — stopping for a school bus is out of scope
- C93 (PARK-BUS-02): WHEN approaching a SCHOOL BUS from the rear with its overhead red lights flashing or its stop arm activated, the DRIVER MUST stop at least 20 metres behind the bus. — stopping for a school bus is out of scope
- C94 (PARK-BUS-03): WHEN approaching a SCHOOL BUS from the front with its overhead red lights flashing or its stop arm activated, the DRIVER MUST stop at a safe distance for children to get off and cross in front of the vehicle, UNLESS the road has a MEDIAN. — stopping for a school bus is out of scope
- C95 (PARK-BUS-04): WHEN stopped for a SCHOOL BUS displaying its stop signals, the DRIVER MUST remain stopped until the bus moves, the overhead red lights stop flashing and the stop arm folds away. — stopping for a school bus is out of scope
- C107 (PARK-SPEC-02): WHEN drowsiness is indicated by difficulty keeping the eyes open, head nodding, poor concentration, frequent yawning, forgetting the last kilometres, missing signals, drifting lanes or drifting off the road, the DRIVER MUST pull off the road, park in a safe, secure place, use a well-lit rest stop or truck stop on a busy road, lock the doors, roll up the windows and take a nap. — triggered by drowsiness, a human state
- C108 (PARK-SPEC-03): WHEN a traffic-control person or firefighter displays a stop sign, the DRIVER MUST stop as directed. — duty to stop for a traffic-control sign is out of scope
- C116 (PARK-SPEC-11): WHEN stuck or stranded in severe weather, the DRIVER MUST stay with the vehicle until help arrives, open a window slightly, run the motor sparingly and use the emergency flashers. — being stranded in severe weather is out of scope
- C128 (PARK-TRAIL-01): WHEN crossing a road where snowmobile crossing is allowed, the DRIVER of a snowmobile MUST slow down and stop before proceeding across at a 90-degree angle. — snowmobile rule, out of scope
- C129 (PARK-TRAIL-02): WHEN on private property AND asked to stop and identify oneself by police, the owner or the owner's representative, the DRIVER of a snowmobile MUST stop and identify oneself. — snowmobile rule, out of scope
- C130 (PARK-TRAIL-03): WHEN a police officer requests a stop, the DRIVER of a snowmobile MUST come to a safe stop. — snowmobile rule, out of scope
- C131 (PARK-TRAIL-04): WHEN a stop on the trail is necessary, the DRIVER of a snowmobile MUST select a location where the snowmobile will be visible and pull over as far to the right as possible. — snowmobile stopping on trails is out of scope
- C132 (PARK-TRAIL-05): WHEN parking with a group of snowmobiles on a trail, the DRIVER of a snowmobile SHOULD park in single file and leave the vehicles running for visibility at night. — snowmobile parking on trails is out of scope
- C133 (PARK-TRAIL-06): WHEN intending to stop, the DRIVER of a snowmobile MUST give a visible hand signal well before stopping by extending the right arm straight up over the head with palm flat. — snowmobile hand signal, human-only and out of scope
- C134 (PARK-TRAIL-07): WHEN a trail sign warns of a stop ahead, the DRIVER of a snowmobile MUST be prepared to stop at the upcoming stop sign. — snowmobile trail sign, out of scope
- C135 (PARK-TRAIL-08): WHEN facing a trail stop sign, the DRIVER of a snowmobile MUST come to a complete stop. — snowmobile trail stop sign, out of scope
- C136 (PARK-TRAIL-09): WHEN signalled to stop by police or another authorized person, including a landowner on private property, the DRIVER of an off-road vehicle MUST stop and properly identify oneself if asked. — off-road vehicle duty to stop for police, out of scope

## Extra (no gold equivalent) (25)

- C13 (PARK-PER-01): WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle, the DRIVER MAY display the permit on the dashboard or turned-down sun visor.
- C14 (PARK-PER-02): WHEN the holder of an unexpired Disabled Person Parking Permit is travelling in the vehicle, the DRIVER MAY continue to use that permit as the ACCESSIBLE PARKING PERMIT until it expires.
- C15 (PARK-PER-03): WHEN leaving the vehicle parked at an Ontario airport to fly, the DRIVER holding a traveller permit MUST place the traveller permit on the dashboard or sun visor and take the regular permit along.
- C26 (PARK-PAR-09): WHEN stopping beside the parked vehicle in front of a parallel space in the road-test parking task, the DRIVER MUST leave at least 60 centimetres between the vehicles.
- C32 (PARK-PAR-15): WHEN parallel parked in the parking task AND not turning off the engine, the DRIVER of a manual vehicle MUST set the parking brake and select neutral.
- C48 (PARK-ROAD-12): WHEN stopping at the roadside to start a three-point turn, the DRIVER MUST stop at the far right, parallel to and no more than 30 centimetres from the curb, or as far as possible off the travelled part if there is no curb, without blocking an entrance or other traffic.
- C49 (PARK-ROAD-13): WHEN pulling over to start a permitted U-turn, the DRIVER MUST signal right, check the mirror and over the shoulder, pull over to the right side and stop.
- C62 (PARK-STOP-01): WHEN intending to slow down or stop, the DRIVER MUST give the appropriate visible signal well before the action, using hand and arm signals if the turn signals and brake lights are not working.
- C64 (PARK-STOP-03): WHEN stopping behind a large vehicle, the DRIVER MUST leave plenty of room for the vehicle to roll back.
- C65 (PARK-STOP-04): WHEN approaching an intersection on a main road AND traffic blocks the intersection, the DRIVER MUST stop before entering and wait until traffic ahead moves on, UNLESS turning left or right.
- C67 (PARK-STOP-06): WHEN a stop can be seen ahead, the DRIVER SHOULD check the mirrors, begin braking early and stop smoothly.
- C72 (PARK-STOP-11): WHEN stopped waiting to turn left OR stopped waiting to turn right where the vehicle could be pushed into crossing pedestrians, the DRIVER MUST keep the front wheels straight until able to make the turn.
- C73 (PARK-STOP-12): WHEN at a streetcar stop AND passengers are getting on or off, the DRIVER MUST stay at least 2 metres behind the rear doors, UNLESS an area has been set aside for streetcar passengers at the stop.
- C78 (PARK-STOP-17): WHEN stopped at an intersection, the DRIVER MUST hold the vehicle without rolling forward or backward and do not back up if the stop was made beyond the STOP LINE.
- C79 (PARK-STOP-18): WHEN stopping behind another vehicle at an intersection, the DRIVER MUST leave enough space to pull out and pass it without backing up.
- C80 (PARK-STOP-19): WHEN stopping behind another vehicle on a business, residential or rural section of road, the DRIVER MUST leave enough space to see its rear wheels or to pull around it without backing up.
- C87 (PARK-CROSS-07): WHEN about to cross railway tracks in heavy traffic, the DRIVER MUST make sure there is enough room to cross completely before starting.
- C103 (PARK-EMER-08): WHEN pulling over for an approaching EMERGENCY VEHICLE, the DRIVER MUST check ahead, both sides and the mirrors, signal well in advance, adjust speed to merge to the side, allow others to pull over and brake gradually to a safe stop without a sudden change of direction.
- C105 (PARK-EMER-10): WHEN stopped to clear the way for an EMERGENCY VEHICLE, the DRIVER MUST wait for it to pass, watch for additional emergency vehicles, check that the way is clear and signal before merging back into traffic.
- C110 (PARK-SPEC-05): WHEN needing to respond personally to a call or text or make a call or send a text, the DRIVER SHOULD carefully pull over to a safe area first.
- C117 (PARK-SPEC-12): WHEN the service brakes fail, the DRIVER MUST try pumping the brake pedal and, if pressure is not restored, apply the parking brake gently but firmly while holding its release button; once stopped, call for help without driving away.
- C123 (PARK-SPEC-18): WHEN involved in a collision, the DRIVER MUST stay at the scene or return immediately and give all possible assistance.
- C124 (PARK-SPEC-19): WHEN not personally involved in a collision AND police or other officials have not arrived, the DRIVER SHOULD stop to offer help.
- C126 (PARK-SPEC-21): WHEN in a collision without injuries AND the vehicles cannot be moved off the road, the DRIVER MUST place warning signals or flares far enough away for approaching traffic to slow or stop.
- C127 (PARK-SPEC-22): WHEN holding up a line of traffic, the DRIVER towing a trailer MUST signal, pull over and let the other vehicles pass.

## Covered gold rules (74)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C55
- PARK-LOC-03 ← C4
- PARK-LOC-04 ← C5
- PARK-LOC-05 ← C6
- PARK-LOC-06 ← C7
- PARK-LOC-07 ← C8
- PARK-LOC-08 ← C9, C10
- PARK-LOC-09 ← C10
- PARK-LOC-10 ← C11
- PARK-LOC-11 ← C12
- PARK-LOC-12 ← C109
- PARK-LOC-13 ← C120
- PARK-LOC-14 ← C106
- PARK-LOC-15 ← C113, C115
- PARK-LOC-16 ← C63
- PARK-LOC-17 ← C86
- PARK-LOC-18 ← C71
- PARK-ACC-01 ← C16
- PARK-DOOR-01 ← C51
- PARK-DOOR-02 ← C51
- PARK-DOOR-03 ← C53
- PARK-DOOR-04 ← C121
- PARK-PAR-01 ← C18
- PARK-PAR-02 ← C19
- PARK-PAR-03 ← C20
- PARK-PAR-04 ← C21
- PARK-PAR-05 ← C22
- PARK-PAR-06 ← C25
- PARK-PAR-07 ← C27
- PARK-PAR-08 ← C28, C29
- PARK-PAR-09 ← C30
- PARK-PAR-10 ← C22
- PARK-PAR-11 ← C22
- PARK-HILL-01 ← C33
- PARK-HILL-02 ← C34
- PARK-HILL-03 ← C35
- PARK-RS-01 ← C37
- PARK-RS-02 ← C39
- PARK-RS-03 ← C40, C43
- PARK-RS-04 ← C44
- PARK-RS-05 ← C40
- PARK-RS-06 ← C45
- PARK-RS-07 ← C46
- PARK-RS-08 ← C47
- PARK-RS-10 ← C38
- PARK-RS-11 ← C39
- PARK-RS-12 ← C40
- PARK-OUT-01 ← C57
- PARK-OUT-02 ← C58
- PARK-OUT-03 ← C59
- PARK-OUT-04 ← C59
- PARK-OUT-05 ← C60
- PARK-OUT-06 ← C61
- PARK-OUT-07 ← C61
- PARK-OUT-08 ← C58
- PARK-OUT-09 ← C57
- PARK-COND-01 ← C111
- PARK-COND-02 ← C112
- PARK-COND-03 ← C120
- PARK-COND-04 ← C114
- PARK-COND-06 ← C119
- PARK-COND-08 ← C122
- PARK-COND-09 ← C125
- PARK-PULL-01 ← C100
- PARK-PULL-02 ← C100
- PARK-PULL-03 ← C101
- PARK-PULL-04 ← C102
- PARK-PULL-06 ← C96
- PARK-PULL-07 ← C97
- PARK-PULL-09 ← C97
- PARK-PULL-10 ← C98
- PARK-PULL-11 ← C99
- PARK-PULL-12 ← C104

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARKING |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| BLIND SPOT | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| MEDIAN | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
