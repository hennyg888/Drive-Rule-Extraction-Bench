# Semantic match: tx_overtaking_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 41 covered, 7 partial, 10 missing |
| Extracted rules (58) | 49 match, 0 conflict, 2 duplicate, 2 out of scope, 5 extra |

## Partial gold rules (7)

- **PASS-GEN-08** (strength; strength): C28 says slower vehicle "SHOULD travel in a lane other than the farthest left lane"; gold says "MUST NOT travel in the farthest left lane".
  - gold: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
  - C28 (PASS-BEING-02): WHEN a roadway has more than one lane with traffic moving in the same direction, the DRIVER of a slower vehicle SHOULD travel in a lane other than the farthest left lane, which is for passing only.
- **PASS-PROC-06** (exception; conditions and exceptions): C20 has no exception; gold adds "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C20 (PASS-PROC-07): WHEN passing on a two-lane road, the DRIVER MUST pass on the left and return to the right lane only after the OVERTAKEN VEHICLE has been safely cleared and is visible in the DRIVER's rearview mirror.
- **PASS-PROC-07** (exception; conditions and exceptions): C21 has no exception; gold adds "UNLESS the PASSER passed on a paved shoulder" a slowing, disabled or left-turning vehicle.
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C21 (PASS-PROC-08): WHEN returning to the right lane after passing, the DRIVER MUST turn on the right turn signal and turn the signal off after the lane change is complete.
- **PASS-MARK-02** (condition; conditions and exceptions): C12 bans passing only when "the yellow line on the DRIVER's side is solid"; gold also bans it when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C12 (PASS-MARK-06): WHEN the yellow line on the DRIVER's side of the road is solid, the DRIVER MUST NOT pass another vehicle in the NO PASSING ZONE.
- **PASS-SIDE-02** (strength; strength): C25 says "MAY pass it on the right on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder" when safe.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C25 (PASS-SIDE-02): WHEN the vehicle being passed is slowing or stopped on the main traveled portion of the highway OR is disabled OR is preparing to make a left turn, the DRIVER MAY pass it on the right on a paved shoulder.
- **PASS-USER-07** (condition; conditions and exceptions): C41 adds "the truck driver flashes the truck's lights" as a condition; gold requires only "the entire front of the TRUCK can be seen".
  - gold: WHEN passing a TRUCK, the PASSER MUST NOT move back into the lane in front of the TRUCK, UNLESS the entire front of the TRUCK can be seen in the rearview mirror.
  - C41 (PASS-TRUCK-06): WHEN the DRIVER has passed a LARGE TRUCK AND the truck driver flashes the truck's lights AND the entire front of the truck is visible in the DRIVER's rearview mirror, the DRIVER MAY pull back in front of the truck.
- **PASS-BEING-05** (strength; strength): C44 says "SHOULD keep to the far side of the lane"; gold says "MUST keep to the side ... farther from the passing TRUCK".
  - gold: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
  - C44 (PASS-TRUCK-09): WHEN a LARGE TRUCK is passing, the DRIVER SHOULD keep to the far side of the lane and slightly reduce speed to make it easier for the truck driver.

## Conflicting extracted rules (0)


## Missing gold rules (10)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.

## Duplicates (2)

- C13 (PASS-MARK-07): WHEN the center line is broken or dashed, the DRIVER MAY pass another vehicle or change lanes, if it is safe. — repeats C10's permission to pass across a broken center line
- C43 (PASS-TRUCK-08): WHEN a LARGE TRUCK is passing, the DRIVER MUST NOT speed up while the truck is passing. — repeats C29 for trucks passing

## Out of scope (2)

- C27 (PASS-BEING-01): WHEN the DRIVER is driving slower than other vehicles on the road, the DRIVER MUST stay in the right-hand lane. — slower-traffic keep-right lane choice not mentioning passing
- C33 (PASS-BEING-07): WHEN driving on a highway at the minimum posted speed limit or below the normal flow of traffic, the DRIVER MUST use the right lane. — lane choice by speed not tied to passing

## Extra (no gold equivalent) (5)

- C2 (PASS-LOC-01): WHEN pavement markings or signs prohibit driving on the left, such as a NO PASSING ZONE or solid lane lines, the DRIVER MUST NOT drive on the left side of the road.
- C9 (PASS-MARK-03): WHEN driving on a two-lane rural road with two-way traffic, the DRIVER MUST keep to the right of the yellow center line.
- C23 (PASS-PROC-10): WHEN driving on a highway near another vehicle, the DRIVER MUST stay out of the other driver's BLIND SPOT by staying behind or going around the other vehicle rather than following to the side.
- C46 (PASS-TRUCK-11): WHEN meeting a LARGE TRUCK coming from the opposite direction, the DRIVER MUST keep as far to the side as possible to avoid a sideswipe crash and reduce wind turbulence.
- C47 (PASS-TRUCK-12): WHEN driving near a LARGE TRUCK that makes wide right turns, the DRIVER MUST pay attention to the truck's turn signals.

## Covered gold rules (41)

- PASS-GEN-02 ← C14
- PASS-GEN-03 ← C15
- PASS-GEN-04 ← C16
- PASS-GEN-05 ← C17
- PASS-GEN-06 ← C22
- PASS-GEN-07 ← C1
- PASS-GEN-09 ← C34
- PASS-PROC-01 ← C18
- PASS-PROC-02 ← C18
- PASS-PROC-03 ← C18
- PASS-PROC-04 ← C19
- PASS-PROC-05 ← C19
- PASS-LOC-01 ← C3
- PASS-LOC-02 ← C4
- PASS-LOC-03 ← C5
- PASS-LOC-04 ← C6
- PASS-MARK-01 ← C10
- PASS-MARK-03 ← C11
- PASS-SIGN-01 ← C7, C8
- PASS-SIDE-01 ← C24
- PASS-SIDE-03 ← C26
- PASS-USER-01 ← C53, C55
- PASS-USER-02 ← C54
- PASS-USER-04 ← C36
- PASS-USER-05 ← C37
- PASS-USER-06 ← C39, C40
- PASS-USER-08 ← C42
- PASS-USER-09 ← C51, C52
- PASS-USER-10 ← C48
- PASS-USER-11 ← C50
- PASS-USER-13 ← C56, C57
- PASS-USER-14 ← C58
- PASS-USER-17 ← C49
- PASS-BEING-01 ← C29
- PASS-BEING-02 ← C30
- PASS-BEING-03 ← C31
- PASS-BEING-04 ← C32
- PASS-BEING-06 ← C44
- PASS-BEING-07 ← C38
- PASS-BEING-09 ← C35
- PASS-BEING-10 ← C45

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OVERTAKEN VEHICLE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| BLIND SPOT | BLIND SPOT |
| LEGAL PASSING ZONE | (no gold equivalent) |
| LARGE TRUCK | TRUCK |
| CYCLIST | CYCLIST |
