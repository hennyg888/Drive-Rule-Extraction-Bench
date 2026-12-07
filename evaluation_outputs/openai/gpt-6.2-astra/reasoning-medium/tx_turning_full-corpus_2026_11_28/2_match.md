# Semantic match: tx_turning_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 53 covered, 7 partial, 0 missing |
| Extracted rules (77) | 52 match, 0 conflict, 0 duplicate, 21 out of scope, 4 extra |

## Partial gold rules (7)

- **TURN-SIG-10** (strength; strength): C26 only says "MAY make the indicated left TURN" on green; gold says "MUST NOT turn left, UNLESS a green signal".
  - gold: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
  - C26 (TURN-CTRL-10): WHEN a sign identifies a left-turn signal AND that signal shows green AND it is safe to turn, the DRIVER MAY make the indicated left TURN, UNLESS a law enforcement officer directing traffic instructs otherwise.
- **TURN-SIGN-07** (condition; conditions and exceptions): C33 applies only to "double solid white pavement lines"; gold also applies when a "Do Not Cross Double White Line" sign is posted.
  - gold: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
  - C33 (TURN-LANE-07): WHEN a TURN would cross double solid white pavement lines, the DRIVER MUST NOT turn across the lines.
- **TURN-SIGN-10** (condition; conditions and exceptions): C27 is triggered by "the street that ends at a T-intersection"; gold is triggered by the "yellow sign with a double-headed horizontal arrow".
  - gold: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
  - C27 (TURN-LANE-01): WHEN approaching a through street from the street that ends at a T-intersection, the DRIVER MUST stop and YIELD to vehicles on the through street before turning left or right.
- **TURN-PROC-04** (strength; strength): C5 says "MUST ... moving into it sooner as traffic speed increases"; gold says "SHOULD move into the proper lane sooner".
  - gold: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
  - C5 (TURN-PREP-05): WHEN preparing for a TURN, the DRIVER MUST move into the proper lane as soon as possible, moving into it sooner as traffic speed increases.
- **TURN-RT-01** (exception; conditions and exceptions): C38 adds "UNLESS signs or markings designate another lane"; gold has no exception to moving "into the far right lane".
  - gold: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
  - C38 (TURN-RIGHT-01): WHEN changing lanes in preparation for a right TURN, the DRIVER MUST signal the lane change well ahead of the turning point and move into the far right lane when safe, UNLESS signs or markings designate another lane for the TURN.
- **TURN-USER-06** (action; faithfulness): C62 says "MUST YIELD to the CYCLIST"; gold says "MUST look out for oncoming CYCLISTS".
  - gold: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
  - C62 (TURN-USER-13): WHEN turning left across the path of an oncoming CYCLIST, the DRIVER MUST YIELD to the CYCLIST before turning.
- **TURN-COND-01** (strength; strength): C77 says "MUST start slowing down"; gold says "SHOULD take precautions and start slowing down".
  - gold: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.
  - C77 (TURN-COND-07): WHEN approaching a TURN in winter driving conditions, the DRIVER MUST start slowing down before reaching the TURN and watch for ice on bridges and snow in shaded areas.

## Conflicting extracted rules (0)


## Missing gold rules (0)

None.

## Duplicates (0)

None.

## Out of scope (21)

- C11 (TURN-SIG-02): WHEN signaling a TURN, the DRIVER MAY use turn signal lights or a hand and arm signal. — permits hand and arm signals, a human technique
- C12 (TURN-SIG-03): WHEN using a hand signal for a left TURN, the DRIVER MUST extend the left hand and arm well out of the window horizontally to the left. — hand and arm signal
- C13 (TURN-SIG-04): WHEN using a hand signal for a right TURN, the DRIVER MUST extend the left arm well out of the window with the forearm and hand pointing up. — hand and arm signal
- C16 (TURN-SIG-07): WHEN approaching an intersection using a hand signal for a TURN, the DRIVER MUST hold the signal until close enough for others to know the intended TURN, then use both hands on the wheel instead of holding the signal during the TURN. — hand signal and hands on the wheel
- C41 (TURN-RIGHT-04): WHEN making a right TURN, the DRIVER MUST turn with both hands on the steering wheel. — hand positions on the wheel
- C50 (TURN-USER-01): WHEN turning onto a road, street or highway from a private road, alley, building or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and PEDESTRIANS. — entering a road from a driveway or alley is out of scope
- C51 (TURN-USER-02): WHEN turning across a crosswalk at an intersection with no signs or signals controlling pedestrian entry, the DRIVER MUST YIELD to PEDESTRIANS crossing there. — pedestrians' right of way at crosswalks is out of scope
- C52 (TURN-USER-03): WHEN a TURN crosses the path of a PEDESTRIAN with a walk indication or with a green light where there is no pedestrian signal, the DRIVER MUST YIELD to the PEDESTRIAN, including if the light changes after the PEDESTRIAN has entered the crosswalk. — pedestrians' right of way at crosswalks is out of scope
- C55 (TURN-USER-06): WHEN trying to reach a turning point with a truck ahead, the DRIVER MUST NOT cut into the space immediately in front of the truck to make the TURN. — cutting in front of a truck to reach a turn is out of scope
- C63 (TURN-USER-14): WHEN signaling a right TURN, the CYCLIST MUST point the left arm up or the right arm horizontally to the right. — cyclist hand and arm signal
- C64 (TURN-USER-15): WHEN preparing to make a left TURN, the CYCLIST MUST signal by pointing the left arm horizontally to the left. — cyclist hand and arm signal
- C65 (TURN-CIRC-01): WHEN approaching a multi-lane ROUNDABOUT, the DRIVER MUST choose the entry lane for the intended movement using the advance lane movement sign and pavement arrows. — roundabout entry lane is out of scope
- C66 (TURN-CIRC-02): WHEN approaching a ROUNDABOUT to change direction, the DRIVER MUST slow down, observe posted advisory speeds, YIELD to traffic in the circle and enter counterclockwise when there is an acceptable GAP. — roundabout entry and circulation is out of scope
- C69 (TURN-CIRC-05): WHEN circulating in a multi-lane ROUNDABOUT to reach an exit, the DRIVER MUST NOT change lanes within the circle. — roundabout circulation is out of scope
- C70 (TURN-CIRC-06): WHEN a large vehicle needs more than one lane to travel around a ROUNDABOUT, the DRIVER MUST give it space to make the maneuver. — roundabout circulation is out of scope
- C71 (TURN-COND-01): WHEN a warning arrow indicates a sharp turn, a gradual curve, reverse curves or successive sharp turns ahead, the DRIVER MUST slow down, keep right and refrain from passing through the indicated change of direction. — turn meaning a bend in the road
- C72 (TURN-COND-02): WHEN a winding-road sign warns of repeated changes of direction ahead, the DRIVER MUST drive slowly and carefully without passing. — winding road, bends not turns
- C73 (TURN-COND-03): WHEN the road is wet where a slippery-road warning sign is posted, the DRIVER MUST NOT turn suddenly. — turning meaning steering on wet road
- C74 (TURN-COND-04): WHEN turning on a road surface covered with loose gravel, the DRIVER MUST drive slowly enough to keep complete control and avoid sharp turns or sudden braking. — steering on gravel, not a turn
- C75 (TURN-COND-05): WHEN approaching a bridge marked with a watch-for-ice warning, the DRIVER SHOULD slow down and avoid sharp or sudden steering movements and sudden braking. — steering on icy bridge, not a turn
- C76 (TURN-COND-06): WHEN a turn or curve warning arrow has an advisory speed plaque, the DRIVER SHOULD NOT exceed the indicated advisory speed through the turn or curve. — advisory speed through road bends

## Extra (no gold equivalent) (4)

- C17 (TURN-CTRL-01): WHEN signs or signals control a TURN at an intersection, the DRIVER MUST obey the applicable signs and signals, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C22 (TURN-CTRL-06): WHEN preparing to turn on a steady green light, the DRIVER MUST watch for cars and PEDESTRIANS in the intersection, including drivers racing across before a red light.
- C53 (TURN-USER-04): WHEN the vehicle ahead is preparing to turn left AND conditions permit safe passing on a paved shoulder, the DRIVER MAY pass on the right using the paved shoulder without leaving the paved portion of the highway.
- C68 (TURN-CIRC-04): WHEN approaching a ROUNDABOUT or turning out of it, the DRIVER MUST look for CYCLISTS and PEDESTRIANS using the approach and exit crosswalks.

## Covered gold rules (53)

- TURN-SIG-01 ← C18
- TURN-SIG-02 ← C19
- TURN-SIG-03 ← C18, C19
- TURN-SIG-04 ← C21
- TURN-SIG-05 ← C42
- TURN-SIG-06 ← C42, C20
- TURN-SIG-07 ← C23
- TURN-SIG-08 ← C24
- TURN-SIG-09 ← C25
- TURN-SIG-11 ← C20
- TURN-SIGN-01 ← C28
- TURN-SIGN-02 ← C31
- TURN-SIGN-03 ← C32
- TURN-SIGN-04 ← C29
- TURN-SIGN-05 ← C30
- TURN-SIGN-06 ← C37
- TURN-SIGN-08 ← C35
- TURN-SIGN-09 ← C36
- TURN-SIGN-11 ← C9
- TURN-SIGN-12 ← C27
- TURN-SIGN-13 ← C34
- TURN-PROC-01 ← C3
- TURN-PROC-02 ← C4
- TURN-PROC-03 ← C5
- TURN-PROC-05 ← C6
- TURN-PROC-06 ← C2
- TURN-PROC-07 ← C7, C39, C44
- TURN-PROC-08 ← C7
- TURN-PROC-09 ← C8
- TURN-PROC-10 ← C8
- TURN-IND-01 ← C10
- TURN-IND-02 ← C10
- TURN-IND-03 ← C15
- TURN-IND-04 ← C14
- TURN-IND-05 ← C67
- TURN-RT-02 ← C1
- TURN-RT-03 ← C40
- TURN-LT-01 ← C43
- TURN-LT-02 ← C45
- TURN-LT-03 ← C45
- TURN-LT-04 ← C42
- TURN-LT-05 ← C46
- TURN-LT-06 ← C47
- TURN-LT-07 ← C48
- TURN-LT-08 ← C49
- TURN-USER-01 ← C56
- TURN-USER-02 ← C56
- TURN-USER-03 ← C57
- TURN-USER-04 ← C59
- TURN-USER-05 ← C60
- TURN-USER-07 ← C54
- TURN-USER-08 ← C61
- TURN-USER-09 ← C58

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| TURN | (no gold equivalent) |
| YIELD | YIELD |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| GAP | (no gold equivalent) |
