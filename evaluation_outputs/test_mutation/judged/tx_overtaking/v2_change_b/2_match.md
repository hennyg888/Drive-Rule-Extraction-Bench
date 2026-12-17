# Semantic match: tx_overtaking_v2_change_b

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/tx_overtaking/v2_change_b.json` |
| Extractor | mutation / v2_change_b |
| Handbook · topic · modality | tx · overtaking · mutant |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 48 covered, 7 partial, 3 missing |
| Extracted rules (58) | 55 match, 3 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (7)

- **PASS-GEN-03** (strength; strength): C25 says "SHOULD give the proper signal"; gold says "MUST give the proper signal".
  - gold: WHEN changing lanes to pass, the PASSER MUST give the proper signal before changing lanes.
  - C25 (PASS-GEN-03): WHEN changing lanes to pass, the PASSER SHOULD give the proper signal before changing lanes.
- **PASS-SIDE-01** (strength; strength): C15 says "MAY pass on the right"; gold says "MAY ONLY pass on the right", forbidding it otherwise.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C15 (PASS-SIDE-01): WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY pass on the right in a traffic lane.
- **PASS-SIDE-02** (strength; strength): C3 says "MAY pass on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C3 (PASS-SIDE-02): WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY pass on a paved shoulder.
- **PASS-USER-03** (strength; strength): C9 says "SHOULD proceed with caution"; gold says "MUST proceed with caution".
  - gold: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
  - C9 (PASS-USER-03): WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER SHOULD proceed with caution and, if possible, change lanes before safely passing the vehicle.
- **PASS-BEING-02** (strength; strength): C38 says "SHOULD stay in the DRIVER's lane"; gold says "MUST stay in the DRIVER's lane".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST stay in the DRIVER's lane.
  - C38 (PASS-BEING-02): WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER SHOULD stay in the DRIVER's lane.
- **PASS-BEING-07** (actor; scope): C48 applies to any "DRIVER"; gold applies to "the DRIVER of a TRUCK".
  - gold: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
  - C48 (PASS-BEING-07): WHEN being passed by another vehicle, the DRIVER SHOULD stay to the side of the lane farther from the passing vehicle.
- **PASS-BEING-10** (actor; scope): C55 applies to any "DRIVER"; gold applies to "the DRIVER of a TRUCK".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C55 (PASS-BEING-10): WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER SHOULD signal.

## Conflicting extracted rules (3)

- **C7 (PASS-PROC-01): WHEN preparing to pass on a two-lane road, the PASSER MUST NOT keep enough distance from the car in front to see ahead clearly.** (action; faithfulness): C7 says "MUST NOT keep enough distance"; gold says "MUST keep enough distance from the car in front".
  - gold PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- **C27 (PASS-BEING-03): WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST NOT safely move as far to the right as possible.** (action; faithfulness): C27 says "MUST NOT safely move as far to the right"; gold says "MUST safely move as far to the right as possible".
  - gold PASS-BEING-03: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
- **C45 (PASS-USER-09): WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST NOT either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.** (action; faithfulness): C45 says "MUST NOT either slow down and exit, or stay behind"; gold says "MUST either slow down and exit, or stay behind".
  - gold PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.

## Missing gold rules (3)

- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
- PASS-BEING-03: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (48)

- PASS-GEN-01 ← C43
- PASS-GEN-02 ← C12
- PASS-GEN-04 ← C49
- PASS-GEN-05 ← C37
- PASS-GEN-06 ← C47
- PASS-GEN-07 ← C42
- PASS-GEN-08 ← C52
- PASS-GEN-09 ← C29
- PASS-PROC-02 ← C35
- PASS-PROC-03 ← C22
- PASS-PROC-04 ← C1
- PASS-PROC-05 ← C6
- PASS-PROC-06 ← C30
- PASS-PROC-07 ← C51
- PASS-LOC-01 ← C50
- PASS-LOC-02 ← C5
- PASS-LOC-03 ← C53
- PASS-LOC-04 ← C10
- PASS-LOC-05 ← C13
- PASS-MARK-01 ← C31
- PASS-MARK-02 ← C24
- PASS-MARK-03 ← C18
- PASS-SIGN-01 ← C8
- PASS-SIGN-02 ← C34
- PASS-SIGN-03 ← C28
- PASS-SIGN-04 ← C2
- PASS-SIDE-03 ← C41
- PASS-USER-01 ← C46
- PASS-USER-02 ← C58
- PASS-USER-04 ← C56
- PASS-USER-05 ← C33
- PASS-USER-06 ← C32
- PASS-USER-07 ← C21
- PASS-USER-08 ← C19
- PASS-USER-10 ← C40
- PASS-USER-11 ← C11
- PASS-USER-12 ← C4
- PASS-USER-13 ← C57
- PASS-USER-14 ← C16
- PASS-USER-15 ← C17
- PASS-USER-16 ← C26
- PASS-USER-17 ← C54
- PASS-BEING-01 ← C39
- PASS-BEING-04 ← C36
- PASS-BEING-05 ← C20
- PASS-BEING-06 ← C23
- PASS-BEING-08 ← C14
- PASS-BEING-09 ← C44

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| NO-PASSING ZONE | NO-PASSING ZONE |
| BROKEN LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| DOUBLE YELLOW LINE | DOUBLE YELLOW LINE |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT-TURN LANE | CENTER LEFT-TURN LANE |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| HIGHWAY | HIGHWAY |
| CYCLIST | CYCLIST |
| MOTORCYCLE | MOTORCYCLE |
| TRUCK | TRUCK |
| FREEWAY | FREEWAY |
| SERVICE VEHICLE | SERVICE VEHICLE |
