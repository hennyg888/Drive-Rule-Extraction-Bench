# Semantic match: tx_parking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 23 covered, 12 partial, 24 missing |
| Extracted rules (36) | 33 match, 0 conflict, 0 duplicate, 3 out of scope, 0 extra |

## Partial gold rules (12)

- **PARK-GEN-02** (condition; conditions and exceptions): C30 applies brake duty only when car will "stand idling unattended"; gold applies "when leaving the vehicle unattended", engine running or not.
  - gold: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.
  - C30 (PARK-PROC-01): WHEN the DRIVER permits their car to stand idling unattended, the DRIVER MUST turn off the engine, lock the ignition, remove the key from the ignition, and set the brake.
- **PARK-HWY-02** (strength; strength): C25 says "SHOULD leave plenty of room"; gold says "MUST leave plenty of room for others to pass".
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.
  - C25 (PARK-COND-02): WHEN the DRIVER parks on the paved part of any highway outside of an URBAN AREA AND the DRIVER cannot park off the road, the DRIVER SHOULD leave plenty of room for others to pass.
- **PARK-HWY-03** (strength; strength): C26 says "SHOULD be seen for at least 200 feet"; gold says "MUST make sure the vehicle can be seen".
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.
  - C26 (PARK-COND-03): WHEN the DRIVER parks on the paved part of any highway outside of an URBAN AREA AND the DRIVER cannot park off the road, the DRIVER SHOULD be seen for at least 200 feet from each direction.
- **PARK-HWY-04** (strength; strength): C27 says "SHOULD use parking lights"; gold says "MUST use the parking lights or leave the headlights on dim".
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
  - C27 (PARK-COND-04): WHEN the DRIVER parks on the paved part of any highway outside of an URBAN AREA AND the DRIVER cannot park off the road AND it is night, the DRIVER SHOULD use parking lights or leave headlights on dim.
- **PARK-HWY-05** (strength; strength): C28 says "SHOULD leave parking lights or low beam headlights on"; gold says "MUST leave" them on.
  - gold: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
  - C28 (PARK-COND-05): WHEN the DRIVER parks on an unlighted highway at night, the DRIVER SHOULD leave parking lights or low beam headlights on.
- **PARK-DIS-01** (action; faithfulness): C18 restricts only "parks in a DISABLED PARKING SPACE"; gold forbids to "PARK, STOP or STAND" there without plate or card.
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C18 (PARK-DISA-01): WHEN the DRIVER parks in a DISABLED PARKING SPACE, the DRIVER MUST have a disabled license plate or state issued removable windshield identification card.
- **PARK-DIS-04** (condition; conditions and exceptions): C21 applies "WHEN the DRIVER is parking"; gold applies "WHEN parking, stopping or standing the vehicle".
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C21 (PARK-DISA-04): WHEN the DRIVER is parking, the DRIVER MUST NOT block an access or curb ramp.
- **PARK-PAR-05** (condition; conditions and exceptions): C32 applies whenever "the DRIVER parks on a roadway that allows two-way traffic"; gold limits to "PARALLEL PARKING" there.
  - gold: WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
  - C32 (PARK-PROC-03): WHEN the DRIVER parks on a roadway that allows two-way traffic, the DRIVER MUST park with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
- **PARK-HILL-01** (condition; conditions and exceptions): C31 applies when car will "stand idling unattended on any GRADE"; gold applies to any vehicle "left unattended on any grade".
  - gold: WHEN leaving the vehicle unattended on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road.
  - C31 (PARK-PROC-02): WHEN the DRIVER permits their car to stand idling unattended on any GRADE, the DRIVER MUST turn the front wheels to the curb or side of the road.
- **PARK-HILL-04** (condition; conditions and exceptions): C35 applies to "parks on a hill without a curb" in any direction; gold limits to "facing uphill where there is no curb".
  - gold: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.
  - C35 (PARK-PROC-06): WHEN the DRIVER parks on a hill without a curb, the DRIVER MUST turn the wheels to the right.
- **PARK-LEAVE-01** (strength; strength): C36 says "SHOULD check all mirrors"; gold says "MUST check all mirrors".
  - gold: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
  - C36 (PARK-PROC-07): WHEN the DRIVER leaves any parking space, the DRIVER SHOULD check all mirrors and use a signal.
- **PARK-LEAVE-03** (strength; strength): C36 says "SHOULD ... use a signal"; gold says "MUST signal to notify other DRIVERS".
  - gold: WHEN leaving a parking space, the DRIVER MUST signal to notify other DRIVERS.
  - C36 (PARK-PROC-07): WHEN the DRIVER leaves any parking space, the DRIVER SHOULD check all mirrors and use a signal.

## Conflicting extracted rules (0)


## Missing gold rules (24)

- PARK-GEN-01: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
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
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
- PARK-LEAVE-02: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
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

## Out of scope (3)

- C20 (PARK-DISA-03): WHEN the DRIVER possesses a disabled parking windshield identification card, the DRIVER MUST NOT lend their windshield identification card to someone else. — lending a windshield card is out of scope per scope notes
- C22 (PARK-DISA-05): WHEN the DRIVER is using a disabled parking windshield identification card, the DRIVER MUST NOT make, sell, possess, or display a counterfeit disabled parking windshield identification card, or alter a disabled parking windshield identification card. — counterfeiting a windshield card is out of scope per scope notes
- C29 (PARK-COND-06): WHEN the DRIVER is in the roundabout circle, the DRIVER MUST NOT stop for emergency vehicles. — yielding to emergency vehicles in a roundabout is out of scope per scope notes

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (23)

- PARK-GEN-03 ← C30
- PARK-GEN-04 ← C30
- PARK-NPSS-01 ← C1, C9
- PARK-NPSS-02 ← C2, C9
- PARK-NPSS-03 ← C3, C9
- PARK-NPSS-04 ← C4, C9
- PARK-NPSS-05 ← C5, C9
- PARK-NPSS-06 ← C6, C9
- PARK-NPSS-07 ← C7
- PARK-NPSS-08 ← C8, C9
- PARK-NPS-01 ← C10
- PARK-NPS-02 ← C11
- PARK-NPS-03 ← C12
- PARK-NPS-04 ← C13
- PARK-NPS-05 ← C14
- PARK-NPS-06 ← C15
- PARK-NP-01 ← C16
- PARK-NP-02 ← C17
- PARK-HWY-01 ← C24
- PARK-DIS-03 ← C19
- PARK-DIS-05 ← C23
- PARK-HILL-02 ← C33
- PARK-HILL-03 ← C34

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| SIDEWALK | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| INTERSECTION | (no gold equivalent) |
| SAFETY ZONE | (no gold equivalent) |
| STREET EXCAVATION | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| HIGHWAY TUNNEL | (no gold equivalent) |
| RAILROAD TRACK | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| FIRE STATION | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| STRIPED AREA | (no gold equivalent) |
| GRADE | (no gold equivalent) |
| URBAN AREA | (no gold equivalent) |
| DRIVER | DRIVER |
