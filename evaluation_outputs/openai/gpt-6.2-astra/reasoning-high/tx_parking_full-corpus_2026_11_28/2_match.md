# Semantic match: tx_parking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 49 covered, 9 partial, 1 missing |
| Extracted rules (73) | 57 match, 0 conflict, 0 duplicate, 13 out of scope, 3 extra |

## Partial gold rules (9)

- **PARK-NPSS-01** (strength; strength): C4 says "SHOULD NOT PARK, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-STOP-02): WHEN on the roadway side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT PARK, stop, or let the vehicle STAND idling.
- **PARK-NPSS-02** (strength; strength): C5 and C6 say "SHOULD NOT PARK, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-STOP-03): WHEN on a sidewalk, the DRIVER SHOULD NOT PARK, stop, or let the vehicle STAND idling, UNLESS the vehicle is a bicycle that does not impede the normal and reasonable movement of PEDESTRIAN or other sidewalk traffic.
  - C6 (PARK-STOP-04): WHEN on a crosswalk, the DRIVER SHOULD NOT PARK, stop, or let the vehicle STAND idling.
- **PARK-NPSS-03** (strength; strength): C7 says "SHOULD NOT PARK, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PARK-STOP-05): WHEN within an intersection, the DRIVER SHOULD NOT PARK, stop, or let the vehicle STAND idling.
- **PARK-NPSS-04** (strength; strength): C8 says "SHOULD NOT PARK, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-STOP-06): WHEN between a safety zone and the adjacent curb OR within 30 feet of the point on the curb immediately opposite the end of a safety zone, the DRIVER SHOULD NOT PARK, stop, or let the vehicle STAND idling.
- **PARK-NPSS-05** (strength; strength): C9 says "SHOULD NOT PARK, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C9 (PARK-STOP-07): WHEN alongside or opposite a street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER SHOULD NOT PARK, stop, or let the vehicle STAND idling.
- **PARK-NPSS-06** (strength; strength): C10 says "SHOULD NOT PARK, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C10 (PARK-STOP-08): WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT PARK, stop, or let the vehicle STAND idling.
- **PARK-NPSS-10** (action; faithfulness): C13 says "MUST NOT stop or PARK on the tracks"; gold says "MUST NOT drive, STOP or PARK".
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C13 (PARK-STOP-11): WHEN on light-rail tracks, the DRIVER MUST NOT stop or PARK on the tracks.
- **PARK-NP-03** (action; faithfulness): C20 says "MUST NOT PARK on that street"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C20 (PARK-LOC-01): WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT PARK on that street.
- **PARK-DIS-03** (condition; granularity): C28 limits the card exception to "transporting the person" only for the space; gold bans any card use "UNLESS ... transporting the disabled person".
  - gold: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
  - C28 (PARK-ACC-01): WHEN a parking space is designated for disabled parking, the DRIVER MUST NOT PARK, stop, or let the vehicle STAND in the space, UNLESS the vehicle has a disabled license plate OR the vehicle has a PARKING CARD and is transporting the person to whom the card was issued.
  - C32 (PARK-ACC-05): WHEN a municipality requires visible disabled parking credentials for stopping or standing in a disabled parking space, the DRIVER MUST NOT stop or let the vehicle STAND in the space, UNLESS a PARKING CARD is visible and the vehicle is transporting its holder OR the vehicle has a disabled license plate.

## Conflicting extracted rules (0)


## Missing gold rules (1)

- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.

## Duplicates (0)

None.

## Out of scope (13)

- C29 (PARK-ACC-02): WHEN issued a PARKING CARD, the DRIVER MUST NOT lend the card to another person. — lending a windshield card is out of scope per scope notes
- C31 (PARK-ACC-04): WHEN dealing with a PARKING CARD, the DRIVER MUST NOT make, sell, possess or display a counterfeit card, or alter a card. — counterfeiting a windshield card is out of scope per scope notes
- C36 (PARK-SIG-03): WHEN using a hand signal to indicate a stop, the DRIVER MUST extend the left hand and arm well out of the window with the forearm pointing down. — hand-and-arm signal, a human-only action
- C49 (PARK-SEC-05): WHEN getting into or out of a car at the roadside AND it is possible to use the curb side, the PEDESTRIAN MUST get in or out on the curb side. — people getting in and out of a car, out of scope per scope notes
- C62 (PARK-PULL-01): WHEN yielding to an approaching emergency vehicle sounding a siren or bell or displaying a flashing red light AND traffic allows a pull-over to the right, the DRIVER MUST pull to the right edge of the road and stop, UNLESS the vehicle is inside a roundabout circle. — stopping for emergency vehicles is out of scope per scope notes
- C63 (PARK-PULL-02): WHEN a cell phone call must be made by the DRIVER, the DRIVER MUST pull safely off the road to make the call. — phone use is out of scope per scope notes
- C65 (PARK-PULL-04): WHEN yielding to an emergency vehicle on a roundabout approach or exit, the DRIVER MUST pull over for the emergency vehicle. — yielding to emergency vehicles is out of scope
- C66 (PARK-PULL-05): WHEN inside a roundabout circle with an emergency vehicle approaching, the DRIVER MUST clear the circle without stopping for the emergency vehicle and then pull over. — yielding to emergency vehicles is out of scope
- C69 (PARK-PULL-08): WHEN stopped by law enforcement at night, the DRIVER SHOULD turn on the interior dome light. — conduct during a traffic stop is out of scope
- C70 (PARK-PULL-09): WHEN released by the officer at the conclusion of a traffic stop, the DRIVER SHOULD give the appropriate signals and safely return to the proper traffic lane. — conduct during a traffic stop is out of scope
- C71 (PARK-PULL-10): WHEN an authorized emergency vehicle approaches to stop the DRIVER, the DRIVER MUST stop immediately. — stopping for emergency or police vehicles is out of scope
- C72 (PARK-PULL-11): WHEN being signaled to stop by police AND the immediate location feels unsafe or the DRIVER doubts the vehicle is a real police vehicle, the DRIVER MAY turn on the hazard lights and drive slowly and carefully below the posted speed limit to a nearby well-lighted, populated place to stop. — conduct during a traffic stop is out of scope
- C73 (PARK-PULL-12): WHEN stopped in an unsafe location AND the officer directs the DRIVER to move to a safer location, the DRIVER MUST follow the officer’s direction to move. — conduct during a traffic stop is out of scope

## Extra (no gold equivalent) (3)

- C1 (PARK-TEST-01): WHEN performing PARALLEL PARKING during the driving exam, the DRIVER MAY use the vehicle’s back-up camera.
- C2 (PARK-TEST-02): WHEN performing PARALLEL PARKING or the backing maneuver during the driving exam, the DRIVER MUST NOT use an automated vehicle parking function.
- C37 (PARK-SIG-04): WHEN signaling a stop, the DRIVER MUST pump the brakes a few times to attract attention.

## Covered gold rules (49)

- PARK-GEN-01 ← C47
- PARK-GEN-02 ← C45
- PARK-GEN-03 ← C46
- PARK-GEN-04 ← C48
- PARK-GEN-05 ← C34, C35
- PARK-NPSS-07 ← C3, C11
- PARK-NPSS-08 ← C12
- PARK-NPSS-09 ← C23
- PARK-NPS-01 ← C14
- PARK-NPS-02 ← C15
- PARK-NPS-03 ← C16
- PARK-NPS-04 ← C17
- PARK-NPS-05 ← C18
- PARK-NPS-06 ← C19
- PARK-NP-01 ← C22
- PARK-NP-02 ← C19
- PARK-NP-04 ← C21
- PARK-HWY-01 ← C24
- PARK-HWY-02 ← C25
- PARK-HWY-03 ← C25
- PARK-HWY-04 ← C26
- PARK-HWY-05 ← C27
- PARK-DIS-01 ← C28
- PARK-DIS-02 ← C32
- PARK-DIS-04 ← C30
- PARK-DIS-05 ← C33
- PARK-PAR-01 ← C38
- PARK-PAR-02 ← C38
- PARK-PAR-03 ← C39
- PARK-PAR-04 ← C41
- PARK-PAR-05 ← C40
- PARK-PAR-06 ← C42
- PARK-PAR-07 ← C44
- PARK-PAR-08 ← C43
- PARK-HILL-01 ← C53
- PARK-HILL-02 ← C54
- PARK-HILL-03 ← C55
- PARK-HILL-04 ← C56
- PARK-LEAVE-01 ← C58
- PARK-LEAVE-02 ← C59
- PARK-LEAVE-03 ← C57
- PARK-ENF-01 ← C67
- PARK-ENF-02 ← C68
- PARK-BRK-01 ← C64
- PARK-CO-01 ← C50
- PARK-CO-02 ← C51
- PARK-CO-03 ← C52
- PARK-BIKE-01 ← C60
- PARK-BIKE-02 ← C61

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PARK | PARK |
| STAND | STAND |
| HIGHWAY | HIGHWAY |
| PEDESTRIAN | (no gold equivalent) |
| PARALLEL PARKING | PARALLEL PARKING |
| PARKING CARD | (no gold equivalent) |
| REMOTE START | (no gold equivalent) |
