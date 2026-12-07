# Semantic match: tx_parking_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 3 covered, 5 partial, 51 missing |
| Extracted rules (17) | 8 match, 0 conflict, 0 duplicate, 0 out of scope, 9 extra |

## Partial gold rules (5)

- **PARK-NPSS-02** (condition; conditions and exceptions): C1 covers only "on a SIDEWALK"; gold says "on a sidewalk or CROSSWALK".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PARK-NOT-ALLOWED-01): WHEN on a FIRE LANE OR on a SIDEWALK, the DRIVER MUST NOT stop or park the vehicle.
- **PARK-NPS-03** (condition; conditions and exceptions): C4 says "within 20 feet of a CROSSTALK OR INTERSECTION"; gold says "within 20 feet of a CROSSWALK at an intersection".
  - gold: WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C4 (PARK-NOT-ALLOWED-04): WHEN within 20 feet of a CROSSTALK OR INTERSECTION, the DRIVER MUST NOT stop or park the vehicle.
- **PARK-NP-01** (condition; conditions and exceptions): C5 says "within 30 feet of a RAILROAD CROSSING"; gold says "within 50 feet of the nearest rail".
  - gold: WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, whether occupied or not.
  - C5 (PARK-NOT-ALLOWED-05): WHEN within 30 feet of a RAILROAD CROSSING, the DRIVER MUST NOT stop or park the vehicle.
- **PARK-NP-02** (condition; granularity): C15 says vague "RESTRICTED ZONE marked by signs OR pavement markings"; gold says "official sign prohibits parking".
  - gold: WHEN at any place where an official sign prohibits parking, the DRIVER MUST NOT PARK the vehicle.
  - C15 (PARK-NOT-ALLOWED-15): WHEN in a RESTRICTED ZONE marked by signs OR pavement markings, the DRIVER MUST NOT stop or park the vehicle.
- **PARK-NP-04** (strength; strength): C17 says "SHOULD NOT ... obstruct emergency vehicles"; gold says "MUST NOT PARK ... interferes with ... an ambulance".
  - gold: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
  - C17 (PARK-ADVISORY-02): the DRIVER SHOULD NOT stop or park the vehicle in areas where it may obstruct emergency vehicles.

## Conflicting extracted rules (0)


## Missing gold rules (51)

- PARK-GEN-01: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
- PARK-GEN-02: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.
- PARK-GEN-03: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND idling without turning off the engine, locking the ignition and removing the key from the ignition, UNLESS the engine was started with a remote starter or other similar device that remotely starts the engine without the key in the ignition.
- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-01: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-03: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-04: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-05: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-06: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-07: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
- PARK-NPSS-08: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NPS-04: WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
- PARK-NPS-05: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
- PARK-NPS-06: WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-HWY-01: WHEN on a HIGHWAY outside a business or residential district AND it is possible to PARK off the road, the DRIVER MUST NOT PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY.
- PARK-HWY-02: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.
- PARK-HWY-03: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.
- PARK-HWY-04: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
- PARK-HWY-05: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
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
- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.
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

## Extra (no gold equivalent) (9)

- C3 (PARK-NOT-ALLOWED-03): WHEN in a BUS STOP OR LOADING ZONE, the DRIVER MUST NOT stop or park the vehicle.
- C7 (PARK-NOT-ALLOWED-07): WHEN between 7 AM and 4 PM on school days in a SCHOOL ZONE, the DRIVER MUST NOT stop or park the vehicle.
- C8 (PARK-NOT-ALLOWED-08): WHEN in a CONSTRUCTION ZONE, the DRIVER MUST NOT stop or park the vehicle.
- C9 (PARK-NOT-ALLOWED-09): WHEN in a LOADING ZONE without displaying a permit OR having a passenger, the DRIVER MUST NOT stop or park the vehicle.
- C11 (PARK-NOT-ALLOWED-11): WHEN in a BICYCLE LANE, the DRIVER MUST NOT stop or park the vehicle.
- C12 (PARK-NOT-ALLOWED-12): WHEN in a MEDIAN OR CENTER TURN LANE, the DRIVER MUST NOT stop or park the vehicle.
- C13 (PARK-NOT-ALLOWED-13): WHEN in a BUS LANE, the DRIVER MUST NOT stop or park the vehicle.
- C14 (PARK-NOT-ALLOWED-14): WHEN in a FIRE STATION ACCESS ROAD, the DRIVER MUST NOT stop or park the vehicle.
- C16 (PARK-ADVISORY-01): the DRIVER SHOULD NOT stop or park the vehicle in areas where visibility is limited.

## Covered gold rules (3)

- PARK-NPS-01 ← C2
- PARK-NPS-02 ← C6
- PARK-DIS-01 ← C10

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| STANDING AREA | (no gold equivalent) |
| NO STANDING ZONE | (no gold equivalent) |
