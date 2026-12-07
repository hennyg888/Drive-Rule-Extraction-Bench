# Semantic match: tx_parking_full-corpus_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_parking_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 53 covered, 3 partial, 3 missing |
| Extracted rules (56) | 55 match, 0 conflict, 1 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (3)

- **PARK-NPSS-10** (action; faithfulness): C12 says "MUST NOT PARK, STOP or STAND" on light rail tracks; gold also forbids to "drive" on the tracks.
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C12 (PARK-NPSS-07): WHEN on any railroad or light rail track, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.
- **PARK-NP-04** (condition; conditions and exceptions): C24 limits the ban to "WHEN near the scene of an emergency"; gold applies "WHEN about to PARK" anywhere.
  - gold: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
  - C24 (PARK-NP-04): WHEN near the scene of an emergency, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene.
- **PARK-BIKE-01** (strength; strength): C56 says "MAY ONLY stop, stand or park" on a sidewalk; gold says "MAY STOP, STAND or PARK", a plain permission.
  - gold: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
  - C56 (PARK-BIKE-01): WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY ONLY stop, stand or park the bicycle on a sidewalk.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (1)

- C1 (PARK-GEN-01): WHEN leaving the vehicle, the DRIVER MUST turn the motor off, set the parking brake and remove the key. — restates the brake, engine and key duties already matched by C3 and C4

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (53)

- PARK-GEN-01 ← C2
- PARK-GEN-02 ← C3
- PARK-GEN-03 ← C4
- PARK-GEN-04 ← C5
- PARK-NPSS-01 ← C6
- PARK-NPSS-02 ← C7
- PARK-NPSS-03 ← C8
- PARK-NPSS-04 ← C9
- PARK-NPSS-05 ← C10
- PARK-NPSS-06 ← C11
- PARK-NPSS-07 ← C12
- PARK-NPSS-08 ← C13
- PARK-NPSS-09 ← C14
- PARK-NPS-01 ← C15
- PARK-NPS-02 ← C16
- PARK-NPS-03 ← C17
- PARK-NPS-04 ← C18
- PARK-NPS-05 ← C19
- PARK-NPS-06 ← C20
- PARK-NP-01 ← C21
- PARK-NP-02 ← C22
- PARK-NP-03 ← C23
- PARK-HWY-01 ← C25
- PARK-HWY-02 ← C26
- PARK-HWY-03 ← C27
- PARK-HWY-04 ← C28
- PARK-HWY-05 ← C29
- PARK-DIS-01 ← C30
- PARK-DIS-02 ← C31
- PARK-DIS-03 ← C32
- PARK-DIS-04 ← C33
- PARK-DIS-05 ← C34
- PARK-PAR-01 ← C35
- PARK-PAR-02 ← C36
- PARK-PAR-03 ← C37
- PARK-PAR-04 ← C38
- PARK-PAR-05 ← C39
- PARK-PAR-06 ← C40
- PARK-PAR-07 ← C41
- PARK-HILL-01 ← C42
- PARK-HILL-02 ← C43
- PARK-HILL-03 ← C44
- PARK-HILL-04 ← C45
- PARK-LEAVE-01 ← C46
- PARK-LEAVE-02 ← C47
- PARK-LEAVE-03 ← C48
- PARK-ENF-01 ← C49
- PARK-ENF-02 ← C50
- PARK-BRK-01 ← C51
- PARK-BRK-02 ← C52
- PARK-CO-01 ← C53
- PARK-CO-02 ← C54
- PARK-CO-03 ← C55

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | PARK |
| STAND | STAND |
| STOP | STOP |
| HIGHWAY | HIGHWAY |
| CROSSWALK | CROSSWALK |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| PARALLEL PARKING | PARALLEL PARKING |
| CYCLIST | CYCLIST |
