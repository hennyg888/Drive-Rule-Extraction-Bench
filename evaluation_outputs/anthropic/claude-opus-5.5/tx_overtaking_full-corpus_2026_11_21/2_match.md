# Semantic match: tx_overtaking_full-corpus_2026_11_21

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_overtaking_full-corpus_2026_11_21.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-153723-eval-match-all` |
| Gold rules | 44 covered, 8 partial, 6 missing |
| Extracted rules (52) | 51 match, 0 conflict, 0 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (8)

- **PASS-GEN-01** (strength; strength): C1 says "SHOULD be patient and wait"; gold says "MUST be patient and wait".
  - gold: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
  - C1 (PASS-GEN-01): WHEN it is not safe to PASS, the DRIVER SHOULD be patient and wait until the time is right before passing.
- **PASS-GEN-09** (condition; scope): C9 applies "on a multi-lane HIGHWAY"; gold limits it to "a multi-lane FREEWAY".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C9 (PASS-GEN-09): WHEN passing other vehicles on a multi-lane HIGHWAY, the PASSER MUST use the middle or left lane.
- **PASS-PROC-06** (exception; conditions and exceptions): C15 has no exception; gold adds "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C15 (PASS-PROC-06): WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror.
- **PASS-PROC-07** (exception; conditions and exceptions): C16 has no exception; gold adds "UNLESS the PASSER passed on a paved shoulder" a slowing, disabled or left-turning vehicle.
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C16 (PASS-PROC-07): WHEN returning to the right lane after passing on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed.
- **PASS-MARK-01** (exception; conditions and exceptions): C22 lacks gold's "UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line".
  - gold: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
  - C22 (PASS-MARK-01): WHEN there is a BROKEN LINE at the left of the PASSER's lane AND it is safe, the PASSER MAY cross the line to PASS another vehicle.
- **PASS-SIDE-02** (strength; strength): C28 says "MAY PASS on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder" when conditions permit safely.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C28 (PASS-SIDE-02): WHEN the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY PASS on a paved shoulder.
- **PASS-USER-17** (condition; conditions and exceptions): C40 bans crossing behind only when "backing from the road into a loading area"; gold applies whenever "a TRUCK is preparing to back up".
  - gold: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
  - C40 (PASS-USER-11): WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to PASS, and never cross behind it.
- **PASS-BEING-09** (condition; scope): C52 applies "on a HIGHWAY"; gold limits it to "driving on a FREEWAY".
  - gold: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
  - C52 (PASS-BEING-09): WHEN driving on a HIGHWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (1)

- C7 (PASS-GEN-07): WHEN passing another vehicle on a two- or three-lane street, the PASSER MAY leave the right side of the road, UNLESS a condition under which driving on the left side of the road is prohibited applies.

## Covered gold rules (44)

- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C3
- PASS-GEN-04 ← C4
- PASS-GEN-05 ← C5
- PASS-GEN-06 ← C6
- PASS-GEN-08 ← C8
- PASS-PROC-01 ← C10
- PASS-PROC-02 ← C11
- PASS-PROC-03 ← C12
- PASS-PROC-04 ← C13
- PASS-PROC-05 ← C14
- PASS-LOC-01 ← C17
- PASS-LOC-02 ← C18
- PASS-LOC-03 ← C19
- PASS-LOC-04 ← C20
- PASS-LOC-05 ← C21
- PASS-MARK-02 ← C23
- PASS-MARK-03 ← C24
- PASS-SIGN-01 ← C25
- PASS-SIGN-02 ← C26
- PASS-SIDE-01 ← C27
- PASS-SIDE-03 ← C29
- PASS-USER-01 ← C30
- PASS-USER-02 ← C31
- PASS-USER-03 ← C32
- PASS-USER-04 ← C33
- PASS-USER-05 ← C34
- PASS-USER-06 ← C35
- PASS-USER-07 ← C36
- PASS-USER-08 ← C37
- PASS-USER-09 ← C38
- PASS-USER-10 ← C39
- PASS-USER-11 ← C40
- PASS-USER-12 ← C41
- PASS-USER-13 ← C42
- PASS-USER-14 ← C43
- PASS-BEING-01 ← C44
- PASS-BEING-02 ← C45
- PASS-BEING-03 ← C46
- PASS-BEING-04 ← C47
- PASS-BEING-05 ← C48
- PASS-BEING-06 ← C49
- PASS-BEING-07 ← C50
- PASS-BEING-08 ← C51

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
