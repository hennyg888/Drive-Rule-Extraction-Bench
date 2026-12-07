# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 50 covered, 6 partial, 2 missing |
| Extracted rules (69) | 58 match, 0 conflict, 0 duplicate, 5 out of scope, 6 extra |

## Partial gold rules (6)

- **PASS-GEN-09** (condition; conditions and exceptions): C22 applies to "a highway with a choice of same-direction lanes"; gold is limited to "a multi-lane FREEWAY".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C22 (PASS-LANE-12): WHEN passing other vehicles on a highway with a choice of same-direction lanes, the PASSER MUST use the middle or left lane and observe specific lane-use instructions.
- **PASS-LOC-05** (action; faithfulness): C13 only bans using the center lane "to PASS"; gold also bans using it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C13 (PASS-LANE-03): WHEN the center lane is designated for left turns only, the PASSER MUST NOT use the center lane to PASS.
- **PASS-USER-09** (condition; scope): C63 covers a construction zone only "with a TRUCK ahead"; gold applies to a "TRUCK or bus".
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C62 (PASS-TRUCK-11): WHEN moving in front of a TRUCK or bus to reach an exit or turn, the PASSER MUST NOT cut into the open space the other driver needs as a cushion of safety.
  - C63 (PASS-TRUCK-12): WHEN approaching a single-lane construction zone with a TRUCK ahead, the DRIVER MUST slow down and exit or stay behind the TRUCK rather than cut in front.
- **PASS-USER-15** (exception; conditions and exceptions): C50 for tow/utility/TxDOT vehicles omits "UNLESS a law enforcement officer directs otherwise" and the under-25-mph branch gold applies to every SERVICE VEHICLE.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C49 (PASS-STOP-01): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if the highway has at least two lanes traveling in the emergency vehicle's direction, or slow to no more than the posted limit minus 20 mph for limits of 25 mph or more, or to less than 5 mph for limits below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C50 (PASS-STOP-02): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or move out of the closest lane if multiple lanes travel in the same direction.
- **PASS-USER-16** (exception; conditions and exceptions): C50 for non-emergency service vehicles omits the officer-direction exception and "less than 5 mph" branch that gold includes.
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C49 (PASS-STOP-01): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if the highway has at least two lanes traveling in the emergency vehicle's direction, or slow to no more than the posted limit minus 20 mph for limits of 25 mph or more, or to less than 5 mph for limits below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C50 (PASS-STOP-02): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or move out of the closest lane if multiple lanes travel in the same direction.
- **PASS-BEING-10** (strength; strength): C59 says truck driver "MUST signal"; gold says "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C59 (PASS-TRUCK-08): WHEN returning to the overtaken vehicle's lane after passing, the DRIVER of a TRUCK MUST signal the lane change before moving back.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (0)

None.

## Out of scope (5)

- C11 (PASS-LANE-01): WHEN a sign directs slower traffic to keep right AND traveling slower than other vehicles on the road, the DRIVER MUST stay in the right-hand lane. — slower-traffic-keep-right lane choice, not about passing
- C17 (PASS-LANE-07): WHEN driving slower than other traffic on a highway with four or more lanes, the DRIVER MUST keep in the right-hand lane. — lane choice by speed not mentioning passing
- C21 (PASS-LANE-11): WHEN a passing maneuver would cross double solid white lines, the PASSER MUST NOT cross those lines. — double white lines between same-direction lanes are out of scope
- C45 (PASS-BEING-05): WHEN parking or standing on the paved part of a highway outside a business or residential district AND unable to park off the road, the DRIVER MUST leave plenty of room for others to PASS. — leaving a vehicle standing so others can pass is out of scope
- C67 (PASS-USER-04): WHEN the lane is too narrow for a car and bicycle to travel safely side by side, the CYCLIST SHOULD take the full lane whether riding single file or two abreast. — cyclist lane position not tied to passing

## Extra (no gold equivalent) (6)

- C10 (PASS-SIGN-08): WHEN a warning sign gives instructions, signals, warnings or markings about passing, the DRIVER MUST obey them.
- C20 (PASS-LANE-10): WHEN a passing maneuver would cross a solid white line, the PASSER SHOULD NOT cross that line, UNLESS crossing cannot be avoided.
- C37 (PASS-PROC-09): WHEN passing another vehicle, the PASSER MUST obey the posted speed limit.
- C46 (PASS-BEING-06): WHEN another vehicle is attempting to PASS, the DRIVER MUST NOT participate in a race to prevent that vehicle from passing.
- C64 (PASS-USER-01): WHEN about to enter or leave a lane to PASS, the PASSER MUST check mirrors and BLIND SPOTs visually for motorcycles.
- C69 (PASS-USER-06): WHEN passing a CYCLIST where a shared lane marking is present, the PASSER SHOULD account for the lateral position the CYCLIST is likely to occupy and PASS safely.

## Covered gold rules (50)

- PASS-GEN-01 ← C29
- PASS-GEN-02 ← C29
- PASS-GEN-03 ← C30
- PASS-GEN-04 ← C31
- PASS-GEN-05 ← C32
- PASS-GEN-06 ← C36
- PASS-GEN-07 ← C28
- PASS-GEN-08 ← C12
- PASS-PROC-01 ← C33
- PASS-PROC-02 ← C33
- PASS-PROC-03 ← C33
- PASS-PROC-04 ← C34
- PASS-PROC-05 ← C34
- PASS-PROC-06 ← C35
- PASS-PROC-07 ← C35
- PASS-LOC-01 ← C24
- PASS-LOC-02 ← C25
- PASS-LOC-03 ← C26
- PASS-LOC-04 ← C27
- PASS-MARK-01 ← C14, C19, C18
- PASS-MARK-02 ← C15, C18
- PASS-MARK-03 ← C16
- PASS-SIGN-01 ← C9, C23
- PASS-SIGN-02 ← C3, C4, C5, C6, C7, C8
- PASS-SIDE-01 ← C38
- PASS-SIDE-02 ← C38, C39
- PASS-SIDE-03 ← C40
- PASS-USER-01 ← C1
- PASS-USER-02 ← C2
- PASS-USER-03 ← C51
- PASS-USER-04 ← C52
- PASS-USER-05 ← C52
- PASS-USER-06 ← C54
- PASS-USER-07 ← C55
- PASS-USER-08 ← C56
- PASS-USER-10 ← C60
- PASS-USER-11 ← C61
- PASS-USER-12 ← C68
- PASS-USER-13 ← C65
- PASS-USER-14 ← C66
- PASS-USER-17 ← C61
- PASS-BEING-01 ← C41
- PASS-BEING-02 ← C42
- PASS-BEING-03 ← C43
- PASS-BEING-04 ← C44
- PASS-BEING-05 ← C57
- PASS-BEING-06 ← C58
- PASS-BEING-07 ← C53
- PASS-BEING-08 ← C48
- PASS-BEING-09 ← C47

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| SCHOOL BUS EXCEPTION | (no gold equivalent) |
| TRUCK | TRUCK |
| FOLLOWING INTERVAL | (no gold equivalent) |
