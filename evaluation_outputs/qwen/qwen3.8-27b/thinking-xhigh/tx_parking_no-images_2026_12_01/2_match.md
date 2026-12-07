# Semantic match: tx_parking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 22 covered, 14 partial, 23 missing |
| Extracted rules (33) | 32 match, 0 conflict, 0 duplicate, 1 out of scope, 0 extra |

## Partial gold rules (14)

- **PARK-NPSS-01** (strength; strength): C2 says "SHOULD NOT park, stop, or stand"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C2 (PARK-ALL3-01): WHEN a vehicle is stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT park, stop, or stand the vehicle on the road side of that vehicle.
- **PARK-NPSS-02** (strength; strength): C3 says "SHOULD NOT park, stop, or stand"; gold says "MUST NOT PARK, STOP" on a sidewalk or crosswalk.
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-ALL3-02): WHEN the vehicle is on a sidewalk or crosswalk, the DRIVER SHOULD NOT park, stop, or stand the vehicle.
- **PARK-NPSS-03** (strength; strength): C4 says "SHOULD NOT park, stop, or stand"; gold says "MUST NOT" within an intersection.
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-ALL3-03): WHEN the vehicle is within an intersection, the DRIVER SHOULD NOT park, stop, or stand the vehicle.
- **PARK-NPSS-04** (strength; strength): C5 says "SHOULD NOT park, stop, or stand"; gold says "MUST NOT" near a safety zone.
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-ALL3-04): WHEN a safety zone is present, the DRIVER SHOULD NOT park, stop, or stand the vehicle between the safety zone and adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of the safety zone.
- **PARK-NPSS-05** (strength; strength): C6 says "SHOULD NOT park, stop, or stand"; gold says "MUST NOT" alongside an obstructing excavation.
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-ALL3-05): WHEN a street excavation or obstruction is present AND stopping, standing, or parking alongside or opposite it would obstruct traffic, the DRIVER SHOULD NOT park, stop, or stand the vehicle alongside or opposite it.
- **PARK-NPSS-06** (strength; strength): C7 says "SHOULD NOT park, stop, or stand"; gold says "MUST NOT" on a bridge or in a tunnel.
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PARK-ALL3-06): WHEN the vehicle is on a bridge or other elevated structure on a highway OR within a highway tunnel, the DRIVER SHOULD NOT park, stop, or stand the vehicle.
- **PARK-NPSS-07** (strength; strength): C8 says "SHOULD NOT park, stop, or stand" on railroad tracks; gold says "MUST NOT".
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C8 (PARK-ALL3-07): WHEN the vehicle is on any railroad track, the DRIVER SHOULD NOT park, stop, or stand the vehicle.
- **PARK-NPSS-08** (strength; strength): C9 says "SHOULD NOT park, stop, or stand"; gold says "MUST NOT STOP" where a sign prohibits stopping.
  - gold: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C9 (PARK-ALL3-08): WHEN an official sign prohibits stopping, the DRIVER SHOULD NOT park, stop, or stand the vehicle at that place.
- **PARK-DIS-02** (exception; conditions and exceptions): C23 excepts any vehicle "has ... a WINDSHIELD IDENTIFICATION CARD"; gold requires the card be "visible" in such municipalities.
  - gold: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
  - C23 (PARK-DISB-01): WHEN a parking space is designated as a DISABLED PARKING SPACE, the DRIVER MUST NOT park, stand, or stop the vehicle in the space, UNLESS the vehicle has a DISABLED LICENSE PLATE or a WINDSHIELD IDENTIFICATION CARD.
- **PARK-DIS-04** (condition; conditions and exceptions): C26 covers only "park the vehicle so as to block it"; gold covers "parking, stopping or standing".
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C26 (PARK-DISB-04): WHEN an access or curb ramp is present, the DRIVER MUST NOT park the vehicle so as to block it.
- **PARK-HILL-01** (condition; conditions and exceptions): C29 applies "when the vehicle stands on any grade"; gold applies "when leaving the vehicle unattended on any grade".
  - gold: WHEN leaving the vehicle unattended on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road.
  - C29 (PARK-UNAT-02): WHEN the vehicle stands on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road.
- **PARK-LEAVE-01** (strength; strength): C31 says "SHOULD check all mirrors"; gold says "MUST check all mirrors".
  - gold: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
  - C31 (PARK-LEAV-01): WHEN the DRIVER is leaving a parking space, the DRIVER SHOULD check all mirrors to make sure nothing is obstructing the vehicle's path, look back before and while backing up, and use a signal to notify other drivers.
- **PARK-LEAVE-02** (strength; strength): C31 says "SHOULD ... look back before and while backing up"; gold says "MUST look back".
  - gold: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
  - C31 (PARK-LEAV-01): WHEN the DRIVER is leaving a parking space, the DRIVER SHOULD check all mirrors to make sure nothing is obstructing the vehicle's path, look back before and while backing up, and use a signal to notify other drivers.
- **PARK-LEAVE-03** (strength; strength): C31 says "SHOULD ... use a signal"; gold says "MUST signal to notify other DRIVERS".
  - gold: WHEN leaving a parking space, the DRIVER MUST signal to notify other DRIVERS.
  - C31 (PARK-LEAV-01): WHEN the DRIVER is leaving a parking space, the DRIVER SHOULD check all mirrors to make sure nothing is obstructing the vehicle's path, look back before and while backing up, and use a signal to notify other drivers.

## Conflicting extracted rules (0)


## Missing gold rules (23)

- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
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

- C25 (PARK-DISB-03): WHEN the DRIVER possesses a WINDSHIELD IDENTIFICATION CARD, the DRIVER MUST NOT lend the card to someone else. — lending a windshield card is out of scope per scope notes

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (22)

- PARK-GEN-01 ← C1
- PARK-GEN-02 ← C1, C28
- PARK-GEN-03 ← C28
- PARK-NPS-01 ← C10
- PARK-NPS-02 ← C11
- PARK-NPS-03 ← C12
- PARK-NPS-04 ← C13
- PARK-NPS-05 ← C14
- PARK-NPS-06 ← C15
- PARK-NP-01 ← C16
- PARK-NP-02 ← C17
- PARK-NP-04 ← C32
- PARK-HWY-01 ← C18
- PARK-HWY-02 ← C19
- PARK-HWY-03 ← C20
- PARK-HWY-04 ← C21
- PARK-HWY-05 ← C33
- PARK-DIS-01 ← C23
- PARK-DIS-03 ← C24
- PARK-DIS-05 ← C27
- PARK-PAR-05 ← C30
- PARK-BIKE-01 ← C22

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| DISABLED LICENSE PLATE | (no gold equivalent) |
| WINDSHIELD IDENTIFICATION CARD | (no gold equivalent) |
