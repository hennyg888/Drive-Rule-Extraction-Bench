# Semantic match: mto_parking_full-corpus_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_parking_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 81 covered, 7 partial, 2 missing |
| Extracted rules (141) | 71 match, 0 conflict, 0 duplicate, 56 out of scope, 14 extra |

## Partial gold rules (7)

- **PARK-GEN-02** (exception; conditions and exceptions): C24 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR vehicle trouble OR stopped off the road because of fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C24 (PARK-POST-04): WHEN leaving the vehicle after parking, the DRIVER MUST turn off the ignition and lights, remove the key and lock the vehicle.
  - C41 (PARK-HILL-04): WHEN parking and leaving a vehicle on a hill, the DRIVER MUST set the parking brake, select park in an automatic or first or reverse gear in a manual, turn off the engine, remove the key, check traffic before opening the door and lock the vehicle.
- **PARK-GEN-04** (exception; conditions and exceptions): C26 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR stranded in severe weather".
  - gold: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
  - C26 (PARK-POST-06): WHEN parked for more than 10 seconds, the DRIVER MUST turn off the vehicle.
- **PARK-LOC-01** (exception; conditions and exceptions): C6 has no exception; gold adds "UNLESS parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C6 (PARK-LOC-01): WHEN parking along a roadway, the DRIVER MUST NOT park on the travelled part of the road.
- **PARK-LOC-02** (exception; conditions and exceptions): C7 lacks gold's exceptions "stopping to watch an animal OR because of fog, blowing snow or a whiteout".
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C7 (PARK-LOC-02): WHEN a ROADSIDE STOP is necessary on a road with a shoulder, the DRIVER MUST drive off the travelled part of the road onto the shoulder.
- **PARK-LOC-15** (condition; conditions and exceptions): C117/C119 forbid stopping on the road only when "visibility is decreasing rapidly"; gold applies whenever "driving in fog OR in blowing snow".
  - gold: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
  - C117 (PARK-SPEC-09): WHEN visibility in fog is decreasing rapidly OR fog is too dense to continue, the DRIVER MUST pull completely off the road, seek a safe parking area and wait for the fog to lift without stopping on the travelled portion.
  - C119 (PARK-SPEC-11): WHEN visibility in blowing snow is near zero or decreasing rapidly, the DRIVER MUST look for an opportunity to leave the road, pull into a safe parking area if possible and wait for conditions to improve without stopping on the travelled portion.
- **PARK-SEC-01** (condition; conditions and exceptions): C37/C41 apply only "in its parallel parking position" or "on a hill"; gold applies whenever "the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C37 (PARK-PAR-11): WHEN the vehicle is in its parallel parking position, the DRIVER MUST set the parking brake and select park in an automatic, or first or reverse gear in a manual with the engine being turned off, or neutral in a manual with the engine left running.
  - C41 (PARK-HILL-04): WHEN parking and leaving a vehicle on a hill, the DRIVER MUST set the parking brake, select park in an automatic or first or reverse gear in a manual, turn off the engine, remove the key, check traffic before opening the door and lock the vehicle.
- **PARK-PULL-05** (condition; scope): C104 applies when "pulling over to let an approaching EMERGENCY VEHICLE pass"; gold applies "approaching a stopped EMERGENCY VEHICLE or tow truck".
  - gold: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
  - C104 (PARK-EMRG-04): WHEN pulling over to let an approaching EMERGENCY VEHICLE pass, the DRIVER MUST keep off the shoulder and leave intersections and highway entrance and exit ramps clear.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.

## Duplicates (0)

None.

## Out of scope (56)

- C22 (PARK-POST-02): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD use the right hand so as to make a shoulder check at the same time. — which hand opens the door is a human-only action
- C49 (PARK-ROAD-08): WHEN slowing for a ROADSIDE STOP or PARALLEL PARKING in a vehicle with manual transmission, the DRIVER MAY downshift into a lower gear. — gear shifting is out of scope per scope notes
- C50 (PARK-ROAD-09): WHEN slowing for a ROADSIDE STOP or PARALLEL PARKING in a vehicle with manual transmission, the DRIVER MUST NOT coast with the foot on the clutch pedal. — coasting is out of scope per scope notes
- C56 (PARK-BRAKE-01): WHEN intending to slow down or stop, the DRIVER MUST give the appropriate visible signal with the brake lights well before the action, using the left arm extended out and bent down instead if the lights are not working. — signalling a stop with brake lights or arm is general stopping, not parking
- C57 (PARK-BRAKE-02): WHEN a stop is ahead, the DRIVER SHOULD anticipate the stop, check mirrors, begin braking early and stop smoothly. — general braking technique, not parking or where to stop
- C58 (PARK-BRAKE-03): WHEN making a normal stop using the pedals, the DRIVER MUST use the right foot for both the gas and brake pedals and press the brake firmly and evenly. — foot use on pedals is a human-only action
- C59 (PARK-BRAKE-04): WHEN slowing for a required stop at an intersection, the DRIVER MUST look all around, check mirrors for traffic behind, steadily reduce speed and keep at least a two- to three-second distance behind the vehicle ahead. — stopping at intersections is the duty to stop at signals/signs
- C61 (PARK-INT-02): WHEN approaching a light that has been green for a while, the DRIVER MUST prepare to stop when it turns yellow. — duty to stop at traffic signals
- C62 (PARK-INT-03): WHEN facing a steady yellow traffic light on approach to an intersection, the DRIVER MUST stop if able to do so safely, otherwise proceed with caution. — duty to stop at traffic signals
- C63 (PARK-INT-04): WHEN a steady red traffic light controls the driver's movement, the DRIVER MUST come to a complete stop at the INTERSECTION STOP POSITION and wait until the light is green and the intersection is clear before proceeding, UNLESS making a permitted turn on red after the complete stop and after yielding. — duty to stop at traffic signals
- C64 (PARK-INT-05): WHEN approaching an intersection on a main road AND traffic blocks the intersection, the DRIVER MUST stop before entering and wait until the traffic ahead moves on, UNLESS turning left or right. — intersection stopping in traffic, not parking
- C65 (PARK-INT-06): WHEN approaching an intersection with a yield sign facing the driver, the DRIVER MUST slow down or stop if necessary to let traffic in or approaching the intersection go first, proceeding only when the way is clear. — duty to stop at yield signs
- C66 (PARK-INT-07): WHEN facing a stop sign at an intersection, the DRIVER MUST come to a complete stop at the INTERSECTION STOP POSITION and wait until the way is clear before entering, UNLESS a police officer directing traffic gives a different direction. — duty to stop at stop signs
- C67 (PARK-INT-08): WHEN stopped at an intersection with stop signs at all corners, the DRIVER MUST yield to the first vehicle to come to a complete stop and, for simultaneous stops, yield to the vehicle on the right. — right-of-way at all-way stops
- C68 (PARK-INT-09): WHEN stopped waiting to turn left at an intersection OR stopped waiting to turn right where being pushed forward could endanger crossing pedestrians, the DRIVER MUST keep the front wheels straight while waiting. — wheel position while waiting to turn, not parking
- C69 (PARK-INT-10): WHEN facing a red light AND the vehicle has come to a complete stop AND the turn is signalled AND the way is clear after yielding to pedestrians and other road users, the DRIVER MAY turn right without waiting for green, UNLESS a sign prohibits the turn. — turning on red, duty to stop at signals
- C70 (PARK-INT-11): WHEN facing a red light on a one-way road AND turning onto a one-way road AND the vehicle has come to a complete stop AND the way is clear after yielding to pedestrians and traffic, the DRIVER MAY turn left without waiting for green, UNLESS the turn is prohibited. — turning on red, duty to stop at signals
- C71 (PARK-INT-12): WHEN preparing to enter a roundabout, the DRIVER MUST adjust speed or stop at the yield sign if necessary and wait for an adequate gap in circulating traffic. — yielding at roundabout entry, duty to stop at signs
- C73 (PARK-INT-14): WHEN a yellow left-turn arrow follows the green left-turn arrow, the DRIVER MUST refrain from starting a left turn and stop if able to do so safely, otherwise complete the turn with caution. — duty to stop at traffic signals
- C74 (PARK-INT-15): WHEN facing a flashing red traffic light or a flashing red beacon above an intersection or stop sign, the DRIVER MUST come to a complete stop and proceed only when it is safe. — duty to stop at signals
- C75 (PARK-INT-16): WHEN intersection traffic lights are blank during an electrical power loss, the DRIVER MUST stop as at an all-way stop, yield to vehicles already in the intersection and those entering from the right, and proceed cautiously in all-way-stop order. — duty to stop at blank signals
- C76 (PARK-INT-17): WHEN stopped at an intersection awaiting a turn or passage, the DRIVER MUST keep the vehicle from rolling forward or backward, avoid backing up if stopped past the STOP LINE, and move forward to check or proceed only when traffic conditions allow. — intersection waiting behaviour, not parking
- C77 (PARK-INT-18): WHEN stopping behind another vehicle at an intersection, the DRIVER MUST leave enough space to pull around the vehicle without backing up. — intersection queuing, not parking
- C78 (PARK-INT-19): WHEN waiting at an intersection for green or for the way to clear, the DRIVER MUST keep checking traffic all around, look left, ahead and right just before entering, and move ahead within four to five seconds after it is safe to start. — intersection waiting behaviour, not parking
- C79 (PARK-INT-20): WHEN a vehicle turning left or edging in from the right blocks the driver's through lane at an intersection, the DRIVER MUST slow down or stop instead of pulling out to go around it. — yielding to blocking vehicles, not parking
- C80 (PARK-PED-01): WHEN pedestrians are crossing or indicating a crossing at a PEDESTRIAN CROSSOVER, school crossing or other crossing controlled by a guard, the DRIVER including a cyclist MUST stop before the crossing line and yield the entire roadway until the pedestrians and any crossing guard have crossed and are safely on the sidewalk. — duty to stop for pedestrians
- C81 (PARK-PED-02): WHEN a school-crossing guard displays the red and white stop sign, the DRIVER including a cyclist MUST stop before the crossing and stay stopped until everyone including the guard has cleared the entire roadway and it is safe to proceed. — duty to stop for crossing guard
- C82 (PARK-PED-03): WHEN turning left at an intersection with bicycles approaching from the opposite direction, the DRIVER MUST stop and wait for the bicycles to pass before turning. — yielding to cyclists when turning
- C83 (PARK-BUS-01): WHEN approaching a SCHOOL BUS from the front or rear with its overhead amber lights flashing, the DRIVER MUST slow down and prepare to stop, UNLESS approaching from the opposite direction on a road with a MEDIAN STRIP. — duty to stop for a school bus
- C84 (PARK-BUS-02): WHEN approaching a SCHOOL BUS from the rear with its overhead red lights flashing or its stop arm activated, the DRIVER MUST stop at least 20 metres behind the bus. — duty to stop for a school bus
- C85 (PARK-BUS-03): WHEN approaching a SCHOOL BUS from the front with its overhead red lights flashing or its stop arm activated, the DRIVER MUST stop at a safe distance for children to get off and cross in front of the driver's vehicle, UNLESS the road has a MEDIAN STRIP separating the directions of travel. — duty to stop for a school bus
- C86 (PARK-BUS-04): WHEN stopped for a SCHOOL BUS displaying its red lights or stop arm, the DRIVER MUST remain stopped until the bus moves, its flashing red lights stop and its stop arm is folded away. — duty to stop for a school bus
- C87 (PARK-BUS-05): WHEN at a streetcar stop where passengers are getting on or off, the DRIVER MUST stay at least 2 metres behind the streetcar's rear doors, UNLESS an area has been set aside for streetcar passengers. — stopping for streetcar passengers
- C88 (PARK-BUS-06): WHEN loading or unloading passengers within a signed school-bus loading zone, the DRIVER of a SCHOOL BUS MUST make the loading stop without using the red alternating lights and stop arm. — school bus driver loading procedure
- C89 (PARK-RAIL-01): WHEN approaching a railway crossing, the DRIVER MUST watch for crossing signs or pavement markings, slow down, listen and look both ways for trains and be prepared to stop. — approach to railway crossings, duty to stop
- C90 (PARK-RAIL-02): WHEN a train is coming to a railway crossing, the DRIVER MUST stop at least 5 metres from the nearest rail or gate and wait until sure all trains have passed. — duty to stop for trains
- C91 (PARK-RAIL-03): WHEN railway crossing lights are flashing OR a gate or barrier is down, lowering or rising, the DRIVER MUST wait before crossing until flashing has stopped and any gate or barrier has fully risen. — duty to stop at crossing signals
- C93 (PARK-RAIL-05): WHEN approaching a railway crossing without gates, signal lights or a stop sign, the DRIVER of a bus or other public vehicle subject to the crossing-stop requirement MUST stop before crossing. — duty to stop at railway crossings for buses
- C94 (PARK-RAIL-06): WHEN approaching any railway crossing, protected or unprotected, the DRIVER of a SCHOOL BUS MUST stop before crossing without using the upper alternating red school-bus lights for that stop. — school bus railway stop duty
- C95 (PARK-RAIL-07): WHEN following a bus or public vehicle approaching a railway crossing where it must stop, the DRIVER MUST be prepared to stop behind it. — duty to stop behind buses at crossings
- C96 (PARK-RAIL-08): WHEN approaching a railway crossing with a stop sign, the DRIVER MUST stop, UNLESS otherwise directed by a flagman. — duty to stop at signs
- C97 (PARK-POL-01): WHEN a police officer directing traffic instructs the driver to stop or proceed, the DRIVER MUST follow the officer's direction even if a sign or traffic light gives a different direction. — obeying police traffic direction, duty to stop
- C99 (PARK-POL-03): WHEN stopped after a police officer signals the driver to pull over, the DRIVER MUST stay in the vehicle and wait for the officer. — staying in the vehicle is out of scope
- C100 (PARK-POL-04): WHEN a traffic-control person or firefighter displays a stop sign to the driver, the DRIVER MUST stop as directed. — duty to stop at signs held by traffic control
- C112 (PARK-SPEC-04): WHEN leaving a FREEWAY on an exit ramp, the DRIVER MUST be prepared to stop at the end of the ramp. — duty to stop at the end of a ramp
- C114 (PARK-SPEC-06): WHEN experiencing a warning sign of serious drowsiness, the DRIVER MUST pull off the road, park in a safe, secure place, use a well-lit rest stop or truck stop on a busy road, lock the doors, roll up the windows and take a nap. — triggered by driver drowsiness
- C120 (PARK-SPEC-12): WHEN stuck or stranded in severe weather, the DRIVER MUST stay with the vehicle until help arrives, open a window slightly, run the motor sparingly and use emergency flashers. — being stranded in severe weather is out of scope
- C133 (PARK-TRAIL-01): WHEN making a permitted crossing of the serviced section of a road, the DRIVER of a snowmobile MUST slow down, stop and then cross at a 90-degree angle when safe. — snowmobile rule
- C134 (PARK-TRAIL-02): WHEN driving on private property and asked to stop by police, the owner or the owner's representative, the DRIVER of a snowmobile MUST stop and identify oneself. — snowmobile rule
- C135 (PARK-TRAIL-03): WHEN requested to stop by a police officer, the DRIVER of a snowmobile MUST come to a safe stop. — snowmobile rule
- C136 (PARK-TRAIL-04): WHEN a stop on the trail is necessary, the DRIVER of a snowmobile MUST select a location where the snowmobile will be visible and pull over to the right as far as possible. — snowmobile stopping on trails
- C137 (PARK-TRAIL-05): WHEN parking on the trail as part of a group, the DRIVER of a snowmobile SHOULD park the snowmobiles in single file and leave them running for visibility at night. — snowmobile parking on trails
- C138 (PARK-TRAIL-06): WHEN preparing to stop, the DRIVER of a snowmobile MUST give a visible hand signal well before stopping by extending the right arm straight up over the head with the palm flat. — snowmobile hand signal
- C139 (PARK-TRAIL-07): WHEN facing a trail stop sign, the DRIVER of a snowmobile MUST come to a complete stop. — snowmobile trail stop sign
- C140 (PARK-TRAIL-08): WHEN a trail sign warns of a stop sign ahead, the DRIVER of a snowmobile MUST prepare to stop at the upcoming stop sign. — snowmobile trail sign
- C141 (PARK-TRAIL-09): WHEN signalled to stop by an authorized person, including a police officer or a landowner on private property, the DRIVER of an off-road vehicle MUST stop and, if asked, identify oneself. — off-road vehicle rule

## Extra (no gold equivalent) (14)

- C19 (PARK-ACC-03): WHEN the driver or a passenger holds an unexpired Disabled Person Parking Permit, the DRIVER MAY use that permit as the ACCESSIBLE PARKING PERMIT until it expires.
- C20 (PARK-ACC-04): WHEN leaving the vehicle parked at an Ontario airport to fly, the DRIVER using a traveller permit MUST place the traveller permit on the dashboard or sun visor and take the regular ACCESSIBLE PARKING PERMIT along.
- C106 (PARK-EMRG-06): WHEN bringing the vehicle to a stop for an approaching EMERGENCY VEHICLE, the DRIVER MUST check ahead, both sides and rear, signal well in advance, allow others to pull over, adjust speed to move to the edge and brake gradually without a sudden change of direction.
- C108 (PARK-EMRG-08): WHEN stopped to let an EMERGENCY VEHICLE pass, the DRIVER MUST wait for it to pass, watch for additional emergency vehicles, check that the way is clear and signal before merging back into traffic.
- C109 (PARK-SPEC-01): WHEN stopped behind a large vehicle, the DRIVER MUST leave plenty of room for it to roll back when its brakes are released.
- C110 (PARK-SPEC-02): WHEN preparing to make a permitted U-turn, the DRIVER MUST signal right, check the mirror and over the shoulder, pull over to the right side of the road and stop before signalling left.
- C111 (PARK-SPEC-03): WHEN stopping to begin a three-point turn, the DRIVER MUST stop on the far right parallel to and no more than 30 centimetres from the curb, or as far as possible off the travelled road if there is no curb, without blocking an entrance or traffic.
- C116 (PARK-SPEC-08): WHEN needing to respond personally to a message or make a hand-held call or text, the DRIVER MUST carefully pull over to a safe area before using the device, UNLESS calling 911 in an emergency.
- C121 (PARK-SPEC-13): WHEN the service brakes fail, the DRIVER MUST try pumping the brake pedal, apply the parking brake gently but firmly while holding its release button if pumping fails, and once stopped call for help without driving away.
- C127 (PARK-SPEC-19): WHEN the collision has occurred, the DRIVER involved in a collision MUST stay at the scene or return immediately and give all possible assistance.
- C128 (PARK-SPEC-20): WHEN coming upon a collision and police or other officials have not arrived, the DRIVER not involved in a collision SHOULD stop to offer help.
- C129 (PARK-SPEC-21): WHEN stopped at a collision involving injuries, possible fuel leaks or serious vehicle damage, the DRIVER MUST turn off engines, turn on emergency flashers and warn approaching traffic without placing flares near a vehicle.
- C131 (PARK-SPEC-23): WHEN no one is injured and the stopped vehicles cannot be moved off the road, the DRIVER involved in a collision MUST set up warning signals or flares far enough away for other traffic to slow or stop.
- C132 (PARK-SPEC-24): WHEN holding up a line of traffic, the DRIVER towing a trailer MUST signal, pull over and let the other vehicles pass.

## Covered gold rules (81)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C25
- PARK-LOC-03 ← C8
- PARK-LOC-04 ← C9
- PARK-LOC-05 ← C10
- PARK-LOC-06 ← C11
- PARK-LOC-07 ← C12
- PARK-LOC-08 ← C13
- PARK-LOC-09 ← C14
- PARK-LOC-10 ← C15
- PARK-LOC-11 ← C16
- PARK-LOC-12 ← C115
- PARK-LOC-13 ← C124
- PARK-LOC-14 ← C113
- PARK-LOC-16 ← C60
- PARK-LOC-17 ← C92
- PARK-LOC-18 ← C72
- PARK-SIGN-01 ← C2
- PARK-SIGN-02 ← C3
- PARK-SIGN-03 ← C4
- PARK-SIGN-04 ← C5
- PARK-ACC-01 ← C17
- PARK-ACC-02 ← C18
- PARK-DOOR-01 ← C21
- PARK-DOOR-02 ← C21
- PARK-DOOR-03 ← C23
- PARK-DOOR-04 ← C125
- PARK-PAR-01 ← C27
- PARK-PAR-02 ← C28
- PARK-PAR-03 ← C29
- PARK-PAR-04 ← C30
- PARK-PAR-05 ← C31
- PARK-PAR-06 ← C33
- PARK-PAR-07 ← C34
- PARK-PAR-08 ← C35, C36
- PARK-PAR-09 ← C36
- PARK-PAR-10 ← C32
- PARK-PAR-11 ← C32
- PARK-HILL-01 ← C38
- PARK-HILL-02 ← C39
- PARK-HILL-03 ← C40
- PARK-RS-01 ← C42
- PARK-RS-02 ← C43
- PARK-RS-03 ← C44, C45
- PARK-RS-04 ← C45
- PARK-RS-05 ← C44
- PARK-RS-06 ← C46
- PARK-RS-07 ← C47
- PARK-RS-08 ← C48
- PARK-RS-10 ← C42
- PARK-RS-11 ← C43
- PARK-RS-12 ← C44
- PARK-OUT-01 ← C51
- PARK-OUT-02 ← C52
- PARK-OUT-03 ← C53
- PARK-OUT-04 ← C53
- PARK-OUT-05 ← C54
- PARK-OUT-06 ← C55
- PARK-OUT-07 ← C55
- PARK-OUT-08 ← C52
- PARK-OUT-09 ← C51
- PARK-COND-01 ← C117
- PARK-COND-02 ← C118
- PARK-COND-03 ← C124
- PARK-COND-04 ← C119
- PARK-COND-05 ← C122
- PARK-COND-06 ← C123
- PARK-COND-07 ← C122
- PARK-COND-08 ← C126
- PARK-COND-09 ← C130
- PARK-PULL-01 ← C103
- PARK-PULL-02 ← C103
- PARK-PULL-03 ← C104, C105
- PARK-PULL-04 ← C104
- PARK-PULL-06 ← C98
- PARK-PULL-07 ← C98
- PARK-PULL-08 ← C104
- PARK-PULL-09 ← C98
- PARK-PULL-10 ← C101
- PARK-PULL-11 ← C102
- PARK-PULL-12 ← C107

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| INTERSECTION STOP POSITION | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
| SCHOOL BUS | (no gold equivalent) |
| MEDIAN STRIP | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| FREEWAY | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
