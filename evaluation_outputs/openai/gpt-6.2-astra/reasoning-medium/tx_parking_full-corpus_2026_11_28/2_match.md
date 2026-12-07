# Semantic match: tx_parking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 45 covered, 13 partial, 1 missing |
| Extracted rules (71) | 53 match, 0 conflict, 0 duplicate, 15 out of scope, 3 extra |

## Partial gold rules (13)

- **PARK-NPSS-01** (strength; strength): C4 says "SHOULD NOT park, stop or stand idling"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-LOC-04): WHEN on the roadway side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT park, stop or stand idling.
- **PARK-NPSS-02** (strength; strength): C5 says "SHOULD NOT park, stop or stand idling"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-LOC-05): WHEN on a sidewalk or crosswalk, the DRIVER SHOULD NOT park, stop or stand idling.
- **PARK-NPSS-03** (strength; strength): C6 says "SHOULD NOT park, stop or stand idling"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-LOC-06): WHEN within an intersection, the DRIVER SHOULD NOT park, stop or stand idling.
- **PARK-NPSS-04** (strength; strength): C7 says "SHOULD NOT park, stop or stand idling"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PARK-LOC-07): WHEN between a safety zone and the adjacent curb OR within 30 feet of the point on the curb immediately opposite the end of a safety zone, the DRIVER SHOULD NOT park, stop or stand idling.
- **PARK-NPSS-05** (strength; strength): C8 says "SHOULD NOT park, stop or stand idling"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-LOC-08): WHEN alongside or opposite a street excavation or obstruction AND stopping there would obstruct traffic, the DRIVER SHOULD NOT park, stop or stand idling.
- **PARK-NPSS-06** (strength; strength): C9 says "SHOULD NOT park, stop or stand idling"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C9 (PARK-LOC-09): WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT park, stop or stand idling.
- **PARK-NPSS-07** (strength; strength): C11 says "SHOULD NOT park or stand idling" on tracks; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C10 (PARK-LOC-10): WHEN on a railroad track, the DRIVER MUST NOT stop.
  - C11 (PARK-LOC-11): WHEN on a railroad track, the DRIVER SHOULD NOT park or stand idling.
- **PARK-NPSS-10** (action; faithfulness): C21 says "MUST NOT stop or park"; gold says "MUST NOT drive, STOP or PARK the vehicle on the tracks".
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C21 (PARK-LOC-21): WHEN on light rail tracks, the DRIVER MUST NOT stop or park the vehicle.
- **PARK-NP-03** (action; faithfulness): C1 says only "MUST NOT park on that street"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C1 (PARK-LOC-01): WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT park on that street.
- **PARK-NP-04** (condition; conditions and exceptions): C2 applies "WHEN parking near the scene of an emergency"; gold applies whenever "about to PARK", anywhere interference occurs.
  - gold: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
  - C2 (PARK-LOC-02): WHEN parking near the scene of an emergency, the DRIVER MUST NOT park where the vehicle interferes with an ambulance arriving at or departing from the scene.
- **PARK-DIS-03** (condition; granularity): C27 limits the card exception to "transporting the person to whom it was issued" only for parking; gold bars any use: "MUST NOT use the card".
  - gold: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
  - C27 (PARK-ACC-01): WHEN a parking space is reserved for individuals with disabilities, the DRIVER MUST NOT park, stop or stand idling in the space, UNLESS the vehicle has a disabled license plate OR the vehicle has a state-issued removable windshield identification card and is transporting the person to whom it was issued.
- **PARK-HILL-04** (condition; conditions and exceptions): C39 applies "parking on a hill" without a curb, any direction; gold limits to "parking facing uphill where there is no curb".
  - gold: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.
  - C39 (PARK-SEC-08): WHEN parking on a hill at the right edge of a road without a curb, the DRIVER MUST turn the front wheels to the right.
- **PARK-BIKE-02** (exception; conditions and exceptions): C26 has no exception; gold adds "UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.
  - C26 (PARK-ROAD-05): WHEN intending to stop, park or repair the bicycle, the CYCLIST MUST move off the street.

## Conflicting extracted rules (0)


## Missing gold rules (1)

- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.

## Duplicates (0)

None.

## Out of scope (15)

- C20 (PARK-LOC-20): WHEN pulling over for an emergency vehicle at a roundabout, the DRIVER MUST pull over on an approach or exit and, if already in the circle, clear the circle before stopping. — yielding to emergency vehicles at roundabouts is out of scope
- C28 (PARK-ACC-02): WHEN holding a disabled parking windshield identification card, the DRIVER MUST NOT lend the card to someone else. — lending a windshield card is out of scope per scope notes
- C30 (PARK-ACC-04): WHEN dealing with a disabled parking windshield identification card, the DRIVER MUST NOT make, sell, possess or display a counterfeit card or alter a card. — counterfeiting a windshield card is out of scope per scope notes
- C56 (PARK-STOP-01): WHEN an emergency vehicle approaches with a siren, bell or flashing red light, the DRIVER MUST yield by pulling to the right edge and stopping if traffic allows, or by slowing and leaving a clear path if unable to pull right, UNLESS the vehicle is in a roundabout circle where it must clear the circle first. — yielding to emergency vehicles is out of scope
- C57 (PARK-STOP-02): WHEN a work-zone flag person directs a stop, the DRIVER MUST stop in the current lane without veering right or left and remain there until directed forward. — stops required by traffic control (flag person) are out of scope
- C60 (PARK-STOP-05): WHEN stopped behind a truck on an upgrade, the DRIVER MUST leave space for the truck to drift back and keep to the left within the lane so the truck driver can see the vehicle. — traffic stops behind trucks are not parking
- C61 (PARK-STOP-06): WHEN stopping behind a motorcycle at an intersection, signal or crossing, the DRIVER MUST stop a safe distance behind the motorcycle. — stops at signals or crossings required by traffic control are out of scope
- C62 (PARK-STOP-07): WHEN involved in a crash causing injury or death, the DRIVER MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if not stopped at the scene, and remain until the information and assistance duties are fulfilled. — crash duties are out of scope
- C63 (PARK-STOP-08): WHEN involved in a crash resulting only in damage to a driven or attended vehicle, the DRIVER MUST stop immediately at or as close as possible to the scene without obstructing traffic more than necessary, return immediately if not stopped at the scene, and remain until the required information has been provided. — crash duties are out of scope
- C64 (PARK-STOP-09): WHEN a crash causing only damage to a driven or attended vehicle occurs on a main lane, ramp, shoulder, median or adjacent area AND every involved vehicle can be normally and safely driven, the DRIVER MUST move the vehicle as soon as possible to an available designated crash investigation site, a frontage-road location, the nearest suitable cross street or another suitable location. — crash duties are out of scope
- C65 (PARK-STOP-10): WHEN the vehicle collides with and damages an unattended vehicle, the DRIVER MUST stop immediately and either locate the operator or owner to give the driver's name and address or securely attach a visible written notice giving that information and the circumstances of the collision. — crash duties are out of scope
- C68 (PARK-STOP-13): WHEN released by the officer at the end of a traffic stop, the DRIVER SHOULD signal and return safely to the proper traffic lane. — conduct during a traffic stop is out of scope
- C69 (PARK-STOP-14): WHEN approached for a stop by an authorized emergency vehicle, the DRIVER MUST stop immediately. — stopping for emergency or police vehicles is out of scope
- C70 (PARK-STOP-15): WHEN the DRIVER feels the location is unsafe for an immediate police stop OR doubts the vehicle is a real police vehicle, the DRIVER MAY activate the HAZARD FLASHER and drive slowly and carefully below the posted limit to a nearby well-lighted, populated place to stop, and call 9-1-1 while stopping to verify the officer's identity. — conduct during a traffic stop is out of scope
- C71 (PARK-STOP-16): WHEN stopped at an unsafe location AND the officer directs the DRIVER to move to a safer location, the DRIVER MUST follow the officer's directions. — conduct during a traffic stop is out of scope

## Extra (no gold equivalent) (3)

- C43 (PARK-MAN-01): WHEN performing parallel parking during the driving exam, the DRIVER MAY use the vehicle's back-up camera.
- C44 (PARK-MAN-02): WHEN parallel parking or backing during the driving exam, the DRIVER MUST NOT use an automated vehicle parking function.
- C52 (PARK-MAN-10): WHEN parallel parking at the edge of a road without a curb, the DRIVER MUST NOT park more than 18 inches from the edge of the road.

## Covered gold rules (45)

- PARK-GEN-01 ← C34
- PARK-GEN-02 ← C33
- PARK-GEN-03 ← C32
- PARK-GEN-04 ← C36
- PARK-GEN-05 ← C45, C46
- PARK-NPSS-08 ← C12
- PARK-NPSS-09 ← C3
- PARK-NPS-01 ← C13
- PARK-NPS-02 ← C14
- PARK-NPS-03 ← C15
- PARK-NPS-04 ← C16
- PARK-NPS-05 ← C17
- PARK-NPS-06 ← C18
- PARK-NP-01 ← C19
- PARK-NP-02 ← C18
- PARK-HWY-01 ← C22
- PARK-HWY-02 ← C23
- PARK-HWY-03 ← C23
- PARK-HWY-04 ← C24
- PARK-HWY-05 ← C24
- PARK-DIS-01 ← C27
- PARK-DIS-02 ← C27
- PARK-DIS-04 ← C29
- PARK-DIS-05 ← C31
- PARK-PAR-01 ← C47
- PARK-PAR-02 ← C47
- PARK-PAR-03 ← C48
- PARK-PAR-04 ← C50
- PARK-PAR-05 ← C49
- PARK-PAR-07 ← C53
- PARK-PAR-08 ← C51
- PARK-HILL-01 ← C35
- PARK-HILL-02 ← C37
- PARK-HILL-03 ← C38
- PARK-LEAVE-01 ← C54
- PARK-LEAVE-02 ← C55
- PARK-LEAVE-03 ← C54
- PARK-ENF-01 ← C66
- PARK-ENF-02 ← C67
- PARK-BRK-01 ← C58
- PARK-BRK-02 ← C59
- PARK-CO-01 ← C40
- PARK-CO-02 ← C41
- PARK-CO-03 ← C42
- PARK-BIKE-01 ← C25

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| PARALLEL PARK | PARALLEL PARKING |
| HAZARD FLASHER | (no gold equivalent) |
