# Semantic match: tx_turning_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 55 covered, 5 partial, 0 missing |
| Extracted rules (81) | 58 match, 0 conflict, 0 duplicate, 19 out of scope, 4 extra |

## Partial gold rules (5)

- **TURN-SIG-10** (strength; strength): C35 says "MAY turn left" when green shows; gold says "MUST NOT turn left, UNLESS a green signal" is shown.
  - gold: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
  - C35 (TURN-LIGHT-12): WHEN a sign identifies a left-turn signal AND that signal shows green, the DRIVER MAY turn left as indicated by that signal, UNLESS a law enforcement officer directs otherwise.
- **TURN-PROC-06** (exception; conditions and exceptions): C2 adds "UNLESS signs or pavement markings direct a different lane choice"; gold has no exception.
  - gold: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
  - C2 (TURN-PREP-02): WHEN preparing to turn from a one-way road, the DRIVER MUST move into the lane closest to the intended turn well in advance, UNLESS signs or pavement markings direct a different lane choice.
- **TURN-RT-01** (exception; conditions and exceptions): C47 adds "UNLESS signs or markings designate a different permitted turning lane"; gold has no exception.
  - gold: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
  - C47 (TURN-RIGHT-01): WHEN a lane change is needed to prepare for a right turn, the DRIVER MUST signal the lane change well ahead of the turning point and move to the far right lane when it is safe, UNLESS signs or markings designate a different permitted turning lane being used for the turn.
- **TURN-RT-03** (exception; conditions and exceptions): C50 adds "UNLESS signs or markings direct a different turning path"; gold has no exception.
  - gold: WHEN making a right turn, the DRIVER MUST keep as close as possible to the right edge of the road, without swinging wide across the cross street.
  - C50 (TURN-RIGHT-04): WHEN making a right turn from the far right lane, the DRIVER MUST keep as close as possible to the right edge of the road, finishing in the right-hand lane rather than swinging wide, UNLESS signs or markings direct a different turning path.
- **TURN-LT-01** (exception; conditions and exceptions): C52 adds "UNLESS signs or markings designate a different permitted turning lane"; gold has no exception.
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C52 (TURN-LEFT-01): WHEN preparing for a left turn from a two-way road AND a lane change is needed, the DRIVER MUST signal the lane change well ahead of the turning point and move into the center lane when it is safe, UNLESS signs or markings designate a different permitted turning lane being used for the turn.

## Conflicting extracted rules (0)


## Missing gold rules (0)

None.

## Duplicates (0)

None.

## Out of scope (19)

- C12 (TURN-SIG-02): WHEN signaling a turn, the DRIVER MAY use turn signal lights or a hand and arm signal. — concerns choosing hand and arm signals, a human technique
- C14 (TURN-SIG-04): WHEN using a hand and arm signal for a left turn, the DRIVER MUST extend the left hand and arm well out of the driver's window horizontally to the left. — hand and arm signal position
- C15 (TURN-SIG-05): WHEN using a hand and arm signal for a right turn, the DRIVER MUST extend the left arm well out of the driver's window with the forearm pointing upward. — hand and arm signal position
- C18 (TURN-SIG-08): WHEN hand-signaling a turn at an intersection, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention, then use both hands on the wheel rather than holding the signal during the turn. — hand signalling and hands on the wheel
- C20 (TURN-ROW-02): WHEN turning onto a road, street or highway from a private road, alley, building or driveway, the DRIVER MUST stop before the sidewalk and yield the RIGHT OF WAY to all approaching vehicles and PEDESTRIANS. — entering a road from a driveway or alley is out of scope
- C22 (TURN-ROW-04): WHEN a turn crosses a PEDESTRIAN's path at an uncontrolled intersection, on a walk signal, or on a green light in the absence of a pedestrian signal, the DRIVER MUST yield the RIGHT OF WAY to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C23 (TURN-ROW-05): WHEN the light changes after a PEDESTRIAN has entered a crosswalk in the intended turning path, the DRIVER MUST continue to yield the RIGHT OF WAY to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C51 (TURN-RIGHT-05): WHEN making a right turn, the DRIVER MUST use both hands on the steering wheel. — hand position on the steering wheel
- C61 (TURN-ROUND-03): WHEN approaching a multi-lane ROUNDABOUT for an intended turn, the DRIVER MUST choose the entry lane according to the advance lane movement sign and keep that lane while driving in the circle. — roundabout entry lane choice is out of scope
- C62 (TURN-ROUND-04): WHEN a large vehicle needs more than one lane to turn around a ROUNDABOUT, the DRIVER MUST give the large vehicle space for its turn. — roundabout circulation is out of scope
- C64 (TURN-USER-02): WHEN approaching an intended turn alongside or behind a truck, the DRIVER MUST NOT cut in front of the truck to reach the turn. — cutting in front of a truck to reach a turn is out of scope
- C72 (TURN-CYCLE-03): WHEN signaling an intended right turn, the CYCLIST MUST point the left arm up or point the right arm horizontally to the right. — cyclist hand and arm signal
- C73 (TURN-CYCLE-04): WHEN intending to turn left, the CYCLIST MUST signal by pointing the left arm horizontally to the left. — cyclist hand and arm signal
- C74 (TURN-COND-01): WHEN a warning arrow indicates a sharp turn ahead, the DRIVER MUST slow down, keep right and do not pass through the turn. — turn means a bend in the road
- C75 (TURN-COND-02): WHEN the road is wet where the slippery-road warning sign is posted, the DRIVER MUST NOT turn suddenly. — turning means steering on a wet road
- C76 (TURN-COND-03): WHEN traveling on a road surface covered with loose gravel, the DRIVER MUST NOT make sharp turns. — sharp turns means steering on gravel
- C77 (TURN-COND-04): WHEN the warning sign shows a sharp right turn followed by a sharp left turn, the DRIVER MUST slow down, keep right and do not pass through the turns. — turns mean bends in the road
- C78 (TURN-COND-05): WHEN approaching a bridge marked with a warning to watch for ice, the DRIVER SHOULD slow down and avoid sharp or sudden steering movements. — about steering on an icy bridge
- C79 (TURN-COND-06): WHEN a turn warning sign has an advisory speed plaque, the DRIVER SHOULD NOT exceed the speed shown on the plaque while taking the indicated turn. — advisory speed for a bend in the road

## Extra (no gold equivalent) (4)

- C24 (TURN-LIGHT-01): WHEN a law enforcement officer is directing traffic at the intended turn, the DRIVER MUST obey the officer's directions even if they differ from the traffic signal or ordinarily applicable turning rule.
- C30 (TURN-LIGHT-07): WHEN preparing to turn on a steady green light, the DRIVER MUST watch for cars and PEDESTRIANS in the intersection, including drivers trying to cross before their light turns red.
- C60 (TURN-ROUND-02): WHEN approaching or turning out of a ROUNDABOUT, the DRIVER MUST observe traffic signs and pavement markings and look for CYCLISTS and PEDESTRIANS using the approach and exit crosswalks.
- C81 (TURN-COND-08): WHEN floodwater covers the road ahead, the DRIVER MUST turn around and choose an alternate route rather than driving into the water.

## Covered gold rules (55)

- TURN-SIG-01 ← C26
- TURN-SIG-02 ← C27
- TURN-SIG-03 ← C25
- TURN-SIG-04 ← C29
- TURN-SIG-05 ← C32, C19
- TURN-SIG-06 ← C28, C19
- TURN-SIG-07 ← C31
- TURN-SIG-08 ← C33
- TURN-SIG-09 ← C34
- TURN-SIG-11 ← C28
- TURN-SIGN-01 ← C37
- TURN-SIGN-02 ← C40
- TURN-SIGN-03 ← C41
- TURN-SIGN-04 ← C38
- TURN-SIGN-05 ← C39
- TURN-SIGN-06 ← C46
- TURN-SIGN-07 ← C42
- TURN-SIGN-08 ← C44
- TURN-SIGN-09 ← C45
- TURN-SIGN-10 ← C36, C21
- TURN-SIGN-11 ← C10
- TURN-SIGN-12 ← C21
- TURN-SIGN-13 ← C43
- TURN-PROC-01 ← C3
- TURN-PROC-02 ← C4
- TURN-PROC-03 ← C5
- TURN-PROC-04 ← C5
- TURN-PROC-05 ← C6
- TURN-PROC-07 ← C7, C48, C53
- TURN-PROC-08 ← C8
- TURN-PROC-09 ← C9
- TURN-PROC-10 ← C9
- TURN-IND-01 ← C11
- TURN-IND-02 ← C13
- TURN-IND-03 ← C17
- TURN-IND-04 ← C16
- TURN-IND-05 ← C59
- TURN-RT-02 ← C49, C1
- TURN-LT-02 ← C54
- TURN-LT-03 ← C54
- TURN-LT-04 ← C19
- TURN-LT-05 ← C55
- TURN-LT-06 ← C56
- TURN-LT-07 ← C57
- TURN-LT-08 ← C58
- TURN-USER-01 ← C65
- TURN-USER-02 ← C65
- TURN-USER-03 ← C66
- TURN-USER-04 ← C67, C68
- TURN-USER-05 ← C67
- TURN-USER-06 ← C69
- TURN-USER-07 ← C63
- TURN-USER-08 ← C71
- TURN-USER-09 ← C70
- TURN-COND-01 ← C80

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| RIGHT OF WAY | RIGHT-OF-WAY |
| BLIND SPOT | (no gold equivalent) |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
