# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 45 covered, 11 partial, 2 missing |
| Extracted rules (65) | 55 match, 0 conflict, 0 duplicate, 5 out of scope, 5 extra |

## Partial gold rules (11)

- **PASS-GEN-09** (condition; scope): C28 applies "on a highway with a middle or left lane"; gold limits it to "a multi-lane FREEWAY".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C28 (PASS-PROC-12): WHEN passing other vehicles on a highway with a middle or left lane available for that movement, the DRIVER MUST use a middle or left lane and observe specific lane-use instructions.
- **PASS-LOC-05** (action; faithfulness): C3 only forbids using the center lane "to OVERTAKE"; gold also forbids it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C3 (PASS-MARK-03): WHEN the center lane is designated for left turns only, the DRIVER MUST NOT use the center lane to OVERTAKE another vehicle.
- **PASS-MARK-01** (exception; conditions and exceptions): C4/C6 permit crossing a broken line when safe; gold adds "UNLESS a SOLID YELLOW LINE is on the PASSER's side".
  - gold: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
  - C4 (PASS-MARK-04): WHEN overtaking on a two-lane rural road with two-way traffic AND the yellow center line is broken AND it is safe to cross, the DRIVER MAY cross the broken yellow center line.
  - C6 (PASS-MARK-06): WHEN a broken or dashed line separates the current lane from the intended passing lane AND it is safe to cross, the DRIVER MAY cross the line to pass or change lanes.
- **PASS-SIGN-01** (condition; conditions and exceptions): C1 applies when "a regulatory sign prohibits passing"; gold also includes zones marked by a "'No Passing Zone' pennant" warning sign.
  - gold: WHEN in a NO-PASSING ZONE marked for the DRIVER's direction by a 'No Passing Zone' pennant sign or a 'Do Not Pass' sign, the DRIVER MUST NOT pass other vehicles.
  - C1 (PASS-MARK-01): WHEN a regulatory sign prohibits passing, the DRIVER MUST NOT OVERTAKE another vehicle.
- **PASS-SIDE-01** (strength; strength): C30/C31 say "MAY OVERTAKE on the right" in listed cases, C29 limits only to safety; gold says "MAY ONLY" in those cases.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C29 (PASS-SIDE-01): WHEN conditions permit passing on the right safely, the DRIVER MAY ONLY OVERTAKE another vehicle on the right.
  - C30 (PASS-SIDE-02): WHEN the road is clear of parked vehicles and other lane obstructions AND the road is wide enough for two or more lanes in each direction AND passing on the right is safe, the DRIVER MAY OVERTAKE another vehicle on the right.
  - C31 (PASS-SIDE-03): WHEN traveling on a one-way road AND passing on the right is safe, the DRIVER MAY OVERTAKE another vehicle on the right.
- **PASS-SIDE-02** (strength; strength): C32 says "MAY pass that vehicle on the paved shoulder"; gold says "MAY ONLY pass on a paved shoulder" in those cases.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C32 (PASS-SIDE-04): WHEN passing on the right is safe AND a paved shoulder is available AND the vehicle to be passed is slowing or stopped on the main traveled portion of the highway, disabled, or preparing to turn left, the DRIVER MAY pass that vehicle on the paved shoulder.
- **PASS-USER-13** (condition; conditions and exceptions): C60 applies only "WHEN overtaking a motorcycle"; gold applies "WHEN near a MOTORCYCLE in a traffic lane".
  - gold: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
  - C60 (PASS-USER-01): WHEN overtaking a motorcycle, the DRIVER of a motor vehicle MUST NOT attempt to share the motorcycle's lane instead of allowing the motorcyclist a full lane width.
- **PASS-USER-15** (exception; conditions and exceptions): C45 for tow/utility/TxDOT vehicles lacks "UNLESS a law enforcement officer directs otherwise" and the under-25-mph threshold that gold applies.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C43 (PASS-STOP-03): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if the highway has at least two lanes traveling in that direction, or slow to no more than the posted limit minus 20 mph if the limit is at least 25 mph or to less than 5 mph if the limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C45 (PASS-STOP-05): WHEN a tow truck, utility service vehicle, Texas Department of Transportation vehicle, or other highway construction or maintenance vehicle is stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the move-over option applies and the road has multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
- **PASS-USER-16** (exception; conditions and exceptions): C45 for tow/utility/TxDOT vehicles lacks "UNLESS a law enforcement officer directs otherwise" and the under-25-mph threshold that gold applies.
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C43 (PASS-STOP-03): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if the highway has at least two lanes traveling in that direction, or slow to no more than the posted limit minus 20 mph if the limit is at least 25 mph or to less than 5 mph if the limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C45 (PASS-STOP-05): WHEN a tow truck, utility service vehicle, Texas Department of Transportation vehicle, or other highway construction or maintenance vehicle is stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the move-over option applies and the road has multiple lanes traveling in the same direction, move out of the lane closest to the stopped vehicle.
- **PASS-BEING-09** (condition; scope): C39 applies "on a highway"; gold applies "on a FREEWAY".
  - gold: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
  - C39 (PASS-BEING-06): WHEN traveling on a highway in a lane other than the right lane used for slower traffic AND faster traffic may need to pass, the DRIVER SHOULD be prepared to move to another lane to let the faster traffic pass.
- **PASS-BEING-10** (strength; strength): C54 says the truck driver "MUST signal"; gold says "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C54 (PASS-TRUCK-08): WHEN returning to the original lane after passing another vehicle, the DRIVER of a large truck or truck-tractor combination MUST signal before returning to that lane.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (0)

None.

## Out of scope (5)

- C7 (PASS-MARK-07): WHEN a pass would cross a single solid white line, the DRIVER SHOULD NOT cross the line, UNLESS crossing it cannot be avoided. — white lane-line crossing marking, which scope notes exclude
- C8 (PASS-MARK-08): WHEN a solid yellow line marks the left edge of the road, the DRIVER MUST NOT drive to the left of the line to pass. — left-edge yellow line is excluded by scope notes
- C9 (PASS-MARK-09): WHEN a pass would cross double solid white lines, the DRIVER MUST NOT cross the lines. — double white lines are excluded by scope notes
- C34 (PASS-BEING-01): WHEN a regulatory sign directs slower traffic to use the right-hand lane AND traveling slower than other vehicles on the road, the DRIVER MUST stay in the right-hand lane. — slower-traffic-keep-right lane choice without passing, excluded by scope notes
- C44 (PASS-STOP-04): WHEN parking or leaving a vehicle standing on the paved part of a highway outside a business or residential district AND it is not possible to park off the road, the DRIVER MUST leave plenty of room for others to pass. — leaving a vehicle standing so others can pass is excluded by scope notes

## Extra (no gold equivalent) (5)

- C11 (PASS-LOC-02): WHEN signs or pavement markings prohibit driving on the left side of the road, the DRIVER MUST NOT drive on the left side of the road to pass.
- C42 (PASS-STOP-02): WHEN driving near a school bus, including when passing is permitted, the DRIVER SHOULD drive with care.
- C61 (PASS-USER-02): WHEN passing a motorcyclist who may need to react to changes in road, weather, or traffic conditions, the DRIVER MUST expect changes in the motorcyclist's speed or position and allow room for them.
- C63 (PASS-USER-04): WHEN preparing to turn right across the line of travel of bicycle traffic, the DRIVER of a motor vehicle SHOULD slow down and merge with the bicycle traffic for a safe right turn instead of turning directly across its path.
- C64 (PASS-USER-05): WHEN following a driver who appears distracted while preparing to pass, the DRIVER MUST give the distracted driver plenty of room and maintain a safe following distance.

## Covered gold rules (45)

- PASS-GEN-01 ← C17
- PASS-GEN-02 ← C17
- PASS-GEN-03 ← C18
- PASS-GEN-04 ← C19
- PASS-GEN-05 ← C20
- PASS-GEN-06 ← C26, C27
- PASS-GEN-07 ← C16
- PASS-GEN-08 ← C2
- PASS-PROC-01 ← C21
- PASS-PROC-02 ← C21
- PASS-PROC-03 ← C21
- PASS-PROC-04 ← C22
- PASS-PROC-05 ← C22
- PASS-PROC-06 ← C23, C24
- PASS-PROC-07 ← C25
- PASS-LOC-01 ← C12
- PASS-LOC-02 ← C13
- PASS-LOC-03 ← C14
- PASS-LOC-04 ← C15
- PASS-MARK-02 ← C5, C17
- PASS-MARK-03 ← C5
- PASS-SIGN-02 ← C10
- PASS-SIDE-03 ← C33
- PASS-USER-01 ← C41
- PASS-USER-02 ← C41
- PASS-USER-03 ← C46
- PASS-USER-04 ← C47
- PASS-USER-05 ← C48
- PASS-USER-06 ← C49
- PASS-USER-07 ← C50
- PASS-USER-08 ← C51
- PASS-USER-09 ← C57, C58
- PASS-USER-10 ← C55
- PASS-USER-11 ← C56
- PASS-USER-12 ← C65
- PASS-USER-14 ← C62
- PASS-USER-17 ← C56
- PASS-BEING-01 ← C35
- PASS-BEING-02 ← C36
- PASS-BEING-03 ← C37
- PASS-BEING-04 ← C38
- PASS-BEING-05 ← C52
- PASS-BEING-06 ← C53
- PASS-BEING-07 ← C59
- PASS-BEING-08 ← C40

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| OVERTAKE | PASS |
| BLIND SPOT | BLIND SPOT |
| YIELD | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| NO-PASSING ZONE | NO-PASSING ZONE |
