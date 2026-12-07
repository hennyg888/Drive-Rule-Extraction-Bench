# Semantic match: tx_parking_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 36 covered, 14 partial, 9 missing |
| Extracted rules (53) | 50 match, 0 conflict, 1 duplicate, 2 out of scope, 0 extra |

## Partial gold rules (14)

- **PARK-NPSS-01** (exception; conditions and exceptions): C3 states no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-PROH-01): WHEN the place is on the road side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
- **PARK-NPSS-02** (exception; conditions and exceptions): C4 states no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-PROH-02): WHEN the place is a sidewalk or crosswalk, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
- **PARK-NPSS-03** (exception; conditions and exceptions): C5 states no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-PROH-03): WHEN the place is within an intersection, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
- **PARK-NPSS-04** (exception; conditions and exceptions): C6 and C7 state no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-PROH-04): WHEN the place is between a safety zone and the adjacent curb, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
  - C7 (PARK-PROH-05): WHEN the place is within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
- **PARK-NPSS-05** (exception; conditions and exceptions): C8 states no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-PROH-06): WHEN the place is alongside or opposite a street excavation or obstruction AND parking, standing, or stopping there would obstruct traffic, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
- **PARK-NPSS-06** (exception; conditions and exceptions): C9 states no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C9 (PARK-PROH-07): WHEN the place is a bridge or other elevated structure on a highway OR within a highway tunnel, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
- **PARK-NPSS-08** (exception; conditions and exceptions): C11 states no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C11 (PARK-PROH-09): WHEN an official sign at the place prohibits stopping, the DRIVER MUST NOT park, stop, or allow a vehicle to stand idling.
- **PARK-HWY-04** (condition; conditions and exceptions): C24 omits gold's condition "the vehicle cannot be parked off the road"; it applies to any vehicle parked there at night.
  - gold: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
  - C24 (PARK-HIWY-04): WHEN a vehicle is parked or standing on the paved part of a highway outside a business or residential district at night, the DRIVER MUST use the parking lights or leave the headlights on dim.
- **PARK-DIS-04** (condition; conditions and exceptions): C29 limits to "parking near an access or curb ramp at a DISABLED PARKING SPACE"; gold applies to any parking, stopping or standing.
  - gold: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
  - C29 (PARK-DISP-04): WHEN parking near an access or curb ramp at a DISABLED PARKING SPACE, the DRIVER MUST NOT block the access or curb ramp.
- **PARK-PAR-06** (strength; strength): C41 says "MUST ... ending about six inches from the curb"; gold says "SHOULD end up about six inches".
  - gold: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
  - C41 (PARK-PARL-05): WHEN the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it, ending about six inches from the curb.
- **PARK-PAR-08** (action; faithfulness): C38 says only "MUST NOT park more than 18 inches"; gold requires "6 to 18 inches from the curb", including the minimum.
  - gold: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
  - C38 (PARK-PARL-02): WHEN parallel parking, the DRIVER MUST NOT park more than 18 inches from the curb or edge of the road.
- **PARK-LEAVE-01** (strength; strength): C46 says "SHOULD ... check all mirrors"; gold says "MUST check all mirrors".
  - gold: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
  - C46 (PARK-LEAVE-01): WHEN leaving a parking space, the DRIVER SHOULD use caution and check all mirrors to make sure nothing is obstructing the vehicle's path, especially pedestrians or children.
- **PARK-ENF-01** (strength; strength): C49 says "MUST park the vehicle as far to the right"; gold says "SHOULD ... PARK as far to the right".
  - gold: WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
  - C49 (PARK-LE-01): WHEN stopped by law enforcement, the DRIVER MUST park the vehicle as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
- **PARK-ENF-02** (strength; strength): C50 says "MUST place the vehicle in a parking position"; gold says "SHOULD place the vehicle in a parking position".
  - gold: WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.
  - C50 (PARK-LE-02): WHEN stopped by law enforcement, the DRIVER MUST place the vehicle in a parking position, set the emergency brake, turn the engine off, and activate the hazard warning lights.

## Conflicting extracted rules (0)


## Missing gold rules (9)

- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-HWY-05: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
- PARK-BRK-01: WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.
- PARK-CO-01: WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.
- PARK-CO-02: WHEN the car is parked, the DRIVER MUST NOT leave the motor running with the windows closed.
- PARK-CO-03: WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (1)

- C33 (PARK-DISP-08): WHEN the place is a DISABLED PARKING SPACE marked with a reserved parking sign, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling, UNLESS the vehicle has a disabled license plate or a windshield identification card. — repeats C26's disabled-space prohibition for the reserved parking sign

## Out of scope (2)

- C28 (PARK-DISP-03): WHEN holding a disabled parking windshield identification card, the DRIVER MUST NOT lend the card to someone else. — lending a windshield card is out of scope per scope notes
- C30 (PARK-DISP-05): WHEN making, selling, possessing, or displaying a disabled parking windshield identification card, the DRIVER MUST NOT make, sell, possess, or display a counterfeit card, or alter a card. — counterfeiting or altering a windshield card is out of scope per scope notes

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (36)

- PARK-GEN-01 ← C2
- PARK-GEN-02 ← C1, C34
- PARK-GEN-03 ← C34
- PARK-GEN-04 ← C36
- PARK-NPSS-07 ← C10
- PARK-NPSS-09 ← C53
- PARK-NPS-01 ← C12
- PARK-NPS-02 ← C13
- PARK-NPS-03 ← C14
- PARK-NPS-04 ← C15
- PARK-NPS-05 ← C16, C17
- PARK-NPS-06 ← C18
- PARK-NP-01 ← C19
- PARK-NP-02 ← C20
- PARK-NP-03 ← C51
- PARK-NP-04 ← C52
- PARK-HWY-01 ← C21
- PARK-HWY-02 ← C22
- PARK-HWY-03 ← C23
- PARK-DIS-01 ← C26
- PARK-DIS-02 ← C31
- PARK-DIS-03 ← C27
- PARK-DIS-05 ← C32
- PARK-PAR-01 ← C39
- PARK-PAR-02 ← C39
- PARK-PAR-03 ← C40
- PARK-PAR-04 ← C41
- PARK-PAR-05 ← C37
- PARK-PAR-07 ← C42
- PARK-HILL-01 ← C35
- PARK-HILL-02 ← C43
- PARK-HILL-03 ← C44
- PARK-HILL-04 ← C45
- PARK-LEAVE-02 ← C47
- PARK-LEAVE-03 ← C48
- PARK-BIKE-01 ← C25

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | CYCLIST |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
