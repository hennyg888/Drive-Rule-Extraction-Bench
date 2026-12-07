# Semantic match: tx_parking_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_parking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 43 covered, 12 partial, 4 missing |
| Extracted rules (61) | 57 match, 0 conflict, 0 duplicate, 2 out of scope, 2 extra |

## Partial gold rules (12)

- **PARK-NPSS-01** (exception; conditions and exceptions): C13 bans STOP with no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C13 (PARK-NOSTOP-01): WHEN on the road side of any vehicle stopped or PARKED at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NPSS-02** (exception; conditions and exceptions): C14 bans STOP with no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C14 (PARK-NOSTOP-02): WHEN on a sidewalk or crosswalk, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NPSS-03** (exception; conditions and exceptions): C15 bans STOP with no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C15 (PARK-NOSTOP-03): WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NPSS-04** (exception; conditions and exceptions): C16 bans STOP with no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C16 (PARK-NOSTOP-04): WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NPSS-05** (exception; conditions and exceptions): C17 bans STOP with no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C17 (PARK-NOSTOP-05): WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NPSS-06** (exception; conditions and exceptions): C18 bans STOP with no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C18 (PARK-NOSTOP-06): WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NPSS-08** (exception; conditions and exceptions): C20 bans STOP with no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals".
  - gold: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C20 (PARK-NOSTOP-08): WHEN an official sign prohibits stopping, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NPSS-10** (action; faithfulness): C19 bans "PARK, STOP or STAND" on light rail tracks; gold also bans "drive" on the tracks.
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C19 (PARK-NOSTOP-07): WHEN on any railroad track, including light rail tracks, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NP-04** (condition; conditions and exceptions): C30 applies only "near the scene of an emergency"; gold applies "WHEN about to PARK" wherever it would interfere.
  - gold: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
  - C30 (PARK-NOSTD-09): WHEN near the scene of an emergency, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene.
- **PARK-PAR-05** (condition; conditions and exceptions): C55 applies to any parking "on a roadway that allows two-way traffic"; gold limits it to "PARALLEL PARKING".
  - gold: WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
  - C55 (PARK-PARA-05): WHEN on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
- **PARK-PAR-08** (action; faithfulness): C58 only says "not more than 18 inches"; gold requires "6 to 18 inches from the curb", including the minimum.
  - gold: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
  - C58 (PARK-PARA-08): WHEN parallel PARKED, the DRIVER MUST NOT leave the vehicle more than 18 inches from the curb or edge of the road.
- **PARK-BIKE-02** (exception; conditions and exceptions): C61 has no exception; gold adds "UNLESS the CYCLIST is stopping temporarily to obey signs, signals".
  - gold: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.
  - C61 (PARK-BIKE-02): WHEN needing to stop, PARK or make repairs to the bicycle, the CYCLIST MUST move off the street.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.

## Duplicates (0)

None.

## Out of scope (2)

- C39 (PARK-HWY-07): WHEN the vehicle breaks down AND the DRIVER cannot get the car off the road, the DRIVER MUST get everyone out of the car and off the road. — getting people out of a stuck car is out of scope per scope notes
- C46 (PARK-HWY-14): WHEN PARKED after being stopped by law enforcement AND it is night, the DRIVER SHOULD turn on the interior dome light. — conduct during a traffic stop is out of scope per scope notes

## Extra (no gold equivalent) (2)

- C40 (PARK-HWY-08): WHEN the vehicle breaks down AND the DRIVER cannot get the car off the road, the DRIVER SHOULD use portable warning devices to warn oncoming traffic.
- C43 (PARK-HWY-11): WHEN the vehicle has broken down, the DRIVER MUST tie a white cloth to the radio antenna, door handle or other place where it may be easily seen, or raise the hood if no white cloth is available.

## Covered gold rules (43)

- PARK-GEN-01 ← C2
- PARK-GEN-02 ← C4, C1
- PARK-GEN-03 ← C3
- PARK-GEN-04 ← C6
- PARK-NPSS-07 ← C19
- PARK-NPSS-09 ← C21
- PARK-NPS-01 ← C22
- PARK-NPS-02 ← C23
- PARK-NPS-03 ← C24
- PARK-NPS-04 ← C25
- PARK-NPS-05 ← C26, C27
- PARK-NPS-06 ← C28
- PARK-NP-01 ← C31
- PARK-NP-02 ← C32
- PARK-NP-03 ← C29
- PARK-HWY-01 ← C33
- PARK-HWY-02 ← C34
- PARK-HWY-03 ← C35
- PARK-HWY-04 ← C36
- PARK-HWY-05 ← C37
- PARK-DIS-01 ← C47
- PARK-DIS-02 ← C47
- PARK-DIS-03 ← C48
- PARK-DIS-04 ← C49
- PARK-DIS-05 ← C50
- PARK-PAR-01 ← C51, C53
- PARK-PAR-02 ← C52
- PARK-PAR-03 ← C54
- PARK-PAR-04 ← C56
- PARK-PAR-06 ← C57
- PARK-PAR-07 ← C59
- PARK-HILL-01 ← C5
- PARK-LEAVE-01 ← C7
- PARK-LEAVE-02 ← C8
- PARK-LEAVE-03 ← C9
- PARK-ENF-01 ← C44
- PARK-ENF-02 ← C45
- PARK-BRK-01 ← C38
- PARK-BRK-02 ← C41, C42
- PARK-CO-01 ← C10
- PARK-CO-02 ← C11
- PARK-CO-03 ← C12
- PARK-BIKE-01 ← C60

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PARK | PARK |
| STAND | STAND |
| STOP | STOP |
| HIGHWAY | HIGHWAY |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
