# Semantic match: ca_parking_v1_change_a

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/ca_parking/v1_change_a.json` |
| Extractor | mutation / v1_change_a |
| Handbook · topic · modality | ca · parking · mutant |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 52 covered, 9 partial, 3 missing |
| Extracted rules (64) | 61 match, 0 conflict, 1 duplicate, 1 out of scope, 1 extra |

## Partial gold rules (9)

- **PARK-GEN-06** (condition; conditions and exceptions): C54 applies whenever "the vehicle is parked"; gold requires also "the DRIVER is about to open the door or exit".
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
  - C54 (PARK-GEN-06): WHEN the vehicle is parked, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
- **PARK-PAR-05** (condition; conditions and exceptions): C53 applies whenever "the rear wheel is within 18 inches of the curb"; gold limits it to "backing into a space to PARALLEL PARK".
  - gold: WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.
  - C53 (PARK-PAR-05): WHEN the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.
- **PARK-HILL-01** (condition; conditions and exceptions): C47 adds "AND the road surface is wet"; gold applies to any "parking on a hill".
  - gold: WHEN parking on a hill, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for a manual transmission.
  - C47 (PARK-HILL-01): WHEN parking on a hill AND the road surface is wet, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for a manual transmission.
- **PARK-CURB-04** (condition; conditions and exceptions): C50 adds "AND it is raining"; gold applies whenever "stopped at a yellow painted curb".
  - gold: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
  - C50 (PARK-CURB-04): WHEN stopped at a yellow painted curb AND it is raining, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
- **PARK-CURB-05** (exception; conditions and exceptions): C57 has no exception; gold adds "UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only".
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.
  - C57 (PARK-CURB-05): WHEN at a red painted curb, the DRIVER MUST NOT stop.
- **PARK-PROH-13** (exception; conditions and exceptions): C32 has no exception; gold adds "UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted".
  - gold: WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle, UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.
  - C32 (PARK-PROH-13): WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle.
- **PARK-NOSTP-05** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS it is absolutely necessary".
  - gold: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
  - C2 (PARK-NOSTP-05): WHEN entering a highway, the DRIVER MUST NOT stop.
- **PARK-EMER-03** (condition; conditions and exceptions): C25 omits gold's condition "AND the DRIVER cannot get completely off the road".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble AND the DRIVER cannot get completely off the road, the DRIVER MUST stop where people can see the DRIVER and the vehicle from behind.
  - C25 (PARK-EMER-03): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST stop where people can see the DRIVER and the vehicle from behind.
- **PARK-EMER-06** (condition; conditions and exceptions): C35 adds "AND fog reduces visibility"; gold applies whenever "the DRIVER needs to stop on a freeway".
  - gold: WHEN the DRIVER needs to stop on a freeway, the DRIVER MUST park completely off the pavement.
  - C35 (PARK-EMER-06): WHEN the DRIVER needs to stop on a freeway AND fog reduces visibility, the DRIVER MUST park completely off the pavement.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PARK-GEN-02: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
- PARK-CURB-03: WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted.
- PARK-EMER-14: WHEN driving in high winds, the DRIVER SHOULD pull over and wait for the storm to pass when it is safer to do so.

## Duplicates (1)

- C64 (INJECT:mto:PARK-DOOR-04): WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible. — repeats C29, exiting away from traffic on a freeway breakdown

## Out of scope (1)

- C12 (INJECT:tx:PARK-HWY-04): WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim. — about parking lights, which the scope notes put out of scope

## Extra (no gold equivalent) (1)

- C19 (INJECT:tx:PARK-PAR-08): WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.

## Covered gold rules (52)

- PARK-GEN-01 ← C46
- PARK-GEN-03 ← C43
- PARK-GEN-04 ← C61
- PARK-GEN-05 ← C21
- PARK-GEN-07 ← C49
- PARK-GEN-08 ← C62
- PARK-PAR-01 ← C44
- PARK-PAR-02 ← C55
- PARK-PAR-03 ← C28
- PARK-PAR-04 ← C16
- PARK-PAR-06 ← C15
- PARK-PAR-07 ← C26
- PARK-HILL-02 ← C52
- PARK-HILL-03 ← C5
- PARK-HILL-04 ← C17
- PARK-HILL-05 ← C40
- PARK-HILL-06 ← C42
- PARK-CURB-01 ← C10
- PARK-CURB-02 ← C51
- PARK-CURB-06 ← C22
- PARK-CURB-07 ← C38
- PARK-PROH-01 ← C14
- PARK-PROH-02 ← C48
- PARK-PROH-03 ← C4
- PARK-PROH-04 ← C1
- PARK-PROH-05 ← C37
- PARK-PROH-06 ← C18
- PARK-PROH-07 ← C59
- PARK-PROH-08 ← C8
- PARK-PROH-09 ← C23
- PARK-PROH-10 ← C6
- PARK-PROH-11 ← C9
- PARK-PROH-12 ← C39
- PARK-PROH-14 ← C45
- PARK-NOSTP-01 ← C13
- PARK-NOSTP-02 ← C36
- PARK-NOSTP-03 ← C34
- PARK-NOSTP-04 ← C58
- PARK-NOSTP-06 ← C3
- PARK-EMER-01 ← C30
- PARK-EMER-02 ← C63
- PARK-EMER-04 ← C27
- PARK-EMER-05 ← C20
- PARK-EMER-07 ← C60
- PARK-EMER-08 ← C29
- PARK-EMER-09 ← C7
- PARK-EMER-10 ← C41
- PARK-EMER-11 ← C11
- PARK-EMER-12 ← C24
- PARK-EMER-13 ← C31
- PARK-EMER-15 ← C56
- PARK-EMER-16 ← C33

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARK |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
| HIGHWAY | (no gold equivalent) |
| PARALLEL PARKING | PARALLEL PARK |
| PARK | (no gold equivalent) |
