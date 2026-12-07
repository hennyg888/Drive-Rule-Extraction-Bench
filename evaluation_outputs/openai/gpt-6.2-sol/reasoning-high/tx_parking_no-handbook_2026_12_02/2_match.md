# Semantic match: tx_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 18 covered, 26 partial, 15 missing |
| Extracted rules (53) | 39 match, 0 conflict, 0 duplicate, 2 out of scope, 12 extra |

## Partial gold rules (26)

- **PARK-NPSS-01** (exception; conditions and exceptions): C1 adds exception "necessary to avoid conflict with other traffic"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PRK-STOP-01): WHEN a vehicle is stopped or parked at the edge or curb of a street, the DRIVER MUST NOT STOP, STAND or PARK on the ROADWAY side of that vehicle, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-02** (exception; conditions and exceptions): C2/C4 add exception "necessary to avoid conflict with other traffic"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C2 (PRK-STOP-02): WHEN the location is on a sidewalk, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE OR the vehicle is a bicycle that does not impede normal and reasonable movement of sidewalk traffic.
  - C4 (PRK-STOP-04): WHEN the location is on a CROSSWALK, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-03** (exception; conditions and exceptions): C3 adds exception "necessary to avoid conflict with other traffic"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PRK-STOP-03): WHEN the location is in an INTERSECTION, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-04** (exception; conditions and exceptions): C5/C6 add exceptions "avoid conflict with other traffic" and municipal clearance; gold excepts only stops "to obey signs, signals".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PRK-STOP-05): WHEN the location is between a SAFETY ZONE and the adjacent curb, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
  - C6 (PRK-STOP-06): WHEN the location is within 30 feet of either point on the curb immediately opposite an end of a SAFETY ZONE, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS municipal signs or markings designate a different clearance that permits the location OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-05** (exception; conditions and exceptions): C7 adds exception "necessary to avoid conflict with other traffic"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PRK-STOP-07): WHEN the location is alongside or opposite a street excavation or obstruction AND halting there would obstruct traffic, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-06** (exception; conditions and exceptions): C8 adds exception "necessary to avoid conflict with other traffic"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PRK-STOP-08): WHEN the location is on a bridge or other elevated structure on a HIGHWAY OR the location is in a HIGHWAY tunnel, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-07** (exception; conditions and exceptions): C9 adds "UNLESS necessary to avoid conflict ... OR complying with the law"; gold has no exception for railroad tracks.
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C9 (PRK-STOP-09): WHEN the location is on a railroad track, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-08** (exception; conditions and exceptions): C10 adds exception "necessary to avoid conflict with other traffic"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C10 (PRK-STOP-10): WHEN an official sign prohibits stopping at the location, the DRIVER MUST NOT STOP, STAND or PARK there, UNLESS necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-01** (exception; conditions and exceptions): C11 adds "UNLESS stopping momentarily to pick up or discharge a passenger"; gold bans standing "whether occupied or not" without exception.
  - gold: WHEN in front of a public or private driveway, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C11 (PRK-STND-01): WHEN the location is in front of a public or private driveway, the DRIVER MUST NOT STAND or PARK there, UNLESS stopping momentarily to pick up or discharge a passenger OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-02** (exception; conditions and exceptions): C12 adds "UNLESS stopping momentarily to pick up or discharge a passenger"; gold has no exception.
  - gold: WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C12 (PRK-STND-02): WHEN the location is within 15 feet of a fire hydrant, the DRIVER MUST NOT STAND or PARK there, UNLESS stopping momentarily to pick up or discharge a passenger OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-03** (exception; conditions and exceptions): C13 adds "UNLESS stopping momentarily to pick up or discharge a passenger"; gold has no exception.
  - gold: WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C13 (PRK-STND-03): WHEN the location is within 20 feet of a CROSSWALK at an INTERSECTION, the DRIVER MUST NOT STAND or PARK there, UNLESS stopping momentarily to pick up or discharge a passenger OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-04** (exception; conditions and exceptions): C14 adds "UNLESS stopping momentarily to pick up or discharge a passenger"; gold has no exception.
  - gold: WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C14 (PRK-STND-04): WHEN the location is within 30 feet on the approach to a flashing signal, stop sign, yield sign or traffic-control signal located at the side of a ROADWAY, the DRIVER MUST NOT STAND or PARK there, UNLESS stopping momentarily to pick up or discharge a passenger OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-05** (exception; conditions and exceptions): C15/C16 add passenger pickup exception and C16 requires "properly signposted"; gold has neither.
  - gold: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C15 (PRK-STND-05): WHEN the location is on the fire station side of the street AND the location is within 20 feet of the fire station driveway entrance, the DRIVER MUST NOT STAND or PARK there, UNLESS stopping momentarily to pick up or discharge a passenger OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
  - C16 (PRK-STND-06): WHEN the location is on the side of the street opposite a fire station driveway entrance AND the location is within 75 feet of the entrance AND the restriction is properly signposted, the DRIVER MUST NOT STAND or PARK there, UNLESS stopping momentarily to pick up or discharge a passenger OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-06** (exception; conditions and exceptions): C17 adds "UNLESS stopping momentarily to pick up or discharge a passenger"; gold has no exception.
  - gold: WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.
  - C17 (PRK-STND-07): WHEN an official sign prohibits standing at the location, the DRIVER MUST NOT STAND or PARK there, UNLESS stopping momentarily to pick up or discharge a passenger OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NP-01** (exception; conditions and exceptions): C18 adds "UNLESS stopping temporarily to load or unload merchandise or passengers"; gold bans parking "whether occupied or not".
  - gold: WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, whether occupied or not.
  - C18 (PRK-PARK-01): WHEN the location is within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK there, UNLESS stopping temporarily to load or unload merchandise or passengers OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NP-02** (exception; conditions and exceptions): C19 adds "UNLESS stopping temporarily to load or unload"; gold "MUST NOT PARK" has no exception.
  - gold: WHEN at any place where an official sign prohibits parking, the DRIVER MUST NOT PARK the vehicle.
  - C19 (PRK-PARK-02): WHEN an official sign prohibits parking at the location, the DRIVER MUST NOT PARK there, UNLESS stopping temporarily to load or unload merchandise or passengers OR necessary to avoid conflict with other traffic OR complying with the law or the directions of a police officer or an OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NP-03** (action; faithfulness): C27 bans only "PARK on that block"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C27 (PRK-ROAD-06): WHEN fire apparatus has stopped on a block to answer a fire alarm, the DRIVER MUST NOT PARK on that block.
- **PARK-HWY-04** (exception; conditions and exceptions): C44 adds "UNLESS there is sufficient light ... at 1,000 feet"; gold requires lights at night without exception.
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
  - C44 (PRK-LITE-01): WHEN the vehicle is stopped or parked on a ROADWAY or shoulder AND lighting is required because of NIGHTTIME or because light or atmospheric conditions do not permit a person or vehicle to be clearly discerned at 1,000 feet ahead, the DRIVER MUST display on the traffic side a white or amber light visible from 500 feet to the front and a red light visible from 500 feet to the rear, UNLESS there is sufficient light to reveal a person or vehicle on the HIGHWAY at 1,000 feet.
  - C45 (PRK-LITE-02): WHEN the vehicle is parked or stopped on a ROADWAY or shoulder AND its headlamps are lighted, the DRIVER MUST dim the headlamps.
- **PARK-DIS-01** (action; faithfulness): C33 bans only "PARK there"; gold says "MUST NOT PARK, STOP or STAND" in the space.
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C33 (PRK-ACC-01): WHEN the location is an ACCESSIBLE SPACE, the DRIVER MUST NOT PARK there, UNLESS the vehicle displays a valid DISABILITY PARKING CREDENTIAL AND the person entitled to use that credential is operating or being transported in the vehicle.
- **PARK-DIS-04** (condition; conditions and exceptions): C35 covers only "MUST NOT PARK" blocking a curb ramp; gold applies when "parking, stopping or standing".
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C35 (PRK-ACC-03): WHEN the proposed parking position is in an ACCESS AISLE OR the vehicle would block an ACCESS AISLE, an accessible curb ramp or another improvement designed to aid persons with disabilities, the DRIVER MUST NOT PARK in that position.
- **PARK-PAR-01** (action; granularity): C47 says "stop alongside the vehicle ahead"; gold adds "even with the front ... about two feet out".
  - gold: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
  - C47 (PRK-MAN-02): WHEN parallel parking on the right in a space between vehicles, the DRIVER MUST choose a space large enough for the vehicle, signal, stop alongside the vehicle ahead of the space, back slowly toward the curb, straighten and then steer left as the front clears the vehicle ahead, and finish parallel to the curb near the centre of the space.
- **PARK-PAR-02** (condition; granularity): C47 just says "signal"; gold requires signalling "before passing the space".
  - gold: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
  - C47 (PRK-MAN-02): WHEN parallel parking on the right in a space between vehicles, the DRIVER MUST choose a space large enough for the vehicle, signal, stop alongside the vehicle ahead of the space, back slowly toward the curb, straighten and then steer left as the front clears the vehicle ahead, and finish parallel to the curb near the centre of the space.
- **PARK-PAR-03** (action; granularity): C47 says "back slowly toward the curb" but omits gold's "turn the front wheels all the way to the right".
  - gold: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
  - C47 (PRK-MAN-02): WHEN parallel parking on the right in a space between vehicles, the DRIVER MUST choose a space large enough for the vehicle, signal, stop alongside the vehicle ahead of the space, back slowly toward the curb, straighten and then steer left as the front clears the vehicle ahead, and finish parallel to the curb near the centre of the space.
  - C48 (PRK-MAN-03): WHEN backing into or out of a stopping or parking position, the DRIVER MUST NOT back the vehicle, UNLESS the movement can be made safely and without interfering with other traffic.
- **PARK-PAR-04** (action; granularity): C47 "steer left as the front clears"; gold "turn ... all the way to the left and back ... without touching" car behind.
  - gold: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
  - C47 (PRK-MAN-02): WHEN parallel parking on the right in a space between vehicles, the DRIVER MUST choose a space large enough for the vehicle, signal, stop alongside the vehicle ahead of the space, back slowly toward the curb, straighten and then steer left as the front clears the vehicle ahead, and finish parallel to the curb near the centre of the space.
- **PARK-PAR-08** (action; faithfulness): C29/C30 give only "within 18 inches"; gold requires "6 to 18 inches from the curb".
  - gold: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
  - C29 (PRK-POS-01): WHEN choosing to STOP or PARK along a two-way ROADWAY, the DRIVER MUST position the right-hand wheels parallel to and within 18 inches of the right-hand curb or edge of the ROADWAY, UNLESS angle parking is lawfully authorized at the location.
  - C30 (PRK-POS-02): WHEN choosing to STOP or PARK along a one-way ROADWAY, the DRIVER MUST face the direction of authorized traffic and position the vehicle parallel to the curb or edge of the ROADWAY with the wheels on that side within 18 inches of the corresponding curb or edge, UNLESS the local authority has prescribed a different arrangement by ordinance OR angle parking is lawfully authorized at the location.
- **PARK-BRK-01** (condition; conditions and exceptions): C26 applies only "on a freeway" emergency; gold applies whenever "the vehicle breaks down on a HIGHWAY".
  - gold: WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.
  - C26 (PRK-ROAD-05): WHEN an emergency requires a stop on a freeway, the DRIVER MUST move the vehicle as far off the pavement as possible before stopping.

## Conflicting extracted rules (0)


## Missing gold rules (15)

- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-DIS-02: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-LEAVE-01: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
- PARK-LEAVE-02: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
- PARK-ENF-01: WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
- PARK-ENF-02: WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.
- PARK-CO-01: WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.
- PARK-CO-02: WHEN the car is parked, the DRIVER MUST NOT leave the motor running with the windows closed.
- PARK-CO-03: WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (0)

None.

## Out of scope (2)

- C43 (PRK-SEC-07): WHEN leaving a child known to be younger than 7 years of age in a motor vehicle, the PERSON MUST NOT intentionally or knowingly leave the child there for longer than 5 minutes, UNLESS an individual at least 14 years of age attends the child inside the vehicle. — about leaving a child in the vehicle, people in a stopped vehicle
- C51 (PRK-MAN-06): WHEN a door on the side of a vehicle next to moving traffic is open, the PERSON MUST NOT leave it open longer than necessary to load or unload a passenger. — about doors left open for loading passengers, people getting in and out

## Extra (no gold equivalent) (12)

- C20 (PRK-PARK-03): WHEN an OFFICIAL TRAFFIC-CONTROL DEVICE regulates stopping, standing or parking at the location, the DRIVER MUST obey the applicable limits and conditions of the device, UNLESS otherwise directed by a police officer.
- C21 (PRK-PARK-04): WHEN a motor vehicle is permitted to STOP, STAND or PARK at the location, the CYCLIST MAY STOP, STAND or PARK a bicycle there in the same manner as a motor vehicle.
- C23 (PRK-ROAD-02): WHEN use of the right IMPROVED SHOULDER is necessary to STOP, STAND or PARK AND the movement can be made safely AND the location is otherwise lawful, the DRIVER MAY drive on the right IMPROVED SHOULDER to STOP, STAND or PARK.
- C24 (PRK-ROAD-03): WHEN the location is on a divided or limited-access or controlled-access HIGHWAY, the DRIVER MUST NOT drive on the left IMPROVED SHOULDER to STOP, STAND or PARK, UNLESS the manoeuvre is necessary and safe to slow or stop a disabled vehicle, to comply with or act under an OFFICIAL TRAFFIC-CONTROL DEVICE, or to avoid a collision.
- C25 (PRK-ROAD-04): WHEN travelling on a freeway, the DRIVER MUST NOT make a voluntary stop on the freeway, UNLESS an emergency requires stopping.
- C31 (PRK-POS-03): WHEN angle parking is authorized by local ordinance at the location, the DRIVER MAY PARK at the authorized angle.
- C32 (PRK-POS-04): WHEN a vehicle is not lawfully under that person's control, the PERSON MUST NOT move it into a place prohibited for that vehicle by the stopping, standing or parking rules or move it an unlawful distance away from the curb.
- C34 (PRK-ACC-02): WHEN using a placard as the DISABILITY PARKING CREDENTIAL AND parking in an ACCESSIBLE SPACE, the DRIVER MUST display the placard on the front windshield's rearview mirror or on the dashboard if there is no rearview mirror.
- C36 (PRK-ACC-04): WHEN the vehicle displays a qualifying DISABILITY PARKING CREDENTIAL AND the person entitled to use the credential is operating or being transported in the vehicle AND the location is a lawful public on-street metered space covered by the statutory exemption, the DRIVER MAY PARK at the meter without paying the metered parking fee.
- C46 (PRK-MAN-01): WHEN about to STOP AND another vehicle is immediately behind AND there is an opportunity to signal, the DRIVER MUST give the required stop signal to the following driver before stopping.
- C50 (PRK-MAN-05): WHEN a vehicle door is on the side adjacent to moving traffic, the PERSON MUST NOT open that door, UNLESS the door can be opened safely and without interfering with the movement of traffic.
- C53 (PRK-MAN-08): WHEN the vehicle is stopped, standing or parked, the DRIVER MUST NOT begin moving it, UNLESS the movement can be made safely.

## Covered gold rules (18)

- PARK-GEN-01 ← C49
- PARK-GEN-02 ← C38
- PARK-GEN-03 ← C37
- PARK-NP-04 ← C28
- PARK-HWY-01 ← C22
- PARK-HWY-02 ← C22
- PARK-HWY-03 ← C22
- PARK-HWY-05 ← C44, C45
- PARK-DIS-03 ← C33
- PARK-DIS-05 ← C35
- PARK-PAR-05 ← C29
- PARK-PAR-07 ← C47
- PARK-HILL-01 ← C39
- PARK-HILL-02 ← C41
- PARK-HILL-03 ← C40
- PARK-HILL-04 ← C42
- PARK-LEAVE-03 ← C52
- PARK-BIKE-01 ← C2

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| CYCLIST | CYCLIST |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| HIGHWAY | HIGHWAY |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| OFFICIAL TRAFFIC-CONTROL DEVICE | (no gold equivalent) |
| ACCESSIBLE SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| DISABILITY PARKING CREDENTIAL | (no gold equivalent) |
| NIGHTTIME | (no gold equivalent) |
