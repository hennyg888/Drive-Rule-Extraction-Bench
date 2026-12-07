# Semantic match: tx_parking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 15 covered, 10 partial, 34 missing |
| Extracted rules (25) | 25 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (10)

- **PARK-GEN-02** (condition; conditions and exceptions): C23 applies brake duty only "when permitting a vehicle to stand idling unattended"; gold applies whenever "leaving the vehicle unattended".
  - gold: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.
  - C23 (PARK-UNATT-01): WHEN permitting a vehicle to stand idling unattended, the DRIVER MUST NOT permit the vehicle to stand idling unattended without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake.
- **PARK-GEN-03** (exception; conditions and exceptions): C23 lacks gold's exception "UNLESS the engine was started with a remote starter".
  - gold: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND idling without turning off the engine, locking the ignition and removing the key from the ignition, UNLESS the engine was started with a remote starter or other similar device that remotely starts the engine without the key in the ignition.
  - C23 (PARK-UNATT-01): WHEN permitting a vehicle to stand idling unattended, the DRIVER MUST NOT permit the vehicle to stand idling unattended without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake.
- **PARK-NPSS-01** (exception; conditions and exceptions): C1 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PARK-PROHIB-01): WHEN a vehicle is stopped or parked at the edge or curb of a street, the DRIVER MUST NOT park, stop, or stand a vehicle on the road side of that vehicle.
- **PARK-NPSS-02** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C2 (PARK-PROHIB-02): WHEN , the DRIVER MUST NOT park, stop, or stand a vehicle on a sidewalk or crosswalk.
- **PARK-NPSS-03** (exception; conditions and exceptions): C3 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-PROHIB-03): WHEN , the DRIVER MUST NOT park, stop, or stand a vehicle within an intersection.
- **PARK-NPSS-04** (exception; conditions and exceptions): C4 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-PROHIB-04): WHEN , the DRIVER MUST NOT park, stop, or stand a vehicle between a safety zone and adjacent curb or within 30 feet of a place on the curb immediately opposite the end of a safety zone.
- **PARK-NPSS-05** (exception; conditions and exceptions): C5 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-PROHIB-05): WHEN stopping, standing, or parking would obstruct traffic, the DRIVER MUST NOT park, stop, or stand a vehicle alongside or opposite of any street excavation or obstruction.
- **PARK-NPSS-06** (exception; conditions and exceptions): C6 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-PROHIB-06): WHEN , the DRIVER MUST NOT park, stop, or stand a vehicle on a bridge or other elevated structure on a highway or within a highway tunnel.
- **PARK-NPSS-08** (exception; conditions and exceptions): C8 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-PROHIB-08): WHEN an official sign prohibits stopping, the DRIVER MUST NOT park, stop, or stand a vehicle at that place.
- **PARK-DIS-01** (exception; conditions and exceptions): C21 bans with no exception and C22 gives plate/card only "when parking"; gold exempts parking, stopping or standing with plate or card.
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C21 (PARK-DISABLED-01): WHEN , the DRIVER MUST NOT park, stand, or stop a vehicle in a parking space designated as disabled parking.
  - C22 (PARK-DISABLED-02): WHEN parking in a disabled parking space, the DRIVER MUST have a disabled license plate or state issued removable windshield identification card on the vehicle.

## Conflicting extracted rules (0)


## Missing gold rules (34)

- PARK-GEN-01: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-HWY-05: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
- PARK-DIS-02: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
- PARK-DIS-03: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
- PARK-DIS-04: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
- PARK-DIS-05: WHEN at a striped area adjacent to a DISABLED PARKING SPACE OR a striped area in front of a business entrance adjacent to a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK in the striped area.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-03: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-07: WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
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

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (15)

- PARK-NPSS-07 ← C7
- PARK-NPS-01 ← C9
- PARK-NPS-02 ← C10
- PARK-NPS-03 ← C11
- PARK-NPS-04 ← C12
- PARK-NPS-05 ← C13
- PARK-NPS-06 ← C14
- PARK-NP-01 ← C15
- PARK-NP-02 ← C16
- PARK-HWY-01 ← C17
- PARK-HWY-02 ← C18
- PARK-HWY-03 ← C19
- PARK-HWY-04 ← C20
- PARK-PAR-05 ← C25
- PARK-HILL-01 ← C24

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
