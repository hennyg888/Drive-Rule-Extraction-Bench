# Semantic match: tx_overtaking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 49 covered, 7 partial, 2 missing |
| Extracted rules (67) | 53 match, 0 conflict, 0 duplicate, 5 out of scope, 9 extra |

## Partial gold rules (7)

- **PASS-GEN-05** (strength; strength): C22 says "MUST NOT cut into the other driver's lane"; gold says "SHOULD NOT cut in too quickly".
  - gold: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
  - C22 (PASS-PROC-04): WHEN returning to the original lane after passing another vehicle, the DRIVER MUST NOT cut into the other driver's lane of traffic.
- **PASS-GEN-09** (exception; conditions and exceptions): C38 adds "UNLESS the handbook's conditions permit passing on the right"; gold simply says "MUST use the middle or left lane".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C38 (PASS-HWY-02): WHEN passing another vehicle on a multilane highway, the DRIVER MUST use a middle or left lane traveling in the driver's direction, UNLESS the handbook's conditions permit passing on the right.
- **PASS-LOC-05** (action; faithfulness): C8 forbids only "use that lane to pass"; gold also forbids using it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C8 (PASS-MARK-08): WHEN the center lane is designated as a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use that lane to pass another vehicle.
- **PASS-USER-09** (condition; scope): C58/C59 address only "a TRUCK"; gold applies to "a TRUCK or bus".
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C58 (PASS-TRK-11): WHEN passing a TRUCK OR trying to reach an exit or turn ahead of a TRUCK, the DRIVER MUST NOT cut in front of the truck.
  - C59 (PASS-TRK-12): WHEN approaching a single-lane construction zone alongside or behind a TRUCK, the DRIVER SHOULD NOT try to pass the truck to enter the single lane ahead of it.
- **PASS-USER-15** (exception; conditions and exceptions): C46 for non-emergency vehicles lacks "less than 5 mph" below 25 mph and "UNLESS a law enforcement officer directs otherwise".
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C41 (PASS-EMER-02): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the lane closest to the stopped vehicle if the highway has at least two lanes traveling in that direction, or slow to no more than the posted speed limit minus 20 mph if that limit is at least 25 mph or to less than 5 mph if that limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C46 (PASS-STOP-04): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle, or other highway construction or maintenance vehicle stopped on the road with its lights activated, the DRIVER MUST reduce speed to 20 mph below the speed limit or, where the road has multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
- **PASS-USER-16** (exception; conditions and exceptions): C46 for non-emergency vehicles lacks "less than 5 mph" below 25 mph and "UNLESS a law enforcement officer directs otherwise".
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C41 (PASS-EMER-02): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the lane closest to the stopped vehicle if the highway has at least two lanes traveling in that direction, or slow to no more than the posted speed limit minus 20 mph if that limit is at least 25 mph or to less than 5 mph if that limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C46 (PASS-STOP-04): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle, or other highway construction or maintenance vehicle stopped on the road with its lights activated, the DRIVER MUST reduce speed to 20 mph below the speed limit or, where the road has multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
- **PASS-BEING-10** (strength; strength): C20 says any driver "MUST give the appropriate signal" after passing; gold says truck driver "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C20 (PASS-PROC-02): WHEN preparing to change lanes to pass another vehicle OR preparing to change lanes after passing another vehicle, the DRIVER MUST give the appropriate signal in plenty of time before changing lanes and make sure others can easily see it.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (0)

None.

## Out of scope (5)

- C12 (PASS-MARK-12): WHEN a solid yellow line marks the left edge of the road, the DRIVER MUST NOT drive to the left of that line to pass another vehicle. — left-edge yellow line marking is out of scope per scope notes
- C13 (PASS-MARK-13): WHEN a pass would require crossing double solid white lines, the DRIVER MUST NOT cross those lines. — double white lines between same-direction lanes are out of scope per scope notes
- C31 (PASS-BEING-01): WHEN a Slower Traffic Keep Right sign applies AND the driver's vehicle is traveling slower than other vehicles on the road, the DRIVER MUST stay in the right-hand lane. — Slower Traffic Keep Right lane choice is out of scope per scope notes
- C37 (PASS-HWY-01): WHEN driving on a multilane highway at the posted minimum speed OR driving on a multilane highway below the normal flow of traffic, the DRIVER MUST use the right-hand lane. — lane choice by speed without mentioning passing is out of scope
- C45 (PASS-STOP-03): WHEN parking or leaving a vehicle standing on the paved part of a highway outside a business or residential district because it cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass. — leaving a vehicle standing so others can pass is out of scope per scope notes

## Extra (no gold equivalent) (9)

- C11 (PASS-MARK-11): WHEN a pass would require crossing a single solid white line, the DRIVER SHOULD NOT cross that line if crossing can be avoided.
- C40 (PASS-EMER-01): WHEN an emergency vehicle approaches from behind sounding a siren or bell or flashing a red light, the DRIVER MUST YIELD by pulling to the right edge of the road and stopping if traffic allows, or by slowing down and leaving a clear path if unable to pull right.
- C42 (PASS-EMER-03): WHEN an emergency vehicle is approaching to pass at a roundabout, the DRIVER MUST pull over on the approach or exit, clearing the circle before pulling over if already inside it.
- C43 (PASS-STOP-01): WHEN approaching a school bus to pass it, the DRIVER MUST drive with care.
- C60 (PASS-USER-01): WHEN approaching a CYCLIST from behind to pass AND the hearing-impaired flag is visible on the back of the bicycle, the DRIVER MUST slow down.
- C61 (PASS-USER-02): WHEN about to enter or leave a traffic lane as part of a pass, the DRIVER MUST check mirrors and visually check blind spots for motorcycles.
- C62 (PASS-USER-03): WHEN passing a motorcycle near a roadway, weather, or traffic hazard that may affect the rider, the DRIVER MUST expect and allow room for the motorcyclist to change speed or position suddenly.
- C64 (PASS-USER-05): WHEN preparing to turn right in the presence of bicycle traffic traveling in the same direction, the DRIVER of a motor vehicle SHOULD slow down and merge with the bicycle traffic before making a safe right turn.
- C65 (PASS-USER-06): WHEN passing or having just passed a CYCLIST traveling in the same direction AND preparing to turn right, the DRIVER of a motor vehicle MUST NOT turn directly across the cyclist's path.

## Covered gold rules (49)

- PASS-GEN-01 ← C19
- PASS-GEN-02 ← C19
- PASS-GEN-03 ← C20
- PASS-GEN-04 ← C21
- PASS-GEN-06 ← C28
- PASS-GEN-07 ← C18
- PASS-GEN-08 ← C7
- PASS-PROC-01 ← C23
- PASS-PROC-02 ← C23
- PASS-PROC-03 ← C20
- PASS-PROC-04 ← C23
- PASS-PROC-05 ← C24
- PASS-PROC-06 ← C25, C26
- PASS-PROC-07 ← C26, C27
- PASS-LOC-01 ← C14
- PASS-LOC-02 ← C15
- PASS-LOC-03 ← C16
- PASS-LOC-04 ← C17
- PASS-MARK-01 ← C9
- PASS-MARK-02 ← C10, C19
- PASS-MARK-03 ← C10
- PASS-SIGN-01 ← C6
- PASS-SIGN-02 ← C1, C2, C3, C4, C5
- PASS-SIDE-01 ← C29
- PASS-SIDE-02 ← C29
- PASS-SIDE-03 ← C30
- PASS-USER-01 ← C44
- PASS-USER-02 ← C44
- PASS-USER-03 ← C47
- PASS-USER-04 ← C48
- PASS-USER-05 ← C49
- PASS-USER-06 ← C51
- PASS-USER-07 ← C52
- PASS-USER-08 ← C53
- PASS-USER-10 ← C56
- PASS-USER-11 ← C57
- PASS-USER-12 ← C67
- PASS-USER-13 ← C63
- PASS-USER-14 ← C66
- PASS-USER-17 ← C57
- PASS-BEING-01 ← C32
- PASS-BEING-02 ← C33
- PASS-BEING-03 ← C34
- PASS-BEING-04 ← C35
- PASS-BEING-05 ← C54
- PASS-BEING-06 ← C55
- PASS-BEING-07 ← C50
- PASS-BEING-08 ← C36
- PASS-BEING-09 ← C39

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| NO-PASSING ZONE | NO-PASSING ZONE |
| SHARED LEFT-TURN LANE | CENTER LEFT-TURN LANE |
| TRUCK | TRUCK |
| YIELD | (no gold equivalent) |
