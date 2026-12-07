# Semantic match: mto_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 74 covered, 10 partial, 6 missing |
| Extracted rules (120) | 63 match, 0 conflict, 0 duplicate, 47 out of scope, 10 extra |

## Partial gold rules (10)

- **PARK-GEN-02** (exception; conditions and exceptions): C15 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C15 (PARK-DOOR-04): WHEN leaving the vehicle parked, the DRIVER MUST turn off the ignition and lights, remove the key and lock the door.
- **PARK-GEN-04** (exception; conditions and exceptions): C17 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... stranded in severe weather".
  - gold: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
  - C17 (PARK-DOOR-06): WHEN parked more than 10 seconds, the DRIVER MUST turn off the vehicle.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-LOC-02): WHEN parking along a road, the DRIVER MUST NOT park on the travelled part of the road.
- **PARK-LOC-02** (exception; conditions and exceptions): C3 omits gold's exceptions for "watch an animal" and "fog, blowing snow or a whiteout" and the road-with-shoulder condition.
  - gold: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
  - C3 (PARK-LOC-03): WHEN needing to make a roadside stop, the DRIVER MUST drive off the travelled road onto the shoulder.
- **PARK-LOC-17** (condition; conditions and exceptions): C76 applies only "when there is not enough room beyond"; gold says generally "SHOULD NOT stop in the middle of the tracks".
  - gold: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
  - C76 (PARK-RAIL-04): WHEN there is not enough room beyond a railway crossing to clear the tracks completely, the DRIVER SHOULD NOT enter and risk stopping on the tracks.
- **PARK-ACC-02** (exception; conditions and exceptions): C19 exception only needs a displayed permit; gold also requires "the stop is to pick up or drop off passengers with disabilities".
  - gold: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
  - C19 (PARK-ACC-02): WHEN a curb area is reserved for picking up or dropping off passengers with disabilities, the DRIVER MUST NOT stand or stop there, UNLESS an ACCESSIBLE PERMIT belonging to the DRIVER or a passenger is displayed in the windshield.
- **PARK-SEC-01** (condition; conditions and exceptions): C30 applies only "after parallel parking or parking on a hill"; gold applies whenever "the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C30 (PARK-PAR-09): WHEN leaving the vehicle parked after parallel parking or parking on a hill, the DRIVER MUST set the parking brake and select park for an automatic transmission or first or reverse gear for a manual transmission.
- **PARK-COND-04** (condition; conditions and exceptions): C100 covers only "visibility in blowing snow"; gold covers "blowing snow or a whiteout".
  - gold: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
  - C100 (PARK-SPEC-06): WHEN visibility in blowing snow is near zero or decreasing rapidly, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area and wait for conditions to improve.
- **PARK-PULL-05** (condition; conditions and exceptions): C91 applies "when pulling aside to let an EMERGENCY VEHICLE pass"; gold applies "when approaching a stopped EMERGENCY VEHICLE or tow truck".
  - gold: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
  - C91 (PARK-EMER-04): WHEN pulling aside to let an EMERGENCY VEHICLE pass, the DRIVER MUST keep the shoulder, intersections and highway ramps clear and stop parallel to the roadway.
- **PARK-PULL-08** (condition; conditions and exceptions): C91 keeps shoulder clear only "when pulling aside"; gold forbids "drive on or block the shoulder" whenever an EV approaches on a freeway.
  - gold: WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder.
  - C91 (PARK-EMER-04): WHEN pulling aside to let an EMERGENCY VEHICLE pass, the DRIVER MUST keep the shoulder, intersections and highway ramps clear and stop parallel to the roadway.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.

## Duplicates (0)

None.

## Out of scope (47)

- C13 (PARK-DOOR-02): WHEN opening the driver's door after parking, the DRIVER SHOULD use the right hand to open it while checking over the shoulder. — hand used to open the door is a human-only action
- C43 (PARK-SIDE-07): WHEN slowing for a roadside stop or parallel parking, the DRIVER of a manual-transmission vehicle MAY downshift to a lower gear without coasting with the foot on the clutch. — manual gear shifting and coasting are out of scope
- C49 (PARK-CTRL-01): WHEN police direct traffic, the DRIVER MUST follow their stopping or proceeding directions even if they differ from lights or signs. — duty to stop for police direction is out of scope
- C51 (PARK-CTRL-03): WHEN stopped after being pulled over by police, the DRIVER MUST stay in the vehicle and wait for the officer. — staying in the vehicle is out of scope
- C53 (PARK-CTRL-05): WHEN pedestrians are crossing at a PEDESTRIAN CROSSOVER or school crossing OR a guard is conducting a crossing, the DRIVER or cyclist MUST stop before the crossing line or crossing and yield the whole roadway until all pedestrians and the guard have crossed and are safely on the sidewalk. — duty to stop at crossings is out of scope
- C54 (PARK-CTRL-06): WHEN approaching a SCHOOL BUS with overhead amber lights flashing, the DRIVER MUST slow down and prepare to stop, UNLESS approaching from the front on a road with a MEDIAN. — school bus stopping duty is out of scope
- C55 (PARK-CTRL-07): WHEN approaching a SCHOOL BUS from behind AND its overhead red lights are flashing or its stop arm is activated, the DRIVER MUST stop at least 20 metres behind it. — school bus stopping duty is out of scope
- C56 (PARK-CTRL-08): WHEN approaching a SCHOOL BUS from the front AND its overhead red lights are flashing or its stop arm is activated, the DRIVER MUST stop at a safe distance for children to get off and cross in front, UNLESS the road has a MEDIAN. — school bus stopping duty is out of scope
- C57 (PARK-CTRL-09): WHEN stopped for the red lights or stop arm of a SCHOOL BUS, the DRIVER MUST remain stopped until the bus moves, its overhead red lights stop flashing and its stop arm folds away. — school bus stopping duty is out of scope
- C58 (PARK-CTRL-10): WHEN facing a stop sign or steady red traffic light at an intersection, the DRIVER MUST come to a complete stop behind the marked STOP LINE or, if none, at the CROSSWALK marked or unmarked; if neither exists stop at the sidewalk edge or, without a sidewalk, at the intersection edge, UNLESS a police officer directs otherwise. — duty to stop at signs and signals is out of scope
- C59 (PARK-CTRL-11): WHEN approaching an intersection on a main road AND traffic blocks the intersection, the DRIVER MUST stop before entering and wait for the traffic ahead to move on, UNLESS turning left or right. — stop required by traffic is out of scope
- C60 (PARK-CTRL-12): WHEN facing a yield sign, the DRIVER MUST slow down or stop if necessary and wait until the way is clear of conflicting traffic before proceeding. — yield sign stopping duty is out of scope
- C61 (PARK-CTRL-13): WHEN stopped at an intersection for a stop sign, the DRIVER MUST wait until the way is clear before proceeding. — stop sign duty is out of scope
- C62 (PARK-CTRL-14): WHEN stopped at an intersection with stop signs at all corners, the DRIVER MUST yield to the vehicle that first came to a complete stop, yielding to the vehicle on the right if both stopped at the same time. — right-of-way at all-way stops is out of scope
- C63 (PARK-CTRL-15): WHEN a school-crossing guard displays a red and white stop sign, the DRIVER MUST stop before the crossing and remain stopped until everyone including the guard has cleared the entire roadway and it is safe to proceed. — duty to stop for crossing guard is out of scope
- C65 (PARK-CTRL-17): WHEN at a streetcar stop where passengers are getting on or off, the DRIVER MUST stay at least two metres behind the rear doors, UNLESS an area has been set aside for streetcar passengers. — streetcar stopping duty is out of scope
- C67 (PARK-CTRL-19): WHEN a traffic-control person or firefighter displays a stop sign, the DRIVER MUST stop as directed. — duty to stop for traffic-control person is out of scope
- C68 (PARK-CTRL-20): WHEN facing a steady yellow traffic light, the DRIVER MUST stop if it is safe to do so, otherwise proceed with caution. — signal stopping duty is out of scope
- C69 (PARK-CTRL-21): WHEN stopped at a steady red traffic light, the DRIVER MUST wait until the light is green and the intersection clear before proceeding, UNLESS making a permitted turn after yielding and checking that the way is clear OR a signal arrow or police officer directs the movement. — signal stopping duty is out of scope
- C70 (PARK-CTRL-22): WHEN a yellow arrow follows the left-turn green arrow, the DRIVER MUST refrain from starting a left turn and stop if safe, otherwise complete the turn with caution. — signal stopping duty is out of scope
- C71 (PARK-CTRL-23): WHEN facing a flashing red traffic light or a flashing red beacon above an intersection or stop sign, the DRIVER MUST come to a complete stop and move through only when it is safe. — signal stopping duty is out of scope
- C72 (PARK-CTRL-24): WHEN intersection lights are not operating during a power loss, the DRIVER MUST use the intersection as an all-way stop, yielding to vehicles in it and to vehicles entering from the right before proceeding cautiously. — signal outage procedure is out of scope
- C73 (PARK-RAIL-01): WHEN approaching a railway crossing, the DRIVER MUST watch for crossing signs, prepare to stop, slow down, listen and look both ways before crossing. — duty to stop at railway crossings is out of scope
- C74 (PARK-RAIL-02): WHEN a train is coming at a railway crossing, the DRIVER MUST stop at least five metres from the nearest rail or gate and wait until sure all trains have passed. — duty to stop for trains is out of scope
- C75 (PARK-RAIL-03): WHEN railway signals are flashing OR a gate or barrier is down, lowering or rising, the DRIVER MUST wait before crossing until the lights stop flashing and any gate or barrier has risen. — duty to stop at railway signals is out of scope
- C77 (PARK-RAIL-05): WHEN approaching any railway crossing, the DRIVER of a SCHOOL BUS MUST stop whether or not gates or signal lights protect the crossing. — school bus railway stop duty is out of scope
- C78 (PARK-RAIL-06): WHEN a railway crossing is not protected by gates, signal lights or a stop sign, the DRIVER of a bus or other public vehicle subject to the crossing-stop requirement MUST stop at the crossing. — bus railway stop duty is out of scope
- C79 (PARK-RAIL-07): WHEN following a bus approaching a railway crossing, the DRIVER MUST watch the bus and prepare to stop behind it. — stop required by traffic is out of scope
- C80 (PARK-RAIL-08): WHEN approaching a railway crossing with a stop sign, the DRIVER MUST stop, UNLESS a flagman directs otherwise. — stop sign duty is out of scope
- C81 (PARK-WAIT-01): WHEN stopped behind a large vehicle, the DRIVER MUST leave plenty of room for it to roll back. — spacing when stopped in traffic, not parking
- C82 (PARK-WAIT-02): WHEN approaching an anticipated stop, the DRIVER MUST check mirrors, begin braking early and press the brake firmly and evenly with the right foot to stop smoothly. — braking technique, not parking
- C83 (PARK-WAIT-03): WHEN stopped waiting to turn left OR stopped waiting to turn right where being pushed forward could endanger crossing pedestrians, the DRIVER MUST keep the front wheels straight until able to turn. — turning technique while stopped in traffic
- C84 (PARK-WAIT-04): WHEN stopped at an intersection, the DRIVER MUST prevent rolling forward or backward and move forward to check or proceed only when traffic conditions allow; do not back up if stopped beyond the STOP LINE. — intersection stop technique, not parking
- C85 (PARK-WAIT-05): WHEN stopping behind another vehicle at an intersection, the DRIVER MUST leave enough space to pull out and pass without backing up. — spacing when stopped in traffic, not parking
- C86 (PARK-WAIT-06): WHEN stopped waiting for green or for the way through an intersection to clear, the DRIVER MUST keep checking traffic all around and look left, ahead and right just before entering. — intersection scanning, not parking
- C87 (PARK-WAIT-07): WHEN stopped at an intersection AND it becomes safe to start, the DRIVER MUST move ahead within four to five seconds. — intersection start timing, not parking
- C95 (PARK-SPEC-01): WHEN experiencing a warning sign of serious drowsiness, the DRIVER MUST pull off the road and park in a safe, secure place, using a well-lit rest stop or truck stop on a busy road, then lock the doors, roll up the windows and nap. — triggered by drowsiness, a human state
- C101 (PARK-SPEC-07): WHEN stuck or stranded in severe weather, the DRIVER MUST stay with the vehicle until help arrives, open a window slightly, run the motor sparingly and use emergency flashers. — being stranded in severe weather is out of scope
- C112 (PARK-TRAIL-01): WHEN crossing the serviced section of a road where snowmobile crossing is permitted, the DRIVER of a snowmobile MUST slow down and stop before proceeding across at a 90-degree angle. — snowmobile rule
- C113 (PARK-TRAIL-02): WHEN on private property AND asked to stop by police, the owner or the owner's representative, the DRIVER of a snowmobile MUST stop and identify oneself. — snowmobile rule
- C114 (PARK-TRAIL-03): WHEN requested to stop by a police officer, the DRIVER of a snowmobile MUST come to a safe stop. — snowmobile rule
- C115 (PARK-TRAIL-04): WHEN needing to stop on a trail, the DRIVER of a snowmobile MUST select a location where the snowmobile will be visible and pull as far right as possible. — snowmobile stopping on trails
- C116 (PARK-TRAIL-05): WHEN parking on a trail with a group, the DRIVER of a snowmobile SHOULD park the snowmobiles in single file and leave them running for visibility at night. — snowmobile parking on trails
- C117 (PARK-TRAIL-06): WHEN preparing to stop, the DRIVER of a snowmobile MUST signal well before stopping by extending the right arm straight up over the head with the palm flat, making sure others can see the signal. — snowmobile hand signal
- C118 (PARK-TRAIL-07): WHEN facing a trail stop sign, the DRIVER of a snowmobile MUST come to a complete stop. — snowmobile trail sign
- C119 (PARK-TRAIL-08): WHEN a trail sign warns of a stop ahead, the DRIVER of a snowmobile MUST prepare to stop at the upcoming stop sign. — snowmobile trail sign
- C120 (PARK-TRAIL-09): WHEN signalled to stop by a police officer or other authorized person, including the landowner on private property, the DRIVER of an off-road vehicle MUST stop and properly identify oneself if asked. — off-road vehicle rule

## Extra (no gold equivalent) (10)

- C20 (PARK-ACC-03): WHEN the applicable permit is an unexpired Disabled Person Parking Permit, the DRIVER MAY use it as the ACCESSIBLE PERMIT.
- C21 (PARK-ACC-04): WHEN leaving the vehicle parked at an Ontario airport using the traveller permit, the DRIVER holding a traveller permit MUST place the traveller permit on the dashboard or sun visor and take the regular permit along.
- C32 (PARK-PAR-11): WHEN positioning for the parallel parking task, the DRIVER MUST stop completely in front of the empty space, parallel to the parked vehicle ahead of it and at least 60 centimetres from that vehicle.
- C92 (PARK-EMER-05): WHEN pulling over for an approaching EMERGENCY VEHICLE, the DRIVER MUST check ahead, both sides and mirrors, signal well in advance, adjust speed to merge to the side, allow others to pull over and brake gradually to a stop.
- C94 (PARK-EMER-07): WHEN stopped to let an EMERGENCY VEHICLE pass, the DRIVER MUST wait for it to pass, watch for additional emergency vehicles, check the way is clear and signal before re-entering traffic.
- C97 (PARK-SPEC-03): WHEN needing to respond personally to a call or text or make a call or send a text while driving, the DRIVER MUST carefully pull over to a safe area first.
- C102 (PARK-SPEC-08): WHEN service brakes fail, the DRIVER MUST try pumping the brake pedal and, if this fails, apply the parking brake gently but firmly while holding the release button; once stopped, call for help and do not drive away.
- C108 (PARK-SPEC-14): WHEN involved in a collision, the DRIVER MUST stay at the scene or return immediately and give all possible assistance.
- C109 (PARK-SPEC-15): WHEN not personally involved in a collision AND police or other officials have not arrived, the DRIVER SHOULD stop to offer help.
- C111 (PARK-SPEC-17): WHEN vehicles cannot be moved off-road after a collision without injuries, the DRIVER MUST set up warning signals or flares far enough away to give approaching traffic time to slow down or stop.

## Covered gold rules (74)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C16
- PARK-LOC-03 ← C4
- PARK-LOC-04 ← C5
- PARK-LOC-05 ← C6
- PARK-LOC-06 ← C7
- PARK-LOC-07 ← C8
- PARK-LOC-08 ← C9
- PARK-LOC-09 ← C9
- PARK-LOC-10 ← C10
- PARK-LOC-11 ← C11
- PARK-LOC-12 ← C96
- PARK-LOC-13 ← C105
- PARK-LOC-14 ← C66
- PARK-LOC-15 ← C99
- PARK-LOC-16 ← C52
- PARK-LOC-18 ← C64
- PARK-ACC-01 ← C18
- PARK-DOOR-01 ← C12
- PARK-DOOR-02 ← C12
- PARK-DOOR-03 ← C14
- PARK-DOOR-04 ← C106
- PARK-PAR-01 ← C22
- PARK-PAR-02 ← C23
- PARK-PAR-03 ← C24
- PARK-PAR-04 ← C25
- PARK-PAR-05 ← C25, C31
- PARK-PAR-06 ← C26
- PARK-PAR-07 ← C27
- PARK-PAR-08 ← C28, C29
- PARK-PAR-09 ← C33
- PARK-PAR-10 ← C38
- PARK-PAR-11 ← C38
- PARK-HILL-01 ← C34
- PARK-HILL-02 ← C35
- PARK-HILL-03 ← C36
- PARK-RS-01 ← C37
- PARK-RS-02 ← C38
- PARK-RS-03 ← C39, C40
- PARK-RS-04 ← C40
- PARK-RS-05 ← C39
- PARK-RS-06 ← C41
- PARK-RS-07 ← C42
- PARK-RS-08 ← C42
- PARK-RS-10 ← C37
- PARK-RS-11 ← C38
- PARK-RS-12 ← C39
- PARK-OUT-01 ← C44
- PARK-OUT-02 ← C45
- PARK-OUT-03 ← C46
- PARK-OUT-04 ← C44
- PARK-OUT-05 ← C47
- PARK-OUT-06 ← C48
- PARK-OUT-07 ← C48
- PARK-OUT-08 ← C45
- PARK-OUT-09 ← C44
- PARK-COND-01 ← C98
- PARK-COND-02 ← C98
- PARK-COND-03 ← C105
- PARK-COND-05 ← C103
- PARK-COND-06 ← C104
- PARK-COND-07 ← C103
- PARK-COND-08 ← C107
- PARK-COND-09 ← C110
- PARK-PULL-01 ← C90
- PARK-PULL-02 ← C90
- PARK-PULL-03 ← C91
- PARK-PULL-04 ← C91
- PARK-PULL-06 ← C50
- PARK-PULL-07 ← C50
- PARK-PULL-09 ← C50
- PARK-PULL-10 ← C88
- PARK-PULL-11 ← C89
- PARK-PULL-12 ← C93

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARKING |
| ACCESSIBLE PERMIT | ACCESSIBLE PARKING PERMIT |
| BLIND SPOT | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| MEDIAN | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
