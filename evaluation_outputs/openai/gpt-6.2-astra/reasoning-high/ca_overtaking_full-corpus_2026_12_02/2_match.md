# Semantic match: ca_overtaking_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 46 covered, 6 partial, 0 missing |
| Extracted rules (60) | 50 match, 0 conflict, 0 duplicate, 3 out of scope, 7 extra |

## Partial gold rules (6)

- **PASS-MARK-02** (condition; conditions and exceptions): C2 only forbids crossing "to pass"; gold requires staying right of double yellow lines generally, with listed exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C2 (PASS-MARK-02): WHEN double solid yellow lines separate the PASSER from the proposed passing path, the PASSER MUST NOT cross the lines to pass.
- **PASS-SIDE-01** (condition; conditions and exceptions): C23 omits the case "overtaking a LIGHT RAIL VEHICLE" from the cases where passing on the right is allowed.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C23 (PASS-SIDE-01): WHEN on an open highway with two or more lanes going in the PASSER's direction OR the driver ahead is turning left and the PASSER can safely pass on the right OR on a one-way street, the PASSER MAY ONLY pass on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C35 says "MUST pass on its left" without gold's exception "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C35 (PASS-LRG-04): WHEN passing a large vehicle or truck, the PASSER MUST pass on its left, spend no longer than needed beside it, and move ahead of it after passing.
- **PASS-USER-11** (exception; conditions and exceptions): C52 adds "UNLESS there is a steady flow of oncoming vehicles"; gold has no exception.
  - gold: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
  - C52 (PASS-BIKE-10): WHEN on a two-lane road with an oncoming vehicle to the left and a CYCLIST ahead to the right, the PASSER MUST slow down and let the oncoming vehicle pass before moving left to pass the CYCLIST with at least three feet of clearance, UNLESS there is a steady flow of oncoming vehicles.
- **PASS-USER-13** (condition; conditions and exceptions): C45 applies "before passing"; gold applies to a BICYCLIST "who is not able to be passed".
  - gold: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
  - C45 (PASS-BIKE-03): WHEN following a CYCLIST in a travel lane before passing, the DRIVER SHOULD follow at a safe distance.
- **PASS-BEING-02** (condition; conditions and exceptions): C25 lacks gold's condition "the DRIVER is slower than the cars behind"; applies whenever cars are behind.
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C25 (PASS-BEING-01): WHEN on a two-lane road with a TURNOUT and cars behind to let pass, the DRIVER MUST merge into the TURNOUT to let them pass.

## Conflicting extracted rules (0)


## Missing gold rules (0)

None.

## Duplicates (0)

None.

## Out of scope (3)

- C13 (PASS-GEN-06): WHEN alongside another vehicle in its driver's BLIND SPOT, the PASSER MUST NOT stay in that BLIND SPOT. — about lingering in another vehicle's blind spot, not passing
- C28 (PASS-BEING-04): WHEN driving slower than other traffic where a Slower Traffic Keep Right sign is posted, the DRIVER MUST keep right. — slower traffic keeping right is out of scope
- C30 (PASS-BEING-06): WHEN choosing to drive slower than other traffic, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope

## Extra (no gold equivalent) (7)

- C3 (PASS-MARK-03): WHEN two sets of solid double yellow lines are spaced two or more feet apart, the PASSER MUST NOT drive on or over the barrier to pass, UNLESS crossing at a designated opening.
- C14 (PASS-PROC-01): WHEN preparing to change lanes on a freeway to pass or return after passing, the PASSER SHOULD signal at least five seconds before changing lanes.
- C15 (PASS-PROC-02): WHEN about to change lanes to pass or to return after passing, the PASSER MUST signal, check the mirrors and traffic behind and beside the vehicle, and look over the shoulder toward the intended lane to check BLIND SPOT areas for vehicles, motorcycles, and bicycles and verify there is enough space without drifting into the lane.
- C36 (PASS-LRG-05): WHEN judging a pass near a large vehicle or truck, the PASSER MUST NOT underestimate its size or speed.
- C40 (PASS-MOTO-01): WHEN sharing the road with a motorcycle, the DRIVER MUST give the motorcycle the full lane whenever possible.
- C50 (PASS-BIKE-08): WHEN preparing to turn where a CYCLIST is riding along the curb or in the bike lane, the DRIVER MUST merge safely behind the CYCLIST rather than pass and merge in front to turn.
- C58 (PASS-BUS-01): WHEN approaching a school bus flashing yellow lights in preparation to stop, the DRIVER MUST slow down and prepare to stop.

## Covered gold rules (46)

- PASS-GEN-01 ← C9
- PASS-GEN-02 ← C10
- PASS-GEN-03 ← C11
- PASS-GEN-04 ← C12
- PASS-GEN-05 ← C8
- PASS-MARK-01 ← C1
- PASS-MARK-03 ← C4
- PASS-MARK-04 ← C5
- PASS-LOC-01 ← C17
- PASS-LOC-02 ← C18
- PASS-LOC-03 ← C19
- PASS-LOC-04 ← C22
- PASS-LOC-05 ← C21
- PASS-LOC-06 ← C6
- PASS-LOC-07 ← C7
- PASS-PROC-01 ← C16
- PASS-PROC-02 ← C20
- PASS-SIDE-02 ← C24
- PASS-USER-01 ← C33
- PASS-USER-03 ← C35
- PASS-USER-04 ← C38
- PASS-USER-05 ← C39
- PASS-USER-06 ← C41
- PASS-USER-07 ← C47
- PASS-USER-08 ← C48, C43
- PASS-USER-09 ← C49
- PASS-USER-10 ← C51
- PASS-USER-12 ← C53
- PASS-USER-14 ← C44
- PASS-USER-15 ← C57
- PASS-USER-16 ← C55
- PASS-USER-17 ← C56
- PASS-USER-18 ← C37
- PASS-USER-19 ← C43, C47
- PASS-USER-20 ← C59
- PASS-USER-21 ← C32, C34
- PASS-COND-01 ← C60
- PASS-BEING-01 ← C27
- PASS-BEING-03 ← C26
- PASS-BEING-04 ← C29
- PASS-BEING-05 ← C31
- PASS-BEING-06 ← C42
- PASS-BEING-07 ← C46
- PASS-BEING-08 ← C54
- PASS-BEING-09 ← C54
- PASS-BEING-10 ← C27, C42

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | BICYCLIST |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BLIND SPOT | (no gold equivalent) |
| TURNOUT | TURNOUT |
| ROUNDABOUT | ROUNDABOUT |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
