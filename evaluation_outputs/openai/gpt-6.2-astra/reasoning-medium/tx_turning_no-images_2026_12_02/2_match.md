# Semantic match: tx_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 54 covered, 4 partial, 2 missing |
| Extracted rules (63) | 47 match, 0 conflict, 0 duplicate, 13 out of scope, 3 extra |

## Partial gold rules (4)

- **TURN-SIGN-05** (action; faithfulness): C35 says only "MAY turn left"; gold says "MAY either turn left or go straight".
  - gold: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
  - C35 (TURN-MARK-04): WHEN in the optional-turn lane at a sign permitting two lanes to turn left, the DRIVER MAY turn left.
- **TURN-LT-01** (condition; conditions and exceptions): C14 applies "from a road with a center turn lane"; gold applies to any left turn "from a two-way street".
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C14 (TURN-PATH-04): WHEN preparing for a left turn from a road with a center turn lane, the DRIVER MUST signal the lane change well ahead of the turning point and move into the center lane when safe.
- **TURN-USER-05** (strength; strength): C50 says "SHOULD ... rather than turn directly across its path"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C50 (TURN-USER-07): WHEN preparing for a right turn alongside bicycle traffic, the DRIVER SHOULD slow down and merge with bicycle traffic rather than turn directly across its path.
- **TURN-COND-01** (strength; strength): C60 says "MUST take precautions"; gold says "SHOULD take precautions and start slowing down".
  - gold: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.
  - C60 (TURN-COND-05): WHEN approaching a turn in winter driving conditions, the DRIVER MUST take precautions for ice and start slowing down before reaching the turn.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.

## Duplicates (0)

None.

## Out of scope (13)

- C4 (TURN-PREP-04): WHEN using a hand signal from a car for a turn, the DRIVER MUST extend the hand and arm well out of the window, hold the signal until close enough for others to know the intention and use both hands on the wheel during the turn. — hand and arm signals and hand positions are human techniques
- C38 (TURN-MARK-07): WHEN an advisory speed sign gives the highest safe speed for the turn ahead, the DRIVER SHOULD NOT exceed the indicated speed around the turn. — 'turn' here is a bend in the road
- C44 (TURN-USER-01): WHEN turning onto a road from a private road, alley, building or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and PEDESTRIANs. — entering a road from a driveway or alley is out of scope
- C45 (TURN-USER-02): WHEN turning across a PEDESTRIAN's path at an uncontrolled intersection OR turning across the path of a PEDESTRIAN with a walk signal or, absent a pedestrian signal, a green light OR the light changes after the PEDESTRIAN has entered the crosswalk in the turn path, the DRIVER MUST YIELD to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C47 (TURN-USER-04): WHEN trying to reach a turn near a truck, the DRIVER MUST NOT cut in front of the truck to reach the turn. — cutting in front of a truck to reach a turn is out of scope
- C54 (TURN-BIKE-03): WHEN signaling a right turn, the CYCLIST MUST point the left arm up or the right arm horizontally. — hand and arm signals are human techniques
- C55 (TURN-BIKE-04): WHEN preparing to turn left, the CYCLIST MUST signal by pointing the left arm horizontally. — hand and arm signals are human techniques
- C56 (TURN-COND-01): WHEN a warning sign indicates a sharp right turn, successive sharp right and left turns, a right curve followed by a left curve, a gradual right curve or a sharp curve ahead, the DRIVER MUST slow down, keep right and refrain from passing. — 'turn' here is a bend in the road
- C57 (TURN-COND-02): WHEN driving on a wet road, the DRIVER MUST NOT turn suddenly. — 'turn' here means steering
- C58 (TURN-COND-03): WHEN the road surface is covered with loose gravel, the DRIVER MUST NOT make sharp turns. — 'turn' here means steering
- C59 (TURN-COND-04): WHEN approaching a bridge with a warning of hazardous ice conditions, the DRIVER SHOULD slow down and avoid sharp or sudden steering movements. — about steering on icy bridges, not turning
- C61 (TURN-COND-06): WHEN approaching a multi-lane ROUNDABOUT, the DRIVER MUST choose the entry lane using the advance lane movement sign and remain in that lane while in the circle. — roundabout entry lane is out of scope
- C63 (TURN-COND-08): WHEN a large vehicle needs more than one lane to travel around a ROUNDABOUT, the DRIVER MUST give the large vehicle space. — roundabout circulation is out of scope

## Extra (no gold equivalent) (3)

- C1 (TURN-PREP-01): WHEN approaching an intersection to turn, the DRIVER MUST use the proper lane, slow down and look both ways before entering.
- C3 (TURN-PREP-03): WHEN signaling a turn, the DRIVER MAY use turn signal lights or a hand and arm signal.
- C22 (TURN-SIG-01): WHEN turning at an intersection controlled by signs or signals, the DRIVER MUST obey the applicable signs and signals, UNLESS a law enforcement officer is directing traffic.

## Covered gold rules (54)

- TURN-SIG-01 ← C24
- TURN-SIG-02 ← C25
- TURN-SIG-03 ← C23
- TURN-SIG-04 ← C27
- TURN-SIG-05 ← C29
- TURN-SIG-06 ← C26
- TURN-SIG-07 ← C28
- TURN-SIG-08 ← C30
- TURN-SIG-09 ← C31
- TURN-SIG-10 ← C42
- TURN-SIG-11 ← C26
- TURN-SIGN-01 ← C33
- TURN-SIGN-02 ← C36
- TURN-SIGN-03 ← C37
- TURN-SIGN-04 ← C34
- TURN-SIGN-06 ← C43
- TURN-SIGN-07 ← C39
- TURN-SIGN-08 ← C40
- TURN-SIGN-09 ← C41
- TURN-SIGN-10 ← C32
- TURN-SIGN-11 ← C21
- TURN-SIGN-12 ← C32
- TURN-PROC-01 ← C6
- TURN-PROC-02 ← C7
- TURN-PROC-03 ← C8
- TURN-PROC-04 ← C8
- TURN-PROC-05 ← C8
- TURN-PROC-06 ← C11
- TURN-PROC-07 ← C9, C12, C15
- TURN-PROC-08 ← C9
- TURN-PROC-09 ← C10
- TURN-PROC-10 ← C10
- TURN-IND-01 ← C2
- TURN-IND-02 ← C2
- TURN-IND-03 ← C5
- TURN-IND-05 ← C62
- TURN-RT-01 ← C12
- TURN-RT-02 ← C13
- TURN-RT-03 ← C13
- TURN-LT-02 ← C16
- TURN-LT-03 ← C16
- TURN-LT-04 ← C16
- TURN-LT-05 ← C17
- TURN-LT-06 ← C18
- TURN-LT-07 ← C19
- TURN-LT-08 ← C20
- TURN-USER-01 ← C48
- TURN-USER-02 ← C48
- TURN-USER-03 ← C49
- TURN-USER-04 ← C50
- TURN-USER-06 ← C51
- TURN-USER-07 ← C46
- TURN-USER-08 ← C53
- TURN-USER-09 ← C52

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| ROUNDABOUT | (no gold equivalent) |
