# Semantic match: tx_overtaking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 49 covered, 6 partial, 3 missing |
| Extracted rules (70) | 55 match, 0 conflict, 0 duplicate, 3 out of scope, 12 extra |

## Partial gold rules (6)

- **PASS-GEN-09** (condition; conditions and exceptions): C18 applies to any "highway lane" with an added "UNLESS specific lane instructions"; gold is limited to "multi-lane FREEWAY".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C18 (PASS-LANE-04): WHEN choosing a highway lane to pass another vehicle, the PASSER MUST use a middle or left lane, UNLESS specific lane instructions indicate otherwise.
- **PASS-LOC-05** (action; faithfulness): C2 only bans using the lane "to PASS"; gold also bans using it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C2 (PASS-LOC-02): WHEN the center lane is designated for left turns only, the DRIVER MUST NOT use that lane to PASS another vehicle.
- **PASS-SIDE-01** (strength; strength): C32/C33 say "MAY pass on the right"; gold says "MAY ONLY pass on the right", forbidding it otherwise.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C32 (PASS-SIDE-01): WHEN the two-way road is wide enough for two or more lanes in each direction AND it is clear of parked vehicles and other lane obstructions AND passing on the right is safe, the PASSER MAY pass on the right.
  - C33 (PASS-SIDE-02): WHEN on a one-way road AND passing on the right is safe, the PASSER MAY pass on the right.
- **PASS-USER-15** (action; faithfulness): C50 omits the "less than 5 mph" low-limit case and officer exception for non-emergency service vehicles; gold applies both to every SERVICE VEHICLE.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C45 (PASS-EMER-04): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if there are two or more lanes traveling in the direction of the emergency vehicle, or slow to no more than the posted limit minus 20 mph if the limit is at least 25 mph and to less than 5 mph if the limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C50 (PASS-STOP-04): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle, or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, where the handbook lists a move-over option and multiple lanes travel in the same direction, move out of the closest lane.
- **PASS-USER-16** (action; faithfulness): C50 omits the "less than 5 mph" low-limit case and officer exception for non-emergency service vehicles; gold applies both to every SERVICE VEHICLE.
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C45 (PASS-EMER-04): WHEN approaching a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if there are two or more lanes traveling in the direction of the emergency vehicle, or slow to no more than the posted limit minus 20 mph if the limit is at least 25 mph and to less than 5 mph if the limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C50 (PASS-STOP-04): WHEN approaching a tow truck, utility service vehicle, Texas Department of Transportation vehicle, or other highway construction or maintenance vehicle stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or, where the handbook lists a move-over option and multiple lanes travel in the same direction, move out of the closest lane.
- **PASS-BEING-10** (strength; strength): C60 says truck driver "MUST signal"; gold says "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C60 (PASS-TRUCK-09): WHEN returning to the overtaken vehicle's lane after passing, the DRIVER of a large truck or truck-tractor combination MUST signal before returning.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (0)

None.

## Out of scope (3)

- C13 (PASS-MARK-05): WHEN a solid yellow line marks the left edge of the roadway, the PASSER MUST NOT drive to the left of the line. — left-edge yellow line marking, put out of scope by scope notes
- C14 (PASS-MARK-06): WHEN double solid white lines mark the boundary between the driver's lane and the lane to be entered, the PASSER MUST NOT cross the double solid white lines. — double white lines between same-direction lanes, out of scope per notes
- C16 (PASS-LANE-02): WHEN driving slower than other vehicles AND a slower-traffic-keep-right sign applies, the DRIVER MUST stay in the right-hand lane. — Slower Traffic Keep Right lane choice, out of scope per notes

## Extra (no gold equivalent) (12)

- C12 (PASS-MARK-04): WHEN a pass would involve crossing a single solid white line AND crossing it can be avoided, the PASSER SHOULD NOT cross the line.
- C15 (PASS-LANE-01): WHEN on a road with three or more lanes traveling in the same direction AND entering a lane from the right AND another vehicle is entering that same lane from the left, the PASSER MUST YIELD to the vehicle entering from the left.
- C41 (PASS-BEING-06): WHEN on a public road AND another vehicle is attempting to pass, the DRIVER MUST NOT participate in a race to prevent the other vehicle from passing.
- C42 (PASS-EMER-01): WHEN an emergency vehicle is approaching to pass with a siren sounding, a bell sounding, or a red light flashing, the DRIVER MUST YIELD to the emergency vehicle.
- C43 (PASS-EMER-02): WHEN an emergency vehicle is approaching to pass with a siren sounding, a bell sounding, or a red light flashing AND traffic allows pulling over, the DRIVER MUST pull to the right edge of the road and stop, UNLESS the driver is in the roundabout circle.
- C44 (PASS-EMER-03): WHEN an emergency vehicle is approaching to pass with a siren sounding, a bell sounding, or a red light flashing AND the driver cannot pull over to the right, the DRIVER MUST slow down and leave a clear path for the emergency vehicle.
- C46 (PASS-EMER-05): WHEN in a roundabout circle AND yielding to an emergency vehicle coming past, the DRIVER MUST clear the circle without stopping for the emergency vehicle and then pull over.
- C49 (PASS-STOP-03): WHEN passing near a school bus, the DRIVER MUST drive with care.
- C64 (PASS-USER-01): WHEN about to enter or leave a lane of traffic to pass, the PASSER MUST make a visual check for motorcycles in the mirrors and blind spots.
- C66 (PASS-USER-03): WHEN passing a MOTORCYCLIST who may need to react to changing weather, road, or traffic conditions, the PASSER MUST expect and allow room for sudden speed changes or movement within the motorcyclist's lane.
- C67 (PASS-USER-04): WHEN approaching bicycle traffic from behind AND preparing to turn right, the DRIVER of a motor vehicle SHOULD slow down and merge with the bicycle traffic for a safe right turn rather than turning directly across its path.
- C69 (PASS-CYCLE-01): WHEN passing another vehicle OR being passed by another vehicle, the CYCLIST MUST follow the traffic duties that apply to drivers in that situation, UNLESS a duty by its nature cannot apply to a person riding a bicycle.

## Covered gold rules (49)

- PASS-GEN-02 ← C21
- PASS-GEN-03 ← C20
- PASS-GEN-04 ← C22
- PASS-GEN-05 ← C23
- PASS-GEN-06 ← C31
- PASS-GEN-07 ← C3
- PASS-GEN-08 ← C17
- PASS-PROC-01 ← C24
- PASS-PROC-02 ← C25
- PASS-PROC-03 ← C20
- PASS-PROC-04 ← C26
- PASS-PROC-05 ← C27
- PASS-PROC-06 ← C28, C29
- PASS-PROC-07 ← C20, C29, C30
- PASS-LOC-01 ← C4
- PASS-LOC-02 ← C5
- PASS-LOC-03 ← C6
- PASS-LOC-04 ← C7
- PASS-MARK-01 ← C11
- PASS-MARK-02 ← C9, C10
- PASS-MARK-03 ← C10
- PASS-SIGN-01 ← C1
- PASS-SIGN-02 ← C8
- PASS-SIDE-02 ← C34
- PASS-SIDE-03 ← C35
- PASS-USER-01 ← C47
- PASS-USER-02 ← C48
- PASS-USER-03 ← C51
- PASS-USER-04 ← C52
- PASS-USER-05 ← C53
- PASS-USER-06 ← C55
- PASS-USER-07 ← C56
- PASS-USER-08 ← C57
- PASS-USER-09 ← C63
- PASS-USER-10 ← C61
- PASS-USER-11 ← C62
- PASS-USER-12 ← C68
- PASS-USER-13 ← C65
- PASS-USER-14 ← C70
- PASS-USER-17 ← C62
- PASS-BEING-01 ← C36
- PASS-BEING-02 ← C37
- PASS-BEING-03 ← C38
- PASS-BEING-04 ← C39
- PASS-BEING-05 ← C58
- PASS-BEING-06 ← C59
- PASS-BEING-07 ← C54
- PASS-BEING-08 ← C40
- PASS-BEING-09 ← C19

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| NO-PASSING ZONE | NO-PASSING ZONE |
| YIELD | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| CYCLIST | CYCLIST |
| MOTORCYCLIST | (no gold equivalent) |
