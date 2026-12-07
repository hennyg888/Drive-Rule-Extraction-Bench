# Semantic match: tx_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 16 covered, 14 partial, 29 missing |
| Extracted rules (40) | 27 match, 0 conflict, 0 duplicate, 1 out of scope, 12 extra |

## Partial gold rules (14)

- **PARK-NPSS-07** (exception; conditions and exceptions): C8 adds "UNLESS the halt is necessary to avoid conflict... OR complying"; gold has no exception for stopping on railroad tracks.
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C8 (PARK-STOP-08): WHEN on a railroad track, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NPS-01** (exception; conditions and exceptions): C10 adds "UNLESS the halt is momentarily to pick up or discharge a passenger"; gold bans standing "whether occupied or not" without it.
  - gold: WHEN in front of a public or private driveway, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C10 (PARK-STND-01): WHEN in front of a public or private driveway, the DRIVER MUST NOT STAND or PARK the vehicle, UNLESS the halt is momentarily to pick up or discharge a passenger OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NPS-02** (exception; conditions and exceptions): C11 adds "UNLESS the halt is momentarily to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C11 (PARK-STND-02): WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT STAND or PARK the vehicle, UNLESS the halt is momentarily to pick up or discharge a passenger OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NPS-03** (exception; conditions and exceptions): C12 adds "UNLESS the halt is momentarily to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C12 (PARK-STND-03): WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT STAND or PARK the vehicle, UNLESS the halt is momentarily to pick up or discharge a passenger OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NPS-04** (exception; conditions and exceptions): C13 adds "UNLESS the halt is momentarily to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C13 (PARK-STND-04): WHEN within 30 feet on the approach to a flashing signal, stop sign, yield sign or traffic-control signal located at the side of a ROADWAY, the DRIVER MUST NOT STAND or PARK the vehicle, UNLESS the halt is momentarily to pick up or discharge a passenger OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NPS-05** (exception; conditions and exceptions): C14/C15 add "UNLESS the halt is momentarily to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C14 (PARK-STND-05): WHEN within 20 feet of the driveway entrance to a fire station on the same side of the street, the DRIVER MUST NOT STAND or PARK the vehicle, UNLESS the halt is momentarily to pick up or discharge a passenger OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
  - C15 (PARK-STND-06): WHEN on the side of the street opposite a fire station driveway entrance AND within 75 feet of the entrance AND the entrance is properly marked with a sign, the DRIVER MUST NOT STAND or PARK the vehicle, UNLESS the halt is momentarily to pick up or discharge a passenger OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NPS-06** (exception; conditions and exceptions): C16 adds "UNLESS the halt is momentarily to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.
  - C16 (PARK-STND-07): WHEN an OFFICIAL SIGN prohibits standing at the location at that time, the DRIVER MUST NOT STAND or PARK the vehicle, UNLESS the halt is momentarily to pick up or discharge a passenger OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NP-01** (exception; conditions and exceptions): C17 adds "UNLESS temporarily to load or unload merchandise or passengers"; gold says "whether occupied or not" with no exception.
  - gold: WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, whether occupied or not.
  - C17 (PARK-BAN-01): WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, UNLESS the halt is temporarily to load or unload merchandise or passengers OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-NP-02** (exception; conditions and exceptions): C18 adds "UNLESS temporarily to load or unload merchandise or passengers"; gold has no exception.
  - gold: WHEN at any place where an official sign prohibits parking, the DRIVER MUST NOT PARK the vehicle.
  - C18 (PARK-BAN-02): WHEN an OFFICIAL SIGN prohibits parking at the location at that time, the DRIVER MUST NOT PARK the vehicle, UNLESS the halt is temporarily to load or unload merchandise or passengers OR the halt is necessary to avoid conflict with other traffic OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-HWY-02** (exception; conditions and exceptions): C23 lifts the width requirement when "the vehicle is disabled"; gold "MUST leave plenty of room for others to pass" has no exception.
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.
  - C23 (PARK-ROAD-01): WHEN on the main traveled part of a HIGHWAY outside both a BUSINESS DISTRICT and a RESIDENCE DISTRICT, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS leaving the main traveled part to halt is not practicable AND an unobstructed width beside the vehicle remains open for other vehicles to pass AND the vehicle is in clear view for at least 200 feet in each direction on the HIGHWAY OR the vehicle is disabled on the paved or main traveled part and stopping and temporarily leaving it there cannot be avoided.
- **PARK-HWY-03** (exception; conditions and exceptions): C23 lifts the 200-foot visibility requirement when "the vehicle is disabled"; gold has no such exception.
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.
  - C23 (PARK-ROAD-01): WHEN on the main traveled part of a HIGHWAY outside both a BUSINESS DISTRICT and a RESIDENCE DISTRICT, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS leaving the main traveled part to halt is not practicable AND an unobstructed width beside the vehicle remains open for other vehicles to pass AND the vehicle is in clear view for at least 200 feet in each direction on the HIGHWAY OR the vehicle is disabled on the paved or main traveled part and stopping and temporarily leaving it there cannot be avoided.
- **PARK-DIS-01** (action; faithfulness): C27 only says "MUST NOT PARK"; gold says "MUST NOT PARK, STOP or STAND" in the space.
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C27 (PARK-ACCS-01): WHEN using an ACCESSIBLE SPACE, the DRIVER MUST NOT PARK the vehicle, UNLESS the vehicle is being operated by or for the transportation of a person with a qualifying disability AND the vehicle properly displays an ACCESSIBLE CREDENTIAL applicable to that use.
- **PARK-DIS-03** (condition; scope): C27 limits use to parking in an accessible space; gold bars any use of the card "UNLESS transporting the disabled person".
  - gold: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
  - C27 (PARK-ACCS-01): WHEN using an ACCESSIBLE SPACE, the DRIVER MUST NOT PARK the vehicle, UNLESS the vehicle is being operated by or for the transportation of a person with a qualifying disability AND the vehicle properly displays an ACCESSIBLE CREDENTIAL applicable to that use.
- **PARK-DIS-05** (condition; conditions and exceptions): C28 covers an "ACCESS AISLE" adjacent to a space; gold also covers "a striped area in front of a business entrance".
  - gold: WHEN at a striped area adjacent to a DISABLED PARKING SPACE OR a striped area in front of a business entrance adjacent to a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK in the striped area.
  - C28 (PARK-ACCS-02): WHEN parking the vehicle would block an ACCESS AISLE, the DRIVER MUST NOT PARK the vehicle in that position.

## Conflicting extracted rules (0)


## Missing gold rules (29)

- PARK-GEN-01: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-HWY-04: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
- PARK-HWY-05: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
- PARK-DIS-02: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
- PARK-DIS-04: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-03: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-07: WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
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

## Out of scope (1)

- C40 (PARK-EMER-01): WHEN responding to an emergency call OR pursuing an actual or suspected law violator OR responding to but not returning from a fire alarm OR directing or diverting traffic for public safety OR conducting an authorized police escort, the DRIVER of an AUTHORIZED EMERGENCY VEHICLE MAY STAND or PARK despite an otherwise applicable rule of the road, subject to the emergency operation requirements. — emergency vehicle operating privileges, which the scope notes exclude

## Extra (no gold equivalent) (12)

- C19 (PARK-BAN-03): WHEN an OFFICIAL TRAFFIC CONTROL DEVICE establishes an applicable parking, stopping or standing restriction, the DRIVER MUST comply with the restriction shown by the device, UNLESS a police officer directs otherwise.
- C20 (PARK-BAN-04): WHEN a vehicle is not lawfully under the control of the PERSON, the PERSON MUST NOT move the vehicle into a location where state law prohibits stopping, standing or parking as applicable or move it far enough from a curb to make its parking unlawful.
- C21 (PARK-BAN-05): WHEN an applicable OFFICIAL SIGN prohibits overnight parking by commercial motor vehicles on the street, the DRIVER of a commercial motor vehicle subject to the restriction MUST NOT PARK the vehicle overnight on that street.
- C22 (PARK-BAN-06): WHEN parking in a highway rest area, the DRIVER MUST NOT PARK in a manner that precludes reasonable use of the rest area by others.
- C25 (PARK-ROAD-03): WHEN stopping or parking a vehicle along a one-way ROADWAY, the DRIVER MUST position the vehicle parallel to the curb or ROADWAY edge facing the authorized direction of traffic with the wheels on the chosen side within 18 inches of the curb or edge on that side, UNLESS angle parking is lawfully authorized at that location.
- C26 (PARK-ROAD-04): WHEN angle parking is authorized by local ordinance on the ROADWAY AND any required state approval applies, the DRIVER MAY PARK at the authorized angle where parking is otherwise lawful.
- C29 (PARK-ACCS-03): WHEN relying on a disability parking placard while parking, the DRIVER MUST display the placard on the front windshield rearview mirror or on the dashboard if there is no rearview mirror.
- C30 (PARK-ACCS-04): WHEN a vehicle displaying an ACCESSIBLE CREDENTIAL is being operated by or for the transportation of a person with a qualifying disability AND the vehicle is lawfully parked in an ACCESSIBLE SPACE with a parking time limit, the DRIVER MAY remain parked beyond that time limit, UNLESS a statutory exception applies or parking is otherwise prohibited at that time or place.
- C31 (PARK-ACCS-05): WHEN the vehicle displays an ACCESSIBLE CREDENTIAL AND is being operated by or for the transportation of a person with a qualifying disability AND is otherwise lawfully parked at a government parking meter covered by the exemption, the DRIVER MAY PARK without paying the meter fee.
- C37 (PARK-LEAV-06): WHEN parking on a hill, the DRIVER MUST put an automatic transmission in its park position or leave a manual transmission in gear.
- C38 (PARK-DOOR-01): WHEN opening a vehicle door on the side available to moving traffic, the PERSON MUST NOT open the door, UNLESS it is reasonably safe to open the door AND the door can be opened without interfering with the movement of other traffic.
- C39 (PARK-DOOR-02): WHEN a vehicle door is open on the side available to moving traffic, the PERSON MUST NOT leave the door open for longer than is necessary to load or unload a passenger.

## Covered gold rules (16)

- PARK-GEN-02 ← C32
- PARK-GEN-03 ← C32
- PARK-NPSS-01 ← C1
- PARK-NPSS-02 ← C2, C4
- PARK-NPSS-03 ← C3
- PARK-NPSS-04 ← C5
- PARK-NPSS-05 ← C6
- PARK-NPSS-06 ← C7
- PARK-NPSS-08 ← C9
- PARK-HWY-01 ← C23
- PARK-PAR-05 ← C24
- PARK-HILL-01 ← C33
- PARK-HILL-02 ← C34
- PARK-HILL-03 ← C35
- PARK-HILL-04 ← C36
- PARK-BIKE-01 ← C2

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| ROADWAY | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| OFFICIAL TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| OFFICIAL SIGN | (no gold equivalent) |
| ACCESSIBLE SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| ACCESSIBLE CREDENTIAL | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | (no gold equivalent) |
