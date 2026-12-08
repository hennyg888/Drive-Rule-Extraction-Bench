# Semantic match: tx_overtaking_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_overtaking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261208-142932-eval-match-7-extractions` |
| Gold rules | 46 covered, 6 partial, 6 missing |
| Extracted rules (56) | 54 match, 0 conflict, 0 duplicate, 0 out of scope, 2 extra |

## Partial gold rules (6)

- **PASS-GEN-01** (strength; strength): C2 says "SHOULD be patient and wait"; gold says "MUST be patient and wait until the time is right".
  - gold: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
  - C2 (PASS-GEN-02): WHEN the DRIVER wants to PASS another vehicle, the DRIVER SHOULD be patient and wait until the time is right to PASS.
- **PASS-PROC-06** (exception; conditions and exceptions): C28/C29 have no exception; gold adds "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C28 (PASS-PROC-06): WHEN making a PASS on a two-lane road, the PASSER MUST PASS on the left.
  - C29 (PASS-PROC-07): WHEN making a PASS on a two-lane road, the PASSER MUST NOT return to the right lane, UNLESS the PASSER has safely cleared the overtaken vehicle AND can see it in the rearview mirror.
- **PASS-PROC-07** (exception; conditions and exceptions): C30 has no exception; gold adds "UNLESS the PASSER passed on a paved shoulder" a slowing, disabled or left-turning vehicle.
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C30 (PASS-PROC-08): WHEN returning to the right lane after a PASS on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after completing the lane change.
- **PASS-LOC-05** (strength; strength): C22 says "SHOULD NOT use the SHARED LEFT-TURN LANE for passing"; gold says "MUST NOT use".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C22 (PASS-MARK-08): WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER SHOULD NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
- **PASS-MARK-01** (exception; conditions and exceptions): C15/C18 allow crossing a broken line when safe but omit gold's "UNLESS a SOLID YELLOW LINE is on the PASSER's side".
  - gold: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
  - C15 (PASS-MARK-01): WHEN on a two-lane road with two-way traffic and a broken yellow center line AND the DRIVER is passing another vehicle OR the right half of the road is closed, the DRIVER MAY cross the broken line, UNLESS it is not safe.
  - C18 (PASS-MARK-04): WHEN the lane line is broken or dashed AND it is safe, the DRIVER MAY PASS or change lanes.
- **PASS-SIDE-02** (condition; conditions and exceptions): C32 omits gold's condition "WHEN conditions permit doing so safely" for passing on a paved shoulder.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C32 (PASS-SIDE-02): WHEN the vehicle being passed is slowing or stopped on the main traveled portion of the highway OR is disabled OR is preparing to make a left turn, the DRIVER MAY ONLY PASS on a paved shoulder.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-13: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (2)

- C9 (PASS-GEN-09): WHEN on a roadway with more than one lane for traffic in the same direction where the left-lane sign is posted AND the DRIVER is traveling slower than other traffic, the DRIVER SHOULD travel in a lane other than the farthest left lane, which is for passing only.
- C19 (PASS-MARK-05): WHEN a Do Not Cross Yellow Lines sign is posted, the DRIVER MUST NOT PASS another vehicle.

## Covered gold rules (46)

- PASS-GEN-02 ← C3
- PASS-GEN-03 ← C4
- PASS-GEN-04 ← C5
- PASS-GEN-05 ← C6
- PASS-GEN-06 ← C7
- PASS-GEN-07 ← C1
- PASS-GEN-09 ← C8
- PASS-PROC-01 ← C23
- PASS-PROC-02 ← C24
- PASS-PROC-03 ← C25
- PASS-PROC-04 ← C26
- PASS-PROC-05 ← C27
- PASS-LOC-01 ← C11
- PASS-LOC-02 ← C12
- PASS-LOC-03 ← C13
- PASS-LOC-04 ← C14
- PASS-MARK-02 ← C16
- PASS-MARK-03 ← C17
- PASS-SIGN-01 ← C20, C10
- PASS-SIGN-02 ← C21
- PASS-SIDE-01 ← C31
- PASS-SIDE-03 ← C33
- PASS-USER-01 ← C54
- PASS-USER-02 ← C55
- PASS-USER-03 ← C53
- PASS-USER-04 ← C44
- PASS-USER-05 ← C45
- PASS-USER-06 ← C46
- PASS-USER-07 ← C47
- PASS-USER-08 ← C48
- PASS-USER-09 ← C51
- PASS-USER-10 ← C49
- PASS-USER-11 ← C50
- PASS-USER-12 ← C52
- PASS-USER-14 ← C56
- PASS-USER-17 ← C50
- PASS-BEING-01 ← C34
- PASS-BEING-02 ← C35
- PASS-BEING-03 ← C36
- PASS-BEING-04 ← C37
- PASS-BEING-05 ← C40
- PASS-BEING-06 ← C41
- PASS-BEING-07 ← C43
- PASS-BEING-08 ← C38
- PASS-BEING-09 ← C39
- PASS-BEING-10 ← C42

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| NO-PASSING ZONE | NO-PASSING ZONE |
| SHARED LEFT-TURN LANE | CENTER LEFT-TURN LANE |
| CYCLIST | CYCLIST |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
