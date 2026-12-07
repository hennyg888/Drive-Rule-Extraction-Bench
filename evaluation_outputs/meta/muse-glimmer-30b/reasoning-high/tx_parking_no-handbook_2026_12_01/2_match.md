# Semantic match: tx_parking_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 7 covered, 8 partial, 44 missing |
| Extracted rules (22) | 17 match, 0 conflict, 0 duplicate, 0 out of scope, 5 extra |

## Partial gold rules (8)

- **PARK-NPSS-01** (action; faithfulness): C11 only says "MUST NOT park"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C11 (PARK-PROH-11): WHEN on the roadway side of a vehicle stopped or parked at the edge of curb, the DRIVER MUST NOT park the vehicle.
- **PARK-NPSS-02** (action; faithfulness): C1 bans only parking on a sidewalk; gold says "MUST NOT PARK, STOP or ... STAND" on a sidewalk or crosswalk.
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PARK-PROH-01): WHEN on a sidewalk, the DRIVER MUST NOT park the vehicle.
  - C5 (PARK-PROH-05): WHEN on a CROSSWALK, the DRIVER MUST NOT park the vehicle.
  - C20 (PARK-STOP-02): WHEN on a CROSSWALK, the DRIVER MUST NOT stop the vehicle.
- **PARK-NPSS-03** (exception; conditions and exceptions): C19 bans stopping with no exception; gold adds "UNLESS ... stopping temporarily to obey signs, signals".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-PROH-03): WHEN within an INTERSECTION, the DRIVER MUST NOT park the vehicle.
  - C19 (PARK-STOP-01): WHEN within an INTERSECTION, the DRIVER MUST NOT stop the vehicle.
- **PARK-NPSS-06** (action; faithfulness): C12 only says "MUST NOT park"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C12 (PARK-PROH-12): WHEN on a BRIDGE, viaduct, tunnel, or elevated highway, the DRIVER MUST NOT park the vehicle.
- **PARK-NPS-04** (condition; conditions and exceptions): C7 names only "STOP SIGN OR TRAFFIC CONTROL SIGNAL"; gold also includes "flashing signal" and "yield sign".
  - gold: WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C7 (PARK-PROH-07): WHEN within 30 feet upon the approach to a STOP SIGN OR TRAFFIC CONTROL SIGNAL located at the side of the roadway, the DRIVER MUST NOT park the vehicle.
- **PARK-NPS-05** (condition; conditions and exceptions): C8 omits gold's "side of a street opposite the entrance ... within 75 feet".
  - gold: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C8 (PARK-PROH-08): WHEN within 20 feet of the driveway entrance to a fire department, the DRIVER MUST NOT park the vehicle.
- **PARK-NPS-06** (condition; conditions and exceptions): C10 covers signs that "prohibit parking"; gold also covers signs prohibiting "parking or standing".
  - gold: WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.
  - C10 (PARK-PROH-10): WHEN official signs prohibit parking at a location, the DRIVER MUST NOT park the vehicle.
- **PARK-HILL-04** (condition; conditions and exceptions): C18 applies to any "hill without a curb"; gold applies only to "facing uphill where there is no curb".
  - gold: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.
  - C18 (PARK-HILL-03): WHEN parking on a hill without a curb, the DRIVER MUST turn the vehicle's front wheels toward the curb.

## Conflicting extracted rules (0)


## Missing gold rules (44)

- PARK-GEN-01: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
- PARK-GEN-02: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.
- PARK-GEN-03: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND idling without turning off the engine, locking the ignition and removing the key from the ignition, UNLESS the engine was started with a remote starter or other similar device that remotely starts the engine without the key in the ignition.
- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-04: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-05: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-07: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
- PARK-NPSS-08: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-HWY-01: WHEN on a HIGHWAY outside a business or residential district AND it is possible to PARK off the road, the DRIVER MUST NOT PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY.
- PARK-HWY-02: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.
- PARK-HWY-03: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.
- PARK-HWY-04: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
- PARK-HWY-05: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
- PARK-DIS-01: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
- PARK-DIS-02: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
- PARK-DIS-03: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
- PARK-DIS-04: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
- PARK-DIS-05: WHEN at a striped area adjacent to a DISABLED PARKING SPACE OR a striped area in front of a business entrance adjacent to a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK in the striped area.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-03: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-05: WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-07: WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
- PARK-HILL-01: WHEN leaving the vehicle unattended on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road.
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
- PARK-BIKE-01: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (5)

- C9 (PARK-PROH-09): WHEN within 20 feet of a designated boundary of a SCHOOL BUS LOADING ZONE, the DRIVER MUST NOT park the vehicle.
- C14 (PARK-POS-01): WHEN parking on a roadway, the DRIVER MUST park the vehicle on the right side of the roadway facing the direction of traffic, UNLESS on a one-way street where parking on the left side is permitted OR official signs permit otherwise.
- C15 (PARK-POS-02): WHEN parking at the edge of a curb, the DRIVER MUST park the vehicle parallel to the curb as close as possible to the curb.
- C21 (PARK-STOP-03): WHEN within 50 feet of the nearest rail of a RAILROAD CROSSING, the DRIVER MUST NOT stop the vehicle.
- C22 (PARK-STAND-01): WHEN loading or unloading passengers or property, the DRIVER MAY stand the vehicle, UNLESS official signs prohibit standing.

## Covered gold rules (7)

- PARK-NPS-01 ← C2
- PARK-NPS-02 ← C4
- PARK-NPS-03 ← C6
- PARK-NP-01 ← C13
- PARK-NP-02 ← C10
- PARK-HILL-02 ← C17
- PARK-HILL-03 ← C16

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| DRIVEWAY | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| SCHOOL BUS LOADING ZONE | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
