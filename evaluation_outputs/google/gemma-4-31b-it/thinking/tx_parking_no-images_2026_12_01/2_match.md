# Semantic match: tx_parking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 28 covered, 9 partial, 22 missing |
| Extracted rules (41) | 38 match, 0 conflict, 0 duplicate, 3 out of scope, 0 extra |

## Partial gold rules (9)

- **PARK-GEN-01** (strength; strength): C2 says "SHOULD look behind"; gold says "MUST look behind for any oncoming traffic".
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
  - C2 (PARK-GEN-02): WHEN opening a car door, the DRIVER SHOULD look behind for any oncoming traffic.
- **PARK-NPS-06** (action; faithfulness): C17 bans "park or allow a vehicle to stand idling"; gold bans "PARK or STAND" in any form under the sign.
  - gold: WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.
  - C17 (PARK-PROH-14): WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT park or allow a vehicle to stand idling.
- **PARK-HWY-05** (condition; conditions and exceptions): C23 applies only "on the paved part of a highway outside a business or residential district"; gold applies on any "unlighted HIGHWAY at night".
  - gold: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
  - C23 (PARK-HWY-04): WHEN parking on the paved part of a highway outside a business or residential district at night because they cannot park off the road, the DRIVER MUST use parking lights or leave headlights on dim.
- **PARK-DIS-01** (exception; conditions and exceptions): C25 bans parking, standing, stopping outright; gold adds "UNLESS the vehicle has a disabled license plate or ... card".
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C25 (PARK-DISA-01): WHEN in a DISABLED_SPACE, the DRIVER MUST NOT park, stand, or stop a vehicle.
  - C26 (PARK-DISA-02): WHEN parking in a DISABLED_SPACE, the DRIVER MUST have a DISABLED_CREDENTIAL.
- **PARK-DIS-02** (exception; conditions and exceptions): C25 has no exception; gold adds "UNLESS a disabled parking windshield identification card is visible OR ... disabled license plate".
  - gold: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
  - C25 (PARK-DISA-01): WHEN in a DISABLED_SPACE, the DRIVER MUST NOT park, stand, or stop a vehicle.
- **PARK-DIS-04** (condition; conditions and exceptions): C29 applies only "near a disabled parking area"; gold applies whenever "parking, stopping or standing the vehicle".
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C29 (PARK-DISA-05): WHEN near a disabled parking area, the DRIVER MUST NOT block an access or curb ramp.
- **PARK-PAR-03** (action; faithfulness): C36 only says "make sure you will not interfere with oncoming traffic"; gold adds turning wheels right and backing slowly.
  - gold: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
  - C36 (PARK-PROC-02): WHEN parallel parking, the DRIVER MUST make sure you will not interfere with oncoming traffic.
- **PARK-ENF-01** (strength; strength): C39 says "MUST park ... as far to the right"; gold says "SHOULD ... PARK as far to the right".
  - gold: WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
  - C39 (PARK-LAW-01): WHEN stopped by law enforcement, the DRIVER MUST park the vehicle as far to the right of the main traffic lane as possible.
- **PARK-ENF-02** (strength; strength): C40 says "MUST place the vehicle in a parking position"; gold says "SHOULD place the vehicle in a parking position".
  - gold: WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.
  - C40 (PARK-LAW-02): WHEN stopped by law enforcement, the DRIVER MUST place the vehicle in a parking position, set the emergency brake, turn the engine off, and activate the hazard warning lights.

## Conflicting extracted rules (0)


## Missing gold rules (22)

- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-07: WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.
- PARK-LEAVE-01: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
- PARK-LEAVE-02: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
- PARK-BRK-01: WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.
- PARK-CO-01: WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.
- PARK-CO-02: WHEN the car is parked, the DRIVER MUST NOT leave the motor running with the windows closed.
- PARK-CO-03: WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (0)

None.

## Out of scope (3)

- C28 (PARK-DISA-04): WHEN possessing a disabled parking windshield identification card, the DRIVER MUST NOT lend the windshield identification card to someone else. — lending a windshield card is out of scope per scope notes
- C30 (PARK-DISA-06): WHEN possessing disabled credentials, the DRIVER MUST NOT make, sell, possess, or display a counterfeit disabled parking windshield identification card, or alter a disabled parking windshield identification card. — counterfeiting a windshield card is out of scope per scope notes
- C41 (PARK-LAW-03): WHEN approached by an authorized emergency vehicle, the DRIVER MUST immediately stop. — stopping for emergency vehicles is a yielding stop, out of scope

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (28)

- PARK-GEN-02 ← C1
- PARK-GEN-03 ← C32, C34
- PARK-NPSS-01 ← C4, C3
- PARK-NPSS-02 ← C5, C3
- PARK-NPSS-03 ← C6, C3
- PARK-NPSS-04 ← C7, C3
- PARK-NPSS-05 ← C8, C3
- PARK-NPSS-06 ← C9, C3
- PARK-NPSS-07 ← C10
- PARK-NPSS-08 ← C11, C3
- PARK-NPS-01 ← C12
- PARK-NPS-02 ← C13
- PARK-NPS-03 ← C14
- PARK-NPS-04 ← C15
- PARK-NPS-05 ← C16
- PARK-NP-01 ← C18
- PARK-NP-02 ← C19
- PARK-HWY-01 ← C20
- PARK-HWY-02 ← C21
- PARK-HWY-03 ← C22
- PARK-HWY-04 ← C23
- PARK-DIS-03 ← C27
- PARK-DIS-05 ← C31
- PARK-PAR-02 ← C35
- PARK-PAR-05 ← C37
- PARK-HILL-01 ← C33
- PARK-LEAVE-03 ← C38
- PARK-BIKE-01 ← C24

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| SIT | (no gold equivalent) |
| SIT_IDLING | STAND |
| DISABLED_SPACE | DISABLED PARKING SPACE |
| DISABLED_CREDENTIAL | (no gold equivalent) |
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
