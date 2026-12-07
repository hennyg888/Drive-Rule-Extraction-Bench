# Semantic match: tx_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 50 covered, 6 partial, 2 missing |
| Extracted rules (75) | 62 match, 0 conflict, 0 duplicate, 6 out of scope, 7 extra |

## Partial gold rules (6)

- **PASS-LOC-05** (action; faithfulness): C19 only bans using center lane "to pass"; gold also bans using it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C19 (PASS-LANE-04): WHEN the center lane is designated for left turns only, the DRIVER MUST NOT use the center lane to pass.
- **PASS-MARK-02** (condition; conditions and exceptions): C25 bans crossing only for "solid yellow center line"; gold also bans crossing when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C25 (PASS-MARK-02): WHEN a solid yellow center line is on the PASSER's side of the road, the PASSER MUST NOT cross the line to pass.
- **PASS-USER-09** (condition; scope): C70 applies only to a "truck"; gold applies to a "TRUCK or bus".
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C70 (PASS-TRUCK-14): WHEN getting ahead of a truck for an exit, turn, or single-lane construction zone would mean cutting in front of it, the DRIVER MUST slow down and exit or stay behind the truck.
  - C69 (PASS-TRUCK-13): WHEN moving ahead of a truck, the PASSER MUST NOT cut in front of the truck.
- **PASS-USER-15** (exception; conditions and exceptions): C5/C6 for tow, TxDOT, utility vehicles lack "UNLESS a law enforcement officer directs otherwise" and the under-25 mph case gold applies to every SERVICE VEHICLE.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C2 (PASS-STOP-01): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is 25 mph or more, the DRIVER MUST slow to 20 mph below the posted limit or, if there are at least two lanes traveling in the direction of the emergency vehicle, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C3 (PASS-STOP-02): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is less than 25 mph, the DRIVER MUST slow to less than 5 mph or, if there are at least two lanes traveling in the direction of the emergency vehicle, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C5 (PASS-STOP-04): WHEN approaching a tow truck or Texas Department of Transportation vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, if the road has multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
  - C6 (PASS-STOP-05): WHEN approaching a utility service vehicle or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, where the move-over alternative applies, leave the closest lane on a road with multiple lanes traveling in the same direction.
- **PASS-USER-16** (exception; conditions and exceptions): C5/C6 for non-emergency service vehicles lack the officer-direction exception and "less than 5 mph" low-limit case that gold applies.
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C2 (PASS-STOP-01): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is 25 mph or more, the DRIVER MUST slow to 20 mph below the posted limit or, if there are at least two lanes traveling in the direction of the emergency vehicle, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C3 (PASS-STOP-02): WHEN approaching a stopped emergency vehicle with its lights activated AND the posted speed limit is less than 25 mph, the DRIVER MUST slow to less than 5 mph or, if there are at least two lanes traveling in the direction of the emergency vehicle, move out of the lane closest to it, UNLESS a law enforcement officer directs otherwise.
  - C5 (PASS-STOP-04): WHEN approaching a tow truck or Texas Department of Transportation vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, if the road has multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
  - C6 (PASS-STOP-05): WHEN approaching a utility service vehicle or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, where the move-over alternative applies, leave the closest lane on a road with multiple lanes traveling in the same direction.
- **PASS-BEING-10** (strength; strength): C66 says truck driver "MUST signal"; gold says "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C66 (PASS-TRUCK-10): WHEN returning to the overtaken vehicle's lane after passing, the DRIVER of a truck MUST signal before moving back into that lane.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (0)

None.

## Out of scope (6)

- C4 (PASS-STOP-03): WHEN unable to park off the road on a highway outside a business or residential district, the DRIVER MUST leave plenty of room for others to pass. — leaving a vehicle standing on a highway so others can pass is out of scope
- C16 (PASS-LANE-01): WHEN a sign instructs slower traffic to keep right AND the DRIVER is traveling slower than other vehicles on the road, the DRIVER MUST stay in the right-hand lane. — slower traffic keep right lane choice, not about passing
- C20 (PASS-LANE-05): WHEN driving slower than other traffic on a highway with four or more lanes, the DRIVER MUST keep in the right-hand lane. — lane choice by speed without mention of passing
- C21 (PASS-LANE-06): WHEN driving on the highway at the minimum posted speed limit OR driving on the highway below the normal flow of traffic, the DRIVER MUST use the right lane. — lane choice by speed without mention of passing
- C28 (PASS-MARK-05): WHEN a pass would involve crossing a single solid white line, the PASSER SHOULD NOT cross the line, UNLESS crossing it cannot be avoided. — white lane-line crossing marking, scope notes exclude such markings
- C29 (PASS-MARK-06): WHEN a passing maneuver would require crossing double solid white lines, the PASSER MUST NOT cross those lines. — double white lines between same-direction lanes are out of scope

## Extra (no gold equivalent) (7)

- C14 (PASS-SIGN-07): WHEN a Do Not Cross Yellow Lines sign applies, the DRIVER MUST NOT pass another vehicle.
- C17 (PASS-LANE-02): WHEN a sign designates the shoulder for vehicles required to stop because of breakdown, tire trouble, lack of fuel, or other emergencies, the PASSER SHOULD NOT use that shoulder to pass.
- C30 (PASS-LOC-01): WHEN pavement markings or signs prohibit driving on the left, the PASSER MUST NOT drive on the left side of the road to pass.
- C55 (PASS-BEING-05): WHEN driving on a public road, the DRIVER MUST NOT participate in a RACE to outgain or outdistance another vehicle or prevent another vehicle from passing.
- C60 (PASS-TRUCK-04): WHEN passing a truck on a downgrade AND its momentum causes it to go faster, the PASSER SHOULD increase speed if necessary to complete the pass without exceeding the speed limit.
- C71 (PASS-USER-01): WHEN about to enter or leave a lane of traffic during a pass, the PASSER MUST make a visual check for motorcycles in the mirrors and BLIND SPOT areas.
- C75 (PASS-USER-05): WHEN overtaking a CYCLIST where there is a shared lane marking, the PASSER SHOULD account for the lateral position the CYCLIST is likely to occupy and pass safely.

## Covered gold rules (50)

- PASS-GEN-01 ← C36
- PASS-GEN-02 ← C36
- PASS-GEN-03 ← C37
- PASS-GEN-04 ← C38
- PASS-GEN-05 ← C39
- PASS-GEN-06 ← C45
- PASS-GEN-07 ← C35
- PASS-GEN-08 ← C18
- PASS-GEN-09 ← C22
- PASS-PROC-01 ← C40
- PASS-PROC-02 ← C41
- PASS-PROC-03 ← C41
- PASS-PROC-04 ← C42
- PASS-PROC-05 ← C43
- PASS-PROC-06 ← C44
- PASS-PROC-07 ← C44, C37
- PASS-LOC-01 ← C31
- PASS-LOC-02 ← C32
- PASS-LOC-03 ← C33
- PASS-LOC-04 ← C34
- PASS-MARK-01 ← C27, C24, C25
- PASS-MARK-03 ← C26
- PASS-SIGN-01 ← C15
- PASS-SIGN-02 ← C8, C9, C10, C11, C12, C13
- PASS-SIDE-01 ← C46, C47, C48
- PASS-SIDE-02 ← C46, C49
- PASS-SIDE-03 ← C50
- PASS-USER-01 ← C1
- PASS-USER-02 ← C1
- PASS-USER-03 ← C7
- PASS-USER-04 ← C57
- PASS-USER-05 ← C58
- PASS-USER-06 ← C61
- PASS-USER-07 ← C62
- PASS-USER-08 ← C63
- PASS-USER-10 ← C67
- PASS-USER-11 ← C68
- PASS-USER-12 ← C74
- PASS-USER-13 ← C72
- PASS-USER-14 ← C73
- PASS-USER-17 ← C68
- PASS-BEING-01 ← C51
- PASS-BEING-02 ← C52
- PASS-BEING-03 ← C53
- PASS-BEING-04 ← C54
- PASS-BEING-05 ← C64
- PASS-BEING-06 ← C65
- PASS-BEING-07 ← C59
- PASS-BEING-08 ← C56
- PASS-BEING-09 ← C23

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| NO-PASSING ZONE | NO-PASSING ZONE |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| CYCLIST | CYCLIST |
| RACE | (no gold equivalent) |
