# Semantic match: tx_overtaking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 47 covered, 9 partial, 2 missing |
| Extracted rules (66) | 55 match, 0 conflict, 0 duplicate, 5 out of scope, 6 extra |

## Partial gold rules (9)

- **PASS-GEN-05** (strength; strength): C31 says "MUST NOT cut into the other driver's lane"; gold says "SHOULD NOT cut in too quickly".
  - gold: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
  - C31 (PASS-PROC-04): WHEN returning to the original lane after passing, the PASSER MUST NOT cut into the other driver's lane before it is safe to change lanes.
- **PASS-LOC-05** (action; faithfulness): C19 bans only using the center lane "to PASS"; gold also bans it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C19 (PASS-MARK-03): WHEN a center lane is designated for left turns only, the DRIVER MUST NOT use the center lane to PASS.
- **PASS-MARK-02** (condition; conditions and exceptions): C17 bans crossing only "in a NO-PASSING ZONE"; gold also bans crossing when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C17 (PASS-MARK-01): WHEN in a NO-PASSING ZONE, the DRIVER MUST NOT PASS another vehicle or drive across the prohibitory line to do so.
- **PASS-SIDE-01** (condition; conditions and exceptions): C36's MAY ONLY restricts right passing only by "conditions permit... safely"; gold MAY ONLY also requires one-way or wide unobstructed road.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C36 (PASS-SIDE-01): WHEN conditions permit passing on the right safely, the PASSER MAY ONLY PASS on the right.
  - C37 (PASS-SIDE-02): WHEN the road is clear of parked vehicles and other lane obstructions AND it is wide enough for two or more lanes in each direction AND passing on the right is safe, the PASSER MAY PASS on the right without leaving the paved portion.
  - C38 (PASS-SIDE-03): WHEN on a one-way road AND passing on the right is safe, the PASSER MAY PASS on the right without leaving the paved portion.
- **PASS-SIDE-02** (strength; strength): C39 says "MAY PASS that vehicle on the paved shoulder"; gold says "MAY ONLY pass on a paved shoulder" in those cases.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C39 (PASS-SIDE-04): WHEN passing on the paved shoulder is safe AND the vehicle ahead is slowing or stopped on the main traveled portion of the highway, is disabled, or is preparing to turn left, the PASSER MAY PASS that vehicle on the paved shoulder.
- **PASS-USER-09** (condition; scope): C61 applies only to "a LARGE TRUCK"; gold applies to "a TRUCK or bus".
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C61 (PASS-TRUCK-13): WHEN attempting to get ahead of a LARGE TRUCK to reach an exit, turn or single-lane construction zone, the DRIVER MUST NOT cut into the truck's stopping space to get ahead of it.
- **PASS-USER-15** (exception; conditions and exceptions): C5 for tow/utility/TxDOT vehicles lacks "UNLESS a law enforcement officer directs otherwise", which gold applies to every SERVICE VEHICLE.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C3 (PASS-STOP-01): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is at least 25 mph, the DRIVER MUST slow to no more than the posted limit minus 20 mph or, if there are at least two lanes traveling in the emergency vehicle's direction, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C4 (PASS-STOP-02): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is less than 25 mph, the DRIVER MUST slow to less than 5 mph or, if there are at least two lanes traveling in the emergency vehicle's direction, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C5 (PASS-STOP-03): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, on a road with multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
- **PASS-USER-16** (exception; conditions and exceptions): C5 for tow/utility/TxDOT vehicles lacks "UNLESS a law enforcement officer directs otherwise", which gold applies to every SERVICE VEHICLE.
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C3 (PASS-STOP-01): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is at least 25 mph, the DRIVER MUST slow to no more than the posted limit minus 20 mph or, if there are at least two lanes traveling in the emergency vehicle's direction, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C4 (PASS-STOP-02): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is less than 25 mph, the DRIVER MUST slow to less than 5 mph or, if there are at least two lanes traveling in the emergency vehicle's direction, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C5 (PASS-STOP-03): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, on a road with multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
- **PASS-BEING-10** (strength; strength): C58 says the truck driver "MUST signal"; gold says "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C58 (PASS-TRUCK-10): WHEN returning to the overtaken vehicle's lane after passing, the DRIVER of a LARGE TRUCK MUST signal before changing back into that lane.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (0)

None.

## Out of scope (5)

- C23 (PASS-LANE-01): WHEN traveling slower than other vehicles where a slower-traffic-keep-right sign is posted, the DRIVER MUST stay in the right-hand lane. — Slower Traffic Keep Right lane choice without passing; scope notes exclude it.
- C25 (PASS-LANE-03): WHEN driving on a multilane highway at the minimum posted speed limit OR driving there below the normal flow of traffic, the DRIVER MUST use the right-hand lane. — Lane choice by speed not mentioning passing; excluded by scope notes.
- C44 (PASS-BEING-04): WHEN unable to park off a highway outside a business or residential district, the DRIVER MUST leave plenty of room for other vehicles to pass. — Leaving a vehicle standing so others can pass; excluded by scope notes.
- C46 (PASS-BEING-06): WHEN asked by a law enforcement officer to exit a stopped vehicle, the DRIVER SHOULD check for passing vehicles before exiting. — Exiting the vehicle during a police stop is a human task outside the vehicle.
- C64 (PASS-USER-03): WHEN the lane is too narrow for a bicycle and a motor vehicle to travel safely side by side, the CYCLIST SHOULD take the full lane, whether riding single file or two abreast. — Cyclist lane position not tied to passing; excluded by scope notes.

## Extra (no gold equivalent) (6)

- C18 (PASS-MARK-02): WHEN a lane change to PASS would cross double solid white lines, the PASSER MUST NOT make that lane change.
- C22 (PASS-MARK-06): WHEN a passing maneuver would cross a single solid white line, the PASSER SHOULD NOT cross the line, UNLESS crossing it cannot be avoided.
- C41 (PASS-BEING-01): WHEN an emergency vehicle approaches from behind sounding a siren or bell or flashing a red light, the DRIVER MUST YIELD by pulling to the right edge and stopping if traffic allows, or by slowing down and leaving a clear path if unable to pull right, UNLESS the DRIVER is inside a roundabout circle, where the DRIVER must clear the circle first and then pull over.
- C48 (PASS-RACE-01): WHEN driving on a public highway or street, the DRIVER MUST NOT participate in a race to outgain or outdistance another vehicle or prevent it from passing.
- C53 (PASS-TRUCK-05): WHEN passing a LARGE TRUCK on a downgrade, the PASSER SHOULD account for the truck gaining speed and increase passing speed if necessary without exceeding the speed limit.
- C66 (PASS-USER-05): WHEN overtaking a CYCLIST where a shared-lane marking is present, the PASSER SHOULD allow for the CYCLIST's position within the travel lane and PASS safely.

## Covered gold rules (47)

- PASS-GEN-01 ← C28
- PASS-GEN-02 ← C28
- PASS-GEN-03 ← C29
- PASS-GEN-04 ← C30
- PASS-GEN-06 ← C35
- PASS-GEN-07 ← C26
- PASS-GEN-08 ← C24
- PASS-GEN-09 ← C27
- PASS-PROC-01 ← C32
- PASS-PROC-02 ← C32
- PASS-PROC-03 ← C32
- PASS-PROC-04 ← C33
- PASS-PROC-05 ← C33
- PASS-PROC-06 ← C34
- PASS-PROC-07 ← C34, C29
- PASS-LOC-01 ← C13
- PASS-LOC-02 ← C14
- PASS-LOC-03 ← C15
- PASS-LOC-04 ← C16
- PASS-MARK-01 ← C20
- PASS-MARK-03 ← C21
- PASS-SIGN-01 ← C17
- PASS-SIGN-02 ← C7, C8, C9, C10, C11, C12
- PASS-SIDE-03 ← C40
- PASS-USER-01 ← C1
- PASS-USER-02 ← C2
- PASS-USER-03 ← C6
- PASS-USER-04 ← C49
- PASS-USER-05 ← C50
- PASS-USER-06 ← C52
- PASS-USER-07 ← C54
- PASS-USER-08 ← C55
- PASS-USER-10 ← C59
- PASS-USER-11 ← C60
- PASS-USER-12 ← C65
- PASS-USER-13 ← C62
- PASS-USER-14 ← C63
- PASS-USER-17 ← C60
- PASS-BEING-01 ← C42
- PASS-BEING-02 ← C42
- PASS-BEING-03 ← C43
- PASS-BEING-04 ← C42
- PASS-BEING-05 ← C56
- PASS-BEING-06 ← C57
- PASS-BEING-07 ← C51
- PASS-BEING-08 ← C47
- PASS-BEING-09 ← C45

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| NO-PASSING ZONE | NO-PASSING ZONE |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| LARGE TRUCK | TRUCK |
| YIELD | (no gold equivalent) |
