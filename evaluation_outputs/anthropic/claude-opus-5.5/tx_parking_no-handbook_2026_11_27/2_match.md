# Semantic match: tx_parking_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_parking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 7 covered, 25 partial, 27 missing |
| Extracted rules (41) | 31 match, 0 conflict, 0 duplicate, 1 out of scope, 9 extra |

## Partial gold rules (25)

- **PARK-GEN-02** (exception; conditions and exceptions): C32 applies "UNLESS the engine was started by a remote starter" to the brake too; gold's brake duty has no such exception.
  - gold: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.
  - C32 (PARK-LEAVE-01): WHEN leaving a motor vehicle UNATTENDED, the DRIVER MUST stop the engine, lock the ignition, remove the key from the ignition, and effectively set the parking brake, UNLESS the engine was started by a remote starter and the vehicle cannot be driven without the key.
- **PARK-NPSS-01** (exception; conditions and exceptions): C1 adds "UNLESS avoiding conflict with other traffic is necessary"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PARK-STOP-01): WHEN a vehicle is stopped or parked at the edge or curb of a street, the DRIVER MUST NOT STOP, STAND, or PARK on the ROADWAY side of that vehicle, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-02** (exception; conditions and exceptions): C2/C4 add "UNLESS avoiding conflict with other traffic is necessary"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C2 (PARK-STOP-02): WHEN the vehicle is on a SIDEWALK, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
  - C4 (PARK-STOP-04): WHEN the vehicle is on a CROSSWALK, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-03** (exception; conditions and exceptions): C3 adds "UNLESS avoiding conflict with other traffic is necessary"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-STOP-03): WHEN the vehicle is in an INTERSECTION, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-04** (exception; conditions and exceptions): C5 adds exceptions "avoiding conflict with other traffic" and "local authority has set a different length"; gold excepts only obeying signs, signals.
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-STOP-05): WHEN the vehicle is between a SAFETY ZONE and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the ends of a SAFETY ZONE, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle, UNLESS a local authority has set a different length by sign or marking OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-05** (exception; conditions and exceptions): C6 adds "UNLESS avoiding conflict with other traffic is necessary"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-STOP-06): WHEN the vehicle is alongside or opposite a street excavation or obstruction AND stopping there would obstruct traffic, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-06** (exception; conditions and exceptions): C7 adds "UNLESS avoiding conflict with other traffic is necessary"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PARK-STOP-07): WHEN the vehicle is on a bridge or other elevated structure on a HIGHWAY OR in a HIGHWAY tunnel, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-07** (exception; conditions and exceptions): C8 adds "UNLESS avoiding conflict with other traffic... or complying with the law"; gold railroad-track ban has no exception.
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C8 (PARK-STOP-08): WHEN the vehicle is on a railroad track, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPSS-08** (exception; conditions and exceptions): C9 adds "UNLESS avoiding conflict with other traffic is necessary"; gold excepts only "stopping temporarily to obey signs, signals".
  - gold: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C9 (PARK-STOP-09): WHEN an OFFICIAL TRAFFIC-CONTROL DEVICE prohibits stopping at the place, the DRIVER MUST NOT STOP, STAND, or PARK the vehicle there, UNLESS avoiding conflict with other traffic is necessary OR the DRIVER is complying with the directions of a police officer.
- **PARK-NPS-01** (exception; conditions and exceptions): C10 adds "UNLESS momentarily picking up or letting off a passenger OR avoiding conflict"; gold has no exception.
  - gold: WHEN in front of a public or private driveway, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C10 (PARK-STAND-01): WHEN the vehicle is in front of a public or private driveway, the DRIVER MUST NOT STAND or PARK the vehicle, occupied or unoccupied, UNLESS the DRIVER is momentarily picking up or letting off a passenger OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-02** (exception; conditions and exceptions): C11 adds "UNLESS momentarily picking up or letting off a passenger OR avoiding conflict"; gold has no exception.
  - gold: WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C11 (PARK-STAND-02): WHEN the vehicle is within 15 feet of a fire hydrant, the DRIVER MUST NOT STAND or PARK the vehicle, occupied or unoccupied, UNLESS the DRIVER is momentarily picking up or letting off a passenger OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-03** (exception; conditions and exceptions): C12 adds "UNLESS momentarily picking up or letting off a passenger OR avoiding conflict"; gold has no exception.
  - gold: WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C12 (PARK-STAND-03): WHEN the vehicle is within 20 feet of a CROSSWALK at an INTERSECTION, the DRIVER MUST NOT STAND or PARK the vehicle, occupied or unoccupied, UNLESS the DRIVER is momentarily picking up or letting off a passenger OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-04** (exception; conditions and exceptions): C13 adds "UNLESS momentarily picking up or letting off a passenger OR avoiding conflict"; gold has no exception.
  - gold: WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C13 (PARK-STAND-04): WHEN the vehicle is within 30 feet on the approach to a flashing signal, stop sign, yield sign, or traffic-control signal located at the side of a ROADWAY, the DRIVER MUST NOT STAND or PARK the vehicle, occupied or unoccupied, UNLESS the DRIVER is momentarily picking up or letting off a passenger OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-05** (exception; conditions and exceptions): C14/C15 add "UNLESS momentarily picking up or letting off a passenger"; gold has no exception.
  - gold: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C14 (PARK-STAND-05): WHEN the vehicle is within 20 feet of the driveway entrance to a fire station, the DRIVER MUST NOT STAND or PARK the vehicle, occupied or unoccupied, UNLESS the DRIVER is momentarily picking up or letting off a passenger OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
  - C15 (PARK-STAND-06): WHEN the vehicle is on the side of the street opposite the entrance to a fire station AND within 75 feet of that entrance AND the entrance is properly marked with a sign, the DRIVER MUST NOT STAND or PARK the vehicle, occupied or unoccupied, UNLESS the DRIVER is momentarily picking up or letting off a passenger OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NPS-06** (exception; conditions and exceptions): C16 adds "UNLESS momentarily picking up or letting off a passenger OR avoiding conflict"; gold has no exception.
  - gold: WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.
  - C16 (PARK-STAND-07): WHEN an OFFICIAL TRAFFIC-CONTROL DEVICE prohibits standing at the place, the DRIVER MUST NOT STAND or PARK the vehicle there, occupied or unoccupied, UNLESS the DRIVER is momentarily picking up or letting off a passenger OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the directions of a police officer.
- **PARK-NP-01** (exception; conditions and exceptions): C17 adds "UNLESS temporarily loading or unloading merchandise or passengers"; gold has no exception.
  - gold: WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, whether occupied or not.
  - C17 (PARK-NOPK-01): WHEN the vehicle is within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, occupied or unoccupied, UNLESS the DRIVER is temporarily loading or unloading merchandise or passengers OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the law or the directions of a police officer or OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-NP-02** (exception; conditions and exceptions): C18 adds "UNLESS temporarily loading or unloading merchandise or passengers"; gold has no exception.
  - gold: WHEN at any place where an official sign prohibits parking, the DRIVER MUST NOT PARK the vehicle.
  - C18 (PARK-NOPK-02): WHEN an OFFICIAL TRAFFIC-CONTROL DEVICE prohibits parking at the place, the DRIVER MUST NOT PARK the vehicle there, occupied or unoccupied, UNLESS the DRIVER is temporarily loading or unloading merchandise or passengers OR avoiding conflict with other traffic is necessary OR the DRIVER is complying with the directions of a police officer.
- **PARK-HWY-01** (exception; conditions and exceptions): C21 adds "UNLESS the vehicle is disabled so that it is impossible to avoid stopping"; gold has no exception.
  - gold: WHEN on a HIGHWAY outside a business or residential district AND it is possible to PARK off the road, the DRIVER MUST NOT PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY.
  - C21 (PARK-HWY-01): WHEN outside a BUSINESS OR RESIDENCE DISTRICT AND it is practicable to stop, park, or leave the vehicle off the main traveled part of the HIGHWAY, the DRIVER MUST NOT STOP, PARK, or leave standing the vehicle, attended or UNATTENDED, on the main traveled part of the HIGHWAY, UNLESS the vehicle is disabled so that it is impossible to avoid stopping and temporarily leaving it there.
- **PARK-HWY-02** (exception; conditions and exceptions): C22 adds "UNLESS the vehicle is disabled"; gold requires room to pass whenever the vehicle "cannot be parked off the road".
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.
  - C22 (PARK-HWY-02): WHEN stopping, parking, or leaving standing a vehicle on a HIGHWAY outside a BUSINESS OR RESIDENCE DISTRICT, the DRIVER MUST leave a clear width of HIGHWAY opposite the vehicle for other vehicles to pass AND leave the vehicle in clear view from a distance of 200 feet in each direction, UNLESS the vehicle is disabled so that it is impossible to avoid stopping and temporarily leaving it there.
- **PARK-HWY-03** (exception; conditions and exceptions): C22 adds "UNLESS the vehicle is disabled"; gold requires 200-foot visibility whenever the vehicle "cannot be parked off the road".
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.
  - C22 (PARK-HWY-02): WHEN stopping, parking, or leaving standing a vehicle on a HIGHWAY outside a BUSINESS OR RESIDENCE DISTRICT, the DRIVER MUST leave a clear width of HIGHWAY opposite the vehicle for other vehicles to pass AND leave the vehicle in clear view from a distance of 200 feet in each direction, UNLESS the vehicle is disabled so that it is impossible to avoid stopping and temporarily leaving it there.
- **PARK-DIS-01** (action; faithfulness): C38 bans only "PARK the vehicle in the space"; gold bans "PARK, STOP or STAND the vehicle in the space".
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C38 (PARK-DIS-01): WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK the vehicle in the space, UNLESS the vehicle displays DISABLED PARKING IDENTIFICATION AND is being operated by or for the transportation of a person with a disability.
- **PARK-DIS-04** (condition; conditions and exceptions): C39 forbids blocking a curb ramp only when parking; gold covers "parking, stopping or standing".
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C39 (PARK-DIS-02): WHEN near an ACCESS AISLE, curb ramp, or other architectural improvement designed to aid persons with disabilities, the DRIVER MUST NOT PARK the vehicle in the ACCESS AISLE or so that it blocks access to the ACCESS AISLE, curb ramp, or improvement.
- **PARK-DIS-05** (condition; conditions and exceptions): C39 covers the "ACCESS AISLE" beside the space; gold also covers striped area "in front of a business entrance".
  - gold: WHEN at a striped area adjacent to a DISABLED PARKING SPACE OR a striped area in front of a business entrance adjacent to a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK in the striped area.
  - C39 (PARK-DIS-02): WHEN near an ACCESS AISLE, curb ramp, or other architectural improvement designed to aid persons with disabilities, the DRIVER MUST NOT PARK the vehicle in the ACCESS AISLE or so that it blocks access to the ACCESS AISLE, curb ramp, or improvement.
- **PARK-PAR-05** (exception; conditions and exceptions): C24 adds "UNLESS a local authority permits angle parking"; gold has no exception to the 18-inch rule.
  - gold: WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
  - C24 (PARK-POS-01): WHEN stopping or parking on a two-way ROADWAY, the DRIVER MUST stop or park with the right-hand wheels parallel to and within 18 inches of the right-hand curb or edge of the ROADWAY, UNLESS a local authority permits angle parking there by OFFICIAL TRAFFIC-CONTROL DEVICE.
- **PARK-BRK-01** (strength; strength): C23 says "SHOULD move the vehicle as far off the ROADWAY"; gold says "MUST move the car off the pavement".
  - gold: WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.
  - C23 (PARK-HWY-03): WHEN the vehicle breaks down on a HIGHWAY, the DRIVER SHOULD move the vehicle as far off the ROADWAY as possible AND turn on the hazard warning lamps.

## Conflicting extracted rules (0)


## Missing gold rules (27)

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
- PARK-DIS-03: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-03: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-07: WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
- PARK-LEAVE-02: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
- PARK-ENF-01: WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
- PARK-ENF-02: WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.
- PARK-CO-01: WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.
- PARK-CO-02: WHEN the car is parked, the DRIVER MUST NOT leave the motor running with the windows closed.
- PARK-CO-03: WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.
- PARK-BIKE-01: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (0)

None.

## Out of scope (1)

- C33 (PARK-LEAVE-02): WHEN a child younger than 7 years is in a motor vehicle AND no individual 14 years of age or older is in the vehicle with the child, the person MUST NOT intentionally or knowingly leave the child in the vehicle for longer than 5 minutes. — about leaving a child in a vehicle, i.e. people in a stopped vehicle, out of scope

## Extra (no gold equivalent) (9)

- C19 (PARK-GEN-01): WHEN moving a vehicle that is not lawfully under the person's control, the person MUST NOT move it into an area where stopping, standing, or parking is prohibited OR away from a curb to a distance that is unlawful.
- C20 (PARK-GEN-02): WHEN responding to an emergency call OR pursuing a suspected violator OR responding to a fire alarm, the DRIVER of an AUTHORIZED EMERGENCY VEHICLE MAY PARK or STAND the vehicle irrespective of the stopping, standing and parking prohibitions.
- C25 (PARK-POS-02): WHEN stopping or parking on a one-way ROADWAY, the DRIVER MUST stop or park with the wheels on the curb side parallel to and within 18 inches of the right-hand or left-hand curb or edge of the ROADWAY, UNLESS a local authority permits angle parking there by OFFICIAL TRAFFIC-CONTROL DEVICE OR an OFFICIAL TRAFFIC-CONTROL DEVICE prohibits parking on that side.
- C26 (PARK-POS-03): WHEN a local authority has permitted angle parking on the ROADWAY AND it is indicated by OFFICIAL TRAFFIC-CONTROL DEVICE, the DRIVER MAY ONLY angle park the vehicle.
- C27 (PARK-POS-04): WHEN about to parallel park in a space at the curb, the DRIVER SHOULD signal, check traffic behind, stop beside the vehicle ahead of the space, and back slowly into the space watching for traffic and pedestrians.
- C34 (PARK-LEAVE-03): WHEN in a stopped or parked vehicle, the person MUST NOT open a door on the side available to moving traffic, UNLESS it is reasonably safe to do so AND it can be done without interfering with the movement of other traffic.
- C35 (PARK-LEAVE-04): WHEN a door of a stopped or parked vehicle is on the side available to moving traffic, the person MUST NOT leave the door open longer than necessary to load or unload passengers.
- C40 (PARK-DIS-03): WHEN parked in a DISABLED PARKING SPACE using a disabled parking placard, the DRIVER MUST display the placard hanging from the rearview mirror, or on the dashboard if there is no rearview mirror.
- C41 (PARK-DIS-04): WHEN the vehicle displays DISABLED PARKING IDENTIFICATION AND is being operated by or for the transportation of a person with a disability AND is parked at a parking meter of a governmental unit, the DRIVER MAY park without paying the meter fee.

## Covered gold rules (7)

- PARK-GEN-03 ← C32
- PARK-HILL-01 ← C28
- PARK-HILL-02 ← C30
- PARK-HILL-03 ← C29
- PARK-HILL-04 ← C31
- PARK-LEAVE-01 ← C37
- PARK-LEAVE-03 ← C36

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| ROADWAY | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| SIDEWALK | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| OFFICIAL TRAFFIC-CONTROL DEVICE | (no gold equivalent) |
| BUSINESS OR RESIDENCE DISTRICT | (no gold equivalent) |
| UNATTENDED | (no gold equivalent) |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| DISABLED PARKING IDENTIFICATION | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | (no gold equivalent) |
