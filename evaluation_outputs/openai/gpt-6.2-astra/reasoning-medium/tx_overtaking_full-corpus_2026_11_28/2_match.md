# Semantic match: tx_overtaking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 46 covered, 9 partial, 3 missing |
| Extracted rules (48) | 45 match, 0 conflict, 0 duplicate, 2 out of scope, 1 extra |

## Partial gold rules (9)

- **PASS-GEN-09** (condition; scope): C20 applies "on a multilane highway"; gold limits it to "a multi-lane FREEWAY".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C20 (PASS-PROC-09): WHEN passing on a multilane highway, the PASSER MUST use the middle or left lane in accordance with specific lane instructions.
- **PASS-LOC-05** (action; faithfulness): C4 only forbids using the center lane "to PASS"; gold also forbids it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C4 (PASS-LOC-04): WHEN the center lane is designated for left turns only, the PASSER MUST NOT use the center lane to PASS.
- **PASS-MARK-02** (condition; conditions and exceptions): C1 bans crossing only for "solid yellow center line"; gold also bans it when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C1 (PASS-LOC-01): WHEN a no-passing zone is indicated by a sign or by a solid yellow center line on the PASSER's side, the PASSER MUST NOT PASS using the left side of the road.
- **PASS-USER-09** (condition; scope): C44 covers only "passing a truck"; gold applies "ahead of a TRUCK or bus".
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C44 (PASS-TRUCK-11): WHEN passing a truck to reach an exit, turn or single-lane construction zone, the PASSER MUST NOT cut in front of the truck.
- **PASS-USER-13** (condition; conditions and exceptions): C45 applies "when passing a motorcycle"; gold applies whenever "near a MOTORCYCLE in a traffic lane".
  - gold: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
  - C45 (PASS-USER-01): WHEN passing a motorcycle, the PASSER MUST NOT share the motorcycle's lane.
- **PASS-USER-15** (condition; scope): C31 gives the under-25-mph "below 5 mph" branch only "for a stopped emergency vehicle"; gold applies it to every SERVICE VEHICLE.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C31 (PASS-ROAD-01): WHEN approaching a PROTECTED ROADSIDE VEHICLE, the DRIVER MUST move out of the closest lane if there are multiple lanes in the same direction or slow to 20 mph below the posted limit, using a speed below 5 mph for a stopped emergency vehicle where the posted limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
- **PASS-USER-16** (condition; scope): C31 gives the under-25-mph "below 5 mph" branch only "for a stopped emergency vehicle"; gold applies it to every SERVICE VEHICLE.
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C31 (PASS-ROAD-01): WHEN approaching a PROTECTED ROADSIDE VEHICLE, the DRIVER MUST move out of the closest lane if there are multiple lanes in the same direction or slow to 20 mph below the posted limit, using a speed below 5 mph for a stopped emergency vehicle where the posted limit is below 25 mph, UNLESS a law enforcement officer directs otherwise.
- **PASS-BEING-09** (condition; scope): C27 applies "on a highway"; gold limits it to "driving on a FREEWAY".
  - gold: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
  - C27 (PASS-BEING-04): WHEN traveling on a highway outside the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to PASS.
- **PASS-BEING-10** (strength; strength): C41 says truck driver "MUST signal"; gold says "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C41 (PASS-TRUCK-08): WHEN returning to the overtaken vehicle's lane after passing, the DRIVER of a large truck MUST signal before changing lanes.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (0)

None.

## Out of scope (2)

- C24 (PASS-BEING-01): WHEN driving slower than other traffic where a slower-traffic-keep-right sign is posted, the DRIVER MUST stay in the right-hand lane. — slower-traffic-keep-right lane choice not tied to passing; scope notes exclude it
- C32 (PASS-ROAD-02): WHEN unable to park off a highway outside a business or residential district, the DRIVER MUST leave plenty of room for others to PASS and ensure the parked vehicle is visible for at least 200 feet from each direction. — leaving a vehicle standing on a highway so others can pass; scope notes exclude it

## Extra (no gold equivalent) (1)

- C48 (PASS-USER-04): WHEN approaching a bicycle in a lane marked with a bicycle and chevrons, the PASSER SHOULD take account of the cyclist's lateral position and PASS only when safe.

## Covered gold rules (46)

- PASS-GEN-02 ← C12
- PASS-GEN-03 ← C13
- PASS-GEN-04 ← C14
- PASS-GEN-05 ← C15
- PASS-GEN-06 ← C19
- PASS-GEN-07 ← C11
- PASS-GEN-08 ← C3
- PASS-PROC-01 ← C16
- PASS-PROC-02 ← C16
- PASS-PROC-03 ← C16
- PASS-PROC-04 ← C17
- PASS-PROC-05 ← C17
- PASS-PROC-06 ← C18
- PASS-PROC-07 ← C18, C13
- PASS-LOC-01 ← C7
- PASS-LOC-02 ← C8
- PASS-LOC-03 ← C9
- PASS-LOC-04 ← C10
- PASS-MARK-01 ← C5
- PASS-MARK-03 ← C6
- PASS-SIGN-01 ← C1
- PASS-SIGN-02 ← C2
- PASS-SIDE-01 ← C21
- PASS-SIDE-02 ← C21, C22
- PASS-SIDE-03 ← C23
- PASS-USER-01 ← C29
- PASS-USER-02 ← C30
- PASS-USER-03 ← C33
- PASS-USER-04 ← C34
- PASS-USER-05 ← C35
- PASS-USER-06 ← C37
- PASS-USER-07 ← C38
- PASS-USER-08 ← C38
- PASS-USER-10 ← C42
- PASS-USER-11 ← C43
- PASS-USER-12 ← C47
- PASS-USER-14 ← C46
- PASS-USER-17 ← C43
- PASS-BEING-01 ← C25, C39
- PASS-BEING-02 ← C25
- PASS-BEING-03 ← C26
- PASS-BEING-04 ← C25
- PASS-BEING-05 ← C39
- PASS-BEING-06 ← C40
- PASS-BEING-07 ← C36
- PASS-BEING-08 ← C28

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| PROTECTED ROADSIDE VEHICLE | SERVICE VEHICLE |
