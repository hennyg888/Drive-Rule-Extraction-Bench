# Semantic match: ca_parking_v2_change_b

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/ca_parking/v2_change_b.json` |
| Extractor | mutation / v2_change_b |
| Handbook · topic · modality | ca · parking · mutant |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 57 covered, 4 partial, 3 missing |
| Extracted rules (64) | 61 match, 3 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (4)

- **PARK-PAR-06** (strength; strength): C5 says "SHOULD turn off the vehicle and set the parking brake"; gold says "MUST turn off the vehicle".
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C5 (PARK-PAR-06): WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER SHOULD turn off the vehicle and set the parking brake.
- **PARK-HILL-03** (strength; strength): C2 says "SHOULD turn the front wheels into the curb"; gold says "MUST turn the front wheels".
  - gold: WHEN parking headed downhill, the DRIVER MUST turn the front wheels into the curb or right toward the side of the road.
  - C2 (PARK-HILL-03): WHEN parking headed downhill, the DRIVER SHOULD turn the front wheels into the curb or right toward the side of the road.
- **PARK-CURB-04** (actor; scope): C39 applies to any "DRIVER"; gold limits it to "the DRIVER of a noncommercial vehicle".
  - gold: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
  - C39 (PARK-CURB-04): WHEN stopped at a yellow painted curb, the DRIVER MUST usually stay with the vehicle.
- **PARK-EMER-10** (strength; strength): C13 says "SHOULD turn on the right turn signal, move completely onto the right shoulder"; gold says "MUST".
  - gold: WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.
  - C13 (PARK-EMER-10): WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER SHOULD turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.

## Conflicting extracted rules (3)

- **C19 (PARK-EMER-01): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST NOT turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.** (action; faithfulness): C19 says "MUST NOT turn on the emergency flashers"; gold says "MUST turn on the emergency flashers".
  - gold PARK-EMER-01: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
- **C31 (PARK-EMER-15): WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST NOT return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.** (action; faithfulness): C31 says "MUST NOT return to the vehicle"; gold says "MUST return to the vehicle as soon as the DRIVER can".
  - gold PARK-EMER-15: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
- **C44 (PARK-EMER-02): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST NOT pull off the road away from all traffic if possible.** (action; faithfulness): C44 says "MUST NOT pull off the road away from all traffic"; gold says "MUST pull off the road".
  - gold PARK-EMER-02: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST pull off the road away from all traffic if possible.

## Missing gold rules (3)

- PARK-EMER-01: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
- PARK-EMER-02: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST pull off the road away from all traffic if possible.
- PARK-EMER-15: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (57)

- PARK-GEN-01 ← C42
- PARK-GEN-02 ← C16
- PARK-GEN-03 ← C29
- PARK-GEN-04 ← C48
- PARK-GEN-05 ← C9
- PARK-GEN-06 ← C12
- PARK-GEN-07 ← C64
- PARK-GEN-08 ← C6
- PARK-PAR-01 ← C55
- PARK-PAR-02 ← C10
- PARK-PAR-03 ← C18
- PARK-PAR-04 ← C58
- PARK-PAR-05 ← C46
- PARK-PAR-07 ← C50
- PARK-HILL-01 ← C34
- PARK-HILL-02 ← C14
- PARK-HILL-04 ← C3
- PARK-HILL-05 ← C7
- PARK-HILL-06 ← C57
- PARK-CURB-01 ← C32
- PARK-CURB-02 ← C24
- PARK-CURB-03 ← C30
- PARK-CURB-05 ← C52
- PARK-CURB-06 ← C28
- PARK-CURB-07 ← C15
- PARK-PROH-01 ← C47
- PARK-PROH-02 ← C27
- PARK-PROH-03 ← C17
- PARK-PROH-04 ← C33
- PARK-PROH-05 ← C54
- PARK-PROH-06 ← C37
- PARK-PROH-07 ← C49
- PARK-PROH-08 ← C51
- PARK-PROH-09 ← C60
- PARK-PROH-10 ← C63
- PARK-PROH-11 ← C43
- PARK-PROH-12 ← C26
- PARK-PROH-13 ← C61
- PARK-PROH-14 ← C36
- PARK-NOSTP-01 ← C53
- PARK-NOSTP-02 ← C56
- PARK-NOSTP-03 ← C20
- PARK-NOSTP-04 ← C35
- PARK-NOSTP-05 ← C21
- PARK-NOSTP-06 ← C40
- PARK-EMER-03 ← C38
- PARK-EMER-04 ← C11
- PARK-EMER-05 ← C25
- PARK-EMER-06 ← C22
- PARK-EMER-07 ← C45
- PARK-EMER-08 ← C41
- PARK-EMER-09 ← C4
- PARK-EMER-11 ← C8
- PARK-EMER-12 ← C62
- PARK-EMER-13 ← C1
- PARK-EMER-14 ← C59
- PARK-EMER-16 ← C23

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARK |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
