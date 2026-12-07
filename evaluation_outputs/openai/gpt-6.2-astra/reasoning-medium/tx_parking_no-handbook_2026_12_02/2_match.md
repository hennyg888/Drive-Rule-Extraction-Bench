# Semantic match: tx_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 27 covered, 7 partial, 25 missing |
| Extracted rules (37) | 31 match, 0 conflict, 0 duplicate, 2 out of scope, 4 extra |

## Partial gold rules (7)

- **PARK-NPSS-04** (exception; conditions and exceptions): C5 adds "UNLESS the municipal governing body has indicated a different length"; gold has only the temporary-stop exception.
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-STOP-05): WHEN between a SAFETY ZONE and the adjacent curb OR within 30 feet of a point on the curb immediately opposite an end of the SAFETY ZONE, the DRIVER MUST NOT STOP, UNLESS a TRAFFIC EXCEPTION applies OR the municipal governing body has indicated a different length by signs or markings and the vehicle is outside the indicated restricted area.
- **PARK-NPSS-07** (exception; conditions and exceptions): C8 adds "UNLESS a TRAFFIC EXCEPTION applies"; gold allows no exception for stopping on railroad tracks.
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C8 (PARK-STOP-08): WHEN on a railroad track, the DRIVER MUST NOT STOP, UNLESS a TRAFFIC EXCEPTION applies.
- **PARK-NPS-05** (condition; conditions and exceptions): C15 adds "the entrance is properly marked with a sign"; gold bans parking opposite within 75 feet without that condition.
  - gold: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C14 (PARK-STND-05): WHEN on the fire station side of a street within 20 feet of the driveway entrance to the station, the DRIVER MUST NOT STAND or PARK, UNLESS a TRAFFIC EXCEPTION applies.
  - C15 (PARK-STND-06): WHEN on the side of a street opposite a fire station driveway entrance AND within 75 feet of the entrance AND the entrance is properly marked with a sign, the DRIVER MUST NOT STAND or PARK, UNLESS a TRAFFIC EXCEPTION applies.
- **PARK-HWY-04** (condition; conditions and exceptions): C22 applies only with "insufficient light to reveal a person or vehicle at 1,000 feet"; gold applies at any night on such highway.
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
  - C22 (PARK-ROAD-02): WHEN the vehicle is parked or stopped on a ROADWAY or adjacent shoulder at night AND there is insufficient light to reveal a person or vehicle at 1,000 feet on the HIGHWAY, the DRIVER MUST display a white or amber light visible from 1,000 feet to the front and a red light visible from 1,000 feet to the rear, with at least one light as near as practicable to the side nearest passing traffic.
- **PARK-DIS-01** (condition; conditions and exceptions): C30 says only "MUST NOT park there"; gold also forbids to "STOP or STAND the vehicle in the space".
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C30 (PARK-ACC-01): WHEN a parking space or area is designated for persons with disabilities, the DRIVER MUST NOT park there, UNLESS the vehicle displays an ACCESSIBLE PARKING CREDENTIAL and is being used by or for transportation of the person entitled to the credential.
- **PARK-DIS-04** (condition; conditions and exceptions): C32 says "MUST NOT park so as to block"; gold covers "parking, stopping or standing".
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C32 (PARK-ACC-03): WHEN a curb ramp or other architectural improvement is designed to aid access by persons with disabilities, the DRIVER MUST NOT park so as to block the improvement.
- **PARK-PAR-08** (condition; faithfulness): C24/C25 say "within 18 inches"; gold requires "6 to 18 inches from the curb", omitting the 6-inch minimum.
  - gold: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
  - C24 (PARK-POS-01): WHEN stopping or parking at the side of a two-way ROADWAY, the DRIVER MUST place the right-hand wheels parallel to and within 18 inches of the right-hand curb or edge of the ROADWAY, UNLESS angle parking is authorized at the location.
  - C25 (PARK-POS-02): WHEN stopping or parking at the side of a one-way ROADWAY, the DRIVER MUST face in the authorized direction of traffic and park parallel with the right-hand wheels within 18 inches of the right curb or edge or the left-hand wheels within 18 inches of the left curb or edge, UNLESS a local ordinance otherwise regulates stopping or parking there.

## Conflicting extracted rules (0)


## Missing gold rules (25)

- PARK-GEN-01: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-DIS-02: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-03: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-07: WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.
- PARK-LEAVE-01: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
- PARK-LEAVE-02: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
- PARK-LEAVE-03: WHEN leaving a parking space, the DRIVER MUST signal to notify other DRIVERS.
- PARK-ENF-01: WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
- PARK-ENF-02: WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.
- PARK-BRK-01: WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.
- PARK-CO-01: WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.
- PARK-CO-02: WHEN the car is parked, the DRIVER MUST NOT leave the motor running with the windows closed.
- PARK-CO-03: WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (0)

None.

## Out of scope (2)

- C36 (PARK-EXIT-04): WHEN a vehicle door is open on the side available to moving traffic, the DRIVER or passenger MUST NOT leave it open longer than necessary to load or unload a passenger. — about people loading or unloading passengers through an open door, out of scope
- C37 (PARK-EXIT-05): WHEN a child younger than 7 is in a vehicle AND no individual in the vehicle aged 14 or older attends the child, the DRIVER MUST NOT intentionally or knowingly leave the child in the vehicle for longer than 5 minutes. — about leaving a child unattended in a vehicle, concerns people in the vehicle

## Extra (no gold equivalent) (4)

- C19 (PARK-LOC-03): WHEN an applicable official sign or authorized curb or pavement marking regulates use of the parking location, the DRIVER MUST observe the indicated restriction, including its hours, time limit and restrictions on who may use the space, UNLESS a legal exemption applies.
- C20 (PARK-LOC-04): WHEN moving a vehicle not lawfully under the DRIVER's control, the DRIVER MUST NOT place it in a prohibited parking location or away from the curb an unlawful distance.
- C26 (PARK-POS-03): WHEN angle parking is authorized at the location, the DRIVER MAY park at the indicated angle to the curb.
- C35 (PARK-EXIT-03): WHEN a vehicle door is on the side available to moving traffic, the DRIVER or passenger MUST NOT open the door, UNLESS it is reasonably safe to open it and it can be opened without interfering with the movement of other traffic.

## Covered gold rules (27)

- PARK-GEN-02 ← C33
- PARK-GEN-03 ← C33
- PARK-NPSS-01 ← C1
- PARK-NPSS-02 ← C2, C4
- PARK-NPSS-03 ← C3
- PARK-NPSS-05 ← C6
- PARK-NPSS-06 ← C7
- PARK-NPSS-08 ← C9
- PARK-NPS-01 ← C10
- PARK-NPS-02 ← C11
- PARK-NPS-03 ← C12
- PARK-NPS-04 ← C13
- PARK-NPS-06 ← C16, C18
- PARK-NP-01 ← C17
- PARK-NP-02 ← C18
- PARK-HWY-01 ← C21
- PARK-HWY-02 ← C21
- PARK-HWY-03 ← C21
- PARK-HWY-05 ← C22, C23
- PARK-DIS-03 ← C30
- PARK-DIS-05 ← C31
- PARK-PAR-05 ← C24
- PARK-HILL-01 ← C34
- PARK-HILL-02 ← C28
- PARK-HILL-03 ← C27
- PARK-HILL-04 ← C29
- PARK-BIKE-01 ← C2

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| TRAFFIC EXCEPTION | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| ACCESSIBLE PARKING CREDENTIAL | (no gold equivalent) |
| SECURE REMOTE STARTER | (no gold equivalent) |
