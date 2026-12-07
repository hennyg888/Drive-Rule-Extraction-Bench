# Semantic match: tx_parking_full-corpus_2026_11_30

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_parking_full-corpus_2026_11_30.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 32 covered, 4 partial, 23 missing |
| Extracted rules (40) | 37 match, 0 conflict, 0 duplicate, 3 out of scope, 0 extra |

## Partial gold rules (4)

- **PARK-GEN-01** (strength; strength): C2 says "SHOULD look behind for any oncoming traffic"; gold says "MUST look behind".
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
  - C2 (PARK-GEN-02): WHEN about to open a car door after leaving the VEHICLE, the DRIVER SHOULD look behind for any oncoming traffic.
- **PARK-DIS-01** (action; faithfulness): C24 only says "MUST NOT park in the disabled parking space"; gold says "MUST NOT PARK, STOP or STAND".
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C24 (PARK-DIS-01): WHEN parking in a disabled parking space AND the VEHICLE does not have a disabled license plate or state issued removable windshield identification card, the DRIVER MUST NOT park in the disabled parking space.
- **PARK-DIS-04** (condition; conditions and exceptions): C27 limits to "parking near a disabled parking space"; gold applies whenever "parking, stopping or standing the vehicle".
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C27 (PARK-DIS-04): WHEN parking near a disabled parking space, the DRIVER MUST NOT block an access or curb ramp.
- **PARK-LEAVE-01** (strength; strength): C37 says "SHOULD check all mirrors"; gold says "MUST check all mirrors".
  - gold: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
  - C37 (PARK-LEAVE-01): WHEN leaving any parking space, the DRIVER SHOULD check all mirrors to make sure nothing is obstructing the VEHICLE's path, especially pedestrians or children.

## Conflicting extracted rules (0)


## Missing gold rules (23)

- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-HWY-05: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
- PARK-DIS-02: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-03: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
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

- C26 (PARK-DIS-03): WHEN holding a disabled parking windshield identification card, the DRIVER MUST NOT lend the windshield identification card to someone else. — lending a windshield card is out of scope per scope notes
- C28 (PARK-DIS-05): WHEN dealing with a disabled parking windshield identification card, the DRIVER MUST NOT make, sell, possess, or display a counterfeit disabled parking windshield identification card, or alter a disabled parking windshield identification card. — counterfeiting a windshield card is out of scope per scope notes
- C40 (PARK-COAST-01): WHEN coasting on a downgrade, the DRIVER MUST NOT drive with the gears or transmission in neutral. — coasting is out of scope per scope notes

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (32)

- PARK-GEN-02 ← C1, C30
- PARK-GEN-03 ← C30
- PARK-NPSS-01 ← C3, C11
- PARK-NPSS-02 ← C4, C11
- PARK-NPSS-03 ← C5, C11
- PARK-NPSS-04 ← C6, C11
- PARK-NPSS-05 ← C7, C11
- PARK-NPSS-06 ← C8, C11
- PARK-NPSS-07 ← C9
- PARK-NPSS-08 ← C10, C11
- PARK-NPS-01 ← C12
- PARK-NPS-02 ← C13
- PARK-NPS-03 ← C14
- PARK-NPS-04 ← C15
- PARK-NPS-05 ← C16
- PARK-NPS-06 ← C17
- PARK-NP-01 ← C18
- PARK-NP-02 ← C19
- PARK-HWY-01 ← C20
- PARK-HWY-02 ← C21
- PARK-HWY-03 ← C22
- PARK-HWY-04 ← C23
- PARK-DIS-03 ← C25
- PARK-DIS-05 ← C29
- PARK-PAR-05 ← C32
- PARK-PAR-07 ← C33
- PARK-HILL-01 ← C31
- PARK-HILL-02 ← C34
- PARK-HILL-03 ← C35
- PARK-HILL-04 ← C36
- PARK-LEAVE-02 ← C38
- PARK-LEAVE-03 ← C39

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
