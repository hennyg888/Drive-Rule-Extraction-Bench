# Semantic match: tx_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 45 covered, 10 partial, 4 missing |
| Extracted rules (61) | 49 match, 0 conflict, 0 duplicate, 9 out of scope, 3 extra |

## Partial gold rules (10)

- **PARK-NPSS-01** (strength; strength): C5 says "SHOULD NOT park, stop or let the vehicle stand"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-LOC-05): WHEN on the road side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT park, stop or let the vehicle stand idling.
- **PARK-NPSS-02** (strength; strength): C6 says "SHOULD NOT park, stop" on sidewalk or crosswalk; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-LOC-06): WHEN on a sidewalk or crosswalk, the DRIVER SHOULD NOT park, stop or let the vehicle stand idling, UNLESS the vehicle is a bicycle on a sidewalk and does not impede the normal and reasonable movement of PEDESTRIAN or other sidewalk traffic.
- **PARK-NPSS-03** (strength; strength): C7 says "SHOULD NOT park, stop" within an intersection; gold says "MUST NOT".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PARK-LOC-07): WHEN within an intersection, the DRIVER SHOULD NOT park, stop or let the vehicle stand idling.
- **PARK-NPSS-04** (strength; strength): C8 says "SHOULD NOT park, stop" near a safety zone; gold says "MUST NOT".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-LOC-08): WHEN between a safety zone and the adjacent curb OR within 30 feet of the point on the curb immediately opposite the end of a safety zone, the DRIVER SHOULD NOT park, stop or let the vehicle stand idling.
- **PARK-NPSS-05** (strength; strength): C9 says "SHOULD NOT park, stop" alongside excavations; gold says "MUST NOT".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C9 (PARK-LOC-09): WHEN alongside or opposite a street excavation or obstruction AND the maneuver would obstruct traffic, the DRIVER SHOULD NOT park, stop or let the vehicle stand idling.
- **PARK-NPSS-06** (strength; strength): C10 says "SHOULD NOT park, stop" on bridges or tunnels; gold says "MUST NOT".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C10 (PARK-LOC-10): WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT park, stop or let the vehicle stand idling.
- **PARK-NPSS-09** (strength; strength): C4 says "SHOULD NOT use the shoulder"; gold says "MUST NOT STOP on that shoulder".
  - gold: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
  - C4 (PARK-LOC-04): WHEN a sign designates the shoulder for emergency stops, the DRIVER SHOULD NOT use the shoulder, UNLESS required to stop because of mechanical breakdown, tire trouble, lack of fuel or another emergency.
- **PARK-NPSS-10** (action; faithfulness): C23 says "MUST NOT stop or park"; gold says "MUST NOT drive, STOP or PARK" on light rail tracks.
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C23 (PARK-LOC-23): WHEN on light-rail tracks, the DRIVER MUST NOT stop or park the vehicle.
- **PARK-NP-03** (action; faithfulness): C2 says only "MUST NOT park on that street"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C2 (PARK-LOC-02): WHEN on the street where a fire truck has answered an alarm, the DRIVER MUST NOT park on that street.
- **PARK-NP-04** (condition; conditions and exceptions): C3 limits the ban to "choosing a parking location at an emergency scene"; gold applies "WHEN about to PARK" anywhere.
  - gold: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
  - C3 (PARK-LOC-03): WHEN choosing a parking location at an emergency scene, the DRIVER MUST NOT park where the vehicle interferes with an ambulance arriving at or leaving the scene.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.

## Duplicates (0)

None.

## Out of scope (9)

- C26 (PARK-ACC-02): WHEN in possession of a DISABLED PARKING CARD, the CARD HOLDER MUST NOT lend it to another person. — lending a windshield card is out of scope per scope notes
- C28 (PARK-ACC-04): WHEN handling a DISABLED PARKING CARD or its imitation, the DRIVER MUST NOT make, sell, possess or display a counterfeit card or alter a DISABLED PARKING CARD. — counterfeiting a windshield card is out of scope per scope notes
- C53 (PARK-SPEC-02): WHEN inside a roundabout circle and yielding to an emergency vehicle, the DRIVER MUST clear the circle before stopping and then pull over on the exit. — yielding to emergency vehicles is out of scope per scope notes
- C54 (PARK-SPEC-03): WHEN involved in a crash resulting in injury or death, the DRIVER MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if not stopped at the scene and remain until the identification and assistance duties are fulfilled. — crash duties are out of scope per scope notes
- C55 (PARK-SPEC-04): WHEN involved in a crash resulting only in damage to a driven or attended vehicle, the DRIVER MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if not stopped at the scene and remain until the identification duties are fulfilled. — crash duties are out of scope per scope notes
- C56 (PARK-SPEC-05): WHEN a crash damages only a driven or attended vehicle AND occurs on a main lane, ramp, shoulder, median or adjacent area AND every involved vehicle can be normally and safely driven, the DRIVER MUST move the vehicle as soon as possible to a designated crash investigation site if available, a frontage-road location, the nearest suitable cross street or another suitable location. — crash duties are out of scope per scope notes
- C57 (PARK-SPEC-06): WHEN colliding with and damaging an unattended vehicle, the DRIVER MUST stop immediately and either locate its operator or owner and give the DRIVER's name and address or securely attach a visible written notice giving that name, address and the circumstances of the collision. — crash duties are out of scope per scope notes
- C60 (PARK-SPEC-09): WHEN parked for a law-enforcement stop at night, the DRIVER SHOULD turn on the interior dome light. — conduct during a traffic stop is out of scope per scope notes
- C61 (PARK-SPEC-10): WHEN stopped in an unsafe location AND an officer directs the DRIVER to move to a safer location, the DRIVER MUST move as directed. — conduct during a traffic stop is out of scope per scope notes

## Extra (no gold equivalent) (3)

- C39 (PARK-MAN-01): WHEN performing PARALLEL PARKING during the driving exam, the DRIVER MAY use the vehicle's backup camera.
- C40 (PARK-MAN-02): WHEN performing PARALLEL PARKING or the backing exercise during the driving exam, the DRIVER MUST NOT use an automated vehicle parking function.
- C42 (PARK-MAN-04): WHEN signaling a stop, the DRIVER MUST pump the brakes a few times to attract attention.

## Covered gold rules (45)

- PARK-GEN-01 ← C33
- PARK-GEN-02 ← C32
- PARK-GEN-03 ← C31
- PARK-GEN-04 ← C35
- PARK-GEN-05 ← C41
- PARK-NPSS-07 ← C1
- PARK-NPSS-08 ← C11
- PARK-NPS-01 ← C12
- PARK-NPS-02 ← C13
- PARK-NPS-03 ← C14
- PARK-NPS-04 ← C15
- PARK-NPS-05 ← C16
- PARK-NPS-06 ← C17
- PARK-NP-01 ← C18
- PARK-NP-02 ← C17
- PARK-HWY-01 ← C19
- PARK-HWY-02 ← C20
- PARK-HWY-03 ← C20
- PARK-HWY-04 ← C21
- PARK-HWY-05 ← C21
- PARK-DIS-01 ← C25
- PARK-DIS-02 ← C29
- PARK-DIS-03 ← C25
- PARK-DIS-04 ← C27
- PARK-DIS-05 ← C30
- PARK-PAR-01 ← C43
- PARK-PAR-02 ← C43
- PARK-PAR-03 ← C44
- PARK-PAR-04 ← C46
- PARK-PAR-05 ← C45
- PARK-PAR-06 ← C47
- PARK-PAR-07 ← C49
- PARK-PAR-08 ← C48
- PARK-HILL-01 ← C34
- PARK-LEAVE-01 ← C50
- PARK-LEAVE-02 ← C51
- PARK-LEAVE-03 ← C50
- PARK-ENF-01 ← C58
- PARK-ENF-02 ← C59
- PARK-BRK-01 ← C52
- PARK-CO-01 ← C36
- PARK-CO-02 ← C37
- PARK-CO-03 ← C38
- PARK-BIKE-01 ← C22
- PARK-BIKE-02 ← C24

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| HIGHWAY | HIGHWAY |
| PARALLEL PARKING | PARALLEL PARKING |
| DISABLED PARKING CARD | (no gold equivalent) |
| CARD HOLDER | (no gold equivalent) |
| PEDESTRIAN | (no gold equivalent) |
