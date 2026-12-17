# Semantic match: tx_overtaking_v1_change_a

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/tx_overtaking/v1_change_a.json` |
| Extractor | mutation / v1_change_a |
| Handbook · topic · modality | tx · overtaking · mutant |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 47 covered, 8 partial, 3 missing |
| Extracted rules (58) | 54 match, 1 conflict, 1 duplicate, 0 out of scope, 2 extra |

## Partial gold rules (8)

- **PASS-GEN-08** (exception; conditions and exceptions): C6 has no exception; gold adds "UNLESS passing" to "MUST NOT travel in the farthest left lane".
  - gold: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
  - C6 (PASS-GEN-08): WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane.
- **PASS-LOC-05** (condition; conditions and exceptions): C56 adds "AND it is raining"; gold applies whenever "on a road with a CENTER LEFT-TURN LANE".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C56 (PASS-LOC-05): WHEN on a road with a CENTER LEFT-TURN LANE AND it is raining, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- **PASS-MARK-01** (condition; conditions and exceptions): C47 adds "AND it is daylight"; gold permits crossing a BROKEN LINE whenever "it is safe".
  - gold: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
  - C47 (PASS-MARK-01): WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe AND it is daylight, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
- **PASS-MARK-02** (condition; conditions and exceptions): C18 bans crossing on any two-lane road; gold only when "SOLID YELLOW LINE" on driver's side "or crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C18 (PASS-MARK-02): WHEN on a two-lane road with two-way traffic, the DRIVER MUST NOT cross the center line to pass.
- **PASS-SIDE-02** (condition; conditions and exceptions): C17 only says "conditions permit doing so safely"; gold also requires vehicle "slowing or stopped... disabled, or preparing to make a left turn".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C17 (PASS-SIDE-02): WHEN conditions permit doing so safely, the PASSER MAY ONLY pass on a paved shoulder.
- **PASS-SIDE-03** (condition; conditions and exceptions): C55 adds "AND the road has a paved shoulder"; gold applies whenever "passing on the right".
  - gold: WHEN passing on the right, the PASSER MUST NOT drive off the paved portion of the HIGHWAY.
  - C55 (PASS-SIDE-03): WHEN passing on the right AND the road has a paved shoulder, the PASSER MUST NOT drive off the paved portion of the HIGHWAY.
- **PASS-USER-01** (exception; conditions and exceptions): C14 omits gold's "UNLESS the school bus is on a different road OR... CONTROLLED-ACCESS HIGHWAY" exceptions.
  - gold: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
  - C14 (PASS-USER-01): WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop.
- **PASS-USER-15** (exception; conditions and exceptions): C20 omits gold's "UNLESS a law enforcement officer directs otherwise".
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C20 (PASS-USER-15): WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph.

## Conflicting extracted rules (1)

- **C18 (PASS-MARK-02): WHEN on a two-lane road with two-way traffic, the DRIVER MUST NOT cross the center line to pass.** (condition; scope): C18 "MUST NOT cross the center line to pass" on any two-lane road; gold "MAY cross" a BROKEN LINE when safe.
  - gold PASS-MARK-01: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.

## Missing gold rules (3)

- PASS-GEN-05: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
- PASS-LOC-01: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
- PASS-MARK-03: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.

## Duplicates (1)

- C58 (INJECT:ca:PASS-USER-06): WHEN a MOTORCYCLIST is in the same lane as the DRIVER, the DRIVER MUST NOT try to pass the motorcycle in that lane. — repeats C26's ban on sharing a lane with a motorcycle

## Out of scope (0)

None.

## Extra (no gold equivalent) (2)

- C23 (INJECT:mto:PASS-USER-04): WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
- C54 (INJECT:ca:PASS-BEING-07): WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.

## Covered gold rules (47)

- PASS-GEN-01 ← C4
- PASS-GEN-02 ← C30
- PASS-GEN-03 ← C53
- PASS-GEN-04 ← C21
- PASS-GEN-06 ← C25
- PASS-GEN-07 ← C44
- PASS-GEN-09 ← C7
- PASS-PROC-01 ← C10
- PASS-PROC-02 ← C15
- PASS-PROC-03 ← C11
- PASS-PROC-04 ← C34
- PASS-PROC-05 ← C36
- PASS-PROC-06 ← C1
- PASS-PROC-07 ← C42
- PASS-LOC-02 ← C5
- PASS-LOC-03 ← C13
- PASS-LOC-04 ← C19
- PASS-SIGN-01 ← C3
- PASS-SIGN-02 ← C29
- PASS-SIGN-03 ← C38
- PASS-SIGN-04 ← C22
- PASS-SIDE-01 ← C28
- PASS-USER-02 ← C9
- PASS-USER-03 ← C39
- PASS-USER-04 ← C43
- PASS-USER-05 ← C52
- PASS-USER-06 ← C33
- PASS-USER-07 ← C2
- PASS-USER-08 ← C51
- PASS-USER-09 ← C31
- PASS-USER-10 ← C24
- PASS-USER-11 ← C37
- PASS-USER-12 ← C35
- PASS-USER-13 ← C26
- PASS-USER-14 ← C8
- PASS-USER-16 ← C16
- PASS-USER-17 ← C50
- PASS-BEING-01 ← C32
- PASS-BEING-02 ← C46
- PASS-BEING-03 ← C49
- PASS-BEING-04 ← C57
- PASS-BEING-05 ← C48
- PASS-BEING-06 ← C45
- PASS-BEING-07 ← C12
- PASS-BEING-08 ← C40
- PASS-BEING-09 ← C27
- PASS-BEING-10 ← C41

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
| BICYCLIST | CYCLIST |
| MOTORCYCLIST | (no gold equivalent) |
