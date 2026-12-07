# Semantic match: tx_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 49 covered, 11 partial, 0 missing |
| Extracted rules (83) | 59 match, 0 conflict, 0 duplicate, 20 out of scope, 4 extra |

## Partial gold rules (11)

- **TURN-SIG-02** (strength; strength): C8 says "MAY ONLY turn left on a steady red light"; gold says "MAY turn left", a plain permission.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C8 (TURN-LIGHT-04): WHEN both the street being left and the street being entered are one-way AND the vehicle has stopped before the crosswalk or intersection and yielded to all PEDESTRIANS and other traffic lawfully using it, the DRIVER MAY ONLY turn left on a steady red light, UNLESS the turn is prohibited by law OR a law enforcement officer directs otherwise.
- **TURN-SIG-08** (condition; conditions and exceptions): C15 applies to any "green left-turn arrow"; gold requires a "Protected Left on Green Arrow" sign posted.
  - gold: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
  - C15 (TURN-LIGHT-11): WHEN facing a green left-turn arrow AND it is safe to enter the intersection, the DRIVER MAY proceed into the intersection to turn left, UNLESS a law enforcement officer directs otherwise.
- **TURN-SIG-10** (strength; strength): C17 says "MAY turn left" when green; gold says "MUST NOT turn left, UNLESS a green signal".
  - gold: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
  - C17 (TURN-LIGHT-13): WHEN a sign designates a green signal for a left turn AND that signal is green, the DRIVER MAY turn left subject to the applicable yielding rules, UNLESS a law enforcement officer directs otherwise.
- **TURN-SIGN-05** (action; faithfulness): C21 only says "MAY turn left from that lane"; gold says "MAY either turn left or go straight".
  - gold: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
  - C21 (TURN-SIGN-04): WHEN in the optional-turn lane at a sign permitting left turns from two lanes, the DRIVER MAY turn left from that lane.
- **TURN-SIGN-07** (strength; strength): For the sign case C27 says "SHOULD NOT turn across"; gold says "MUST NOT turn across the double white lines".
  - gold: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
  - C27 (TURN-LANE-01): WHEN a turn would cross double white lines, the DRIVER SHOULD NOT turn across the lines.
  - C31 (TURN-LANE-05): WHEN a turn would cross double solid white pavement lines, the DRIVER MUST NOT cross the lines to turn.
- **TURN-PROC-04** (strength; strength): C39 says "MUST ... moving into it sooner when traffic is moving faster"; gold says "SHOULD move into the proper lane sooner".
  - gold: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
  - C39 (TURN-PROC-03): WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible, moving into it sooner when traffic is moving faster.
- **TURN-PROC-06** (condition; conditions and exceptions): C30 narrows to "one-way road with lanes marked by broken white lines"; gold applies to any "one-way road".
  - gold: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
  - C30 (TURN-LANE-04): WHEN preparing to turn from a one-way road with lanes marked by broken white lines, the DRIVER MUST move into the lane closest to the intended turn well in advance of the turn.
- **TURN-RT-01** (exception; conditions and exceptions): C45 adds "UNLESS signs or pavement markings designate another lane"; gold has no exception to moving into the far right lane.
  - gold: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
  - C45 (TURN-RIGHT-01): WHEN changing lanes in preparation for a right turn, the DRIVER MUST signal the lane change well ahead of the turning point and move into the far right lane when it is safe, UNLESS signs or pavement markings designate another lane for the turn.
- **TURN-USER-05** (strength; strength): C78 says "SHOULD ... rather than turning directly across its path"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C78 (TURN-SHARE-07): WHEN preparing for a right turn across the path of bicycle traffic, the DRIVER SHOULD slow down and merge with the bicycle traffic rather than turning directly across its path.
- **TURN-USER-06** (action; faithfulness): C79 says "MUST YIELD to the CYCLIST"; gold says "MUST look out for oncoming CYCLISTS".
  - gold: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
  - C79 (TURN-SHARE-08): WHEN preparing to turn left across the path of an oncoming CYCLIST, the DRIVER MUST YIELD to the CYCLIST before turning.
- **TURN-COND-01** (strength; strength): C67 says "MUST start slowing down"; gold says "SHOULD take precautions and start slowing down".
  - gold: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.
  - C67 (TURN-ROAD-11): WHEN approaching a turn in winter driving conditions, the DRIVER MUST start slowing down before reaching the turn.

## Conflicting extracted rules (0)


## Missing gold rules (0)

None.

## Duplicates (0)

None.

## Out of scope (20)

- C2 (TURN-ROW-02): WHEN turning onto a road, street or highway from a private road, alley, building or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and PEDESTRIANS. — entering a road from a driveway or alley is out of scope
- C4 (TURN-ROW-04): WHEN turning across a pedestrian crossing at an uncontrolled intersection OR turning across the path of a PEDESTRIAN who has a walk signal OR turning across the path of a PEDESTRIAN who has a green light where there is no pedestrian control signal OR turning after the light changes while a PEDESTRIAN is already in the crosswalk, the DRIVER MUST YIELD to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C33 (TURN-SIG-02): WHEN signaling a turn, the DRIVER MAY use turn signal lights or a hand and arm signal. — concerns hand-and-arm signals, a human technique
- C34 (TURN-SIG-03): WHEN using a hand signal for a turn, the DRIVER MUST extend the hand and arm well out of the window, hold the signal until close enough to the intersection for others to know the intention, and release it before making the turn. — hand-and-arm signal technique
- C49 (TURN-RIGHT-05): WHEN steering through a turn, the DRIVER MUST use both hands on the wheel. — hand positions on the wheel are human technique
- C57 (TURN-ROAD-01): WHEN a warning sign indicates that the road curves right and then left, the DRIVER MUST slow down, keep right and refrain from passing. — about bends in the road, not turns
- C58 (TURN-ROAD-02): WHEN a warning sign indicates a sharp right turn ahead, the DRIVER MUST slow down, keep right and refrain from passing. — warning sign for a road bend, not a turn
- C59 (TURN-ROAD-03): WHEN a warning sign indicates a winding road ahead, the DRIVER MUST drive slowly and carefully without passing. — winding road, a bend not a turn
- C60 (TURN-ROAD-04): WHEN turning on a wet road, the DRIVER MUST NOT turn suddenly. — about steering on wet roads
- C61 (TURN-ROAD-05): WHEN a warning sign indicates a gradual right curve ahead, the DRIVER MUST slow down, keep right and refrain from passing. — road curve warning, not a turn
- C62 (TURN-ROAD-06): WHEN on a road surface covered with loose gravel, the DRIVER MUST NOT make sharp turns. — about steering on gravel
- C63 (TURN-ROAD-07): WHEN a warning sign indicates a sharp right turn followed by a sharp left turn, the DRIVER MUST slow down, keep right and refrain from passing. — road bend warning sign
- C64 (TURN-ROAD-08): WHEN a sign warns of a hazardous bridge condition caused by ice, the DRIVER SHOULD slow down and avoid sharp or sudden steering movements. — icy bridge steering, not turning
- C65 (TURN-ROAD-09): WHEN a warning sign indicates the road ahead curves sharply, the DRIVER MUST slow down, keep right and refrain from passing. — road curve warning sign
- C66 (TURN-ROAD-10): WHEN an advisory speed sign gives a speed for the curve or turn ahead, the DRIVER SHOULD NOT exceed the indicated speed around that curve or turn. — advisory speed for curves, a bend in the road
- C70 (TURN-CIRC-03): WHEN approaching a multi-lane MODERN ROUNDABOUT, the DRIVER MUST choose the correct entry lane using the advance lane movement sign and stay in lane while driving in the circle. — roundabout entry lane and circulation are out of scope
- C71 (TURN-CIRC-04): WHEN a large vehicle needs more than one lane to travel around a MODERN ROUNDABOUT, the DRIVER MUST give the large vehicle space. — roundabout circulation is out of scope
- C74 (TURN-SHARE-03): WHEN trying to reach a turn ahead of a truck, the DRIVER MUST NOT cut in front of the truck. — cutting in front of a truck is out of scope
- C82 (TURN-BIKE-03): WHEN signaling an intended right turn, the CYCLIST MUST point the left arm up or point the right arm horizontally. — hand-and-arm signals are human technique
- C83 (TURN-BIKE-04): WHEN preparing to turn left, the CYCLIST MUST signal the left turn by pointing the left arm horizontally. — hand-and-arm signals are human technique

## Extra (no gold equivalent) (4)

- C5 (TURN-LIGHT-01): WHEN a law enforcement officer is directing traffic at the intended turn, the DRIVER MUST follow the officer's direction even if it conflicts with the traffic signal or requires a movement ordinarily against the law.
- C12 (TURN-LIGHT-08): WHEN about to turn on a steady green light, the DRIVER MUST watch for cars and PEDESTRIANS in the intersection and for drivers racing across to beat a red light.
- C69 (TURN-CIRC-02): WHEN approaching or turning out of a MODERN ROUNDABOUT, the DRIVER MUST observe traffic signs and pavement markings and look for CYCLISTS and PEDESTRIANS using the approach or exit crosswalks.
- C72 (TURN-SHARE-01): WHEN the vehicle ahead is preparing to turn left AND passing on the right can be done safely, the DRIVER MAY pass that vehicle on a paved shoulder without leaving the paved portion of the highway.

## Covered gold rules (49)

- TURN-SIG-01 ← C7
- TURN-SIG-03 ← C6
- TURN-SIG-04 ← C11
- TURN-SIG-05 ← C14
- TURN-SIG-06 ← C10, C9
- TURN-SIG-07 ← C13
- TURN-SIG-09 ← C16
- TURN-SIG-11 ← C9
- TURN-SIGN-01 ← C19, C24
- TURN-SIGN-02 ← C22
- TURN-SIGN-03 ← C23
- TURN-SIGN-04 ← C20
- TURN-SIGN-06 ← C26
- TURN-SIGN-08 ← C28
- TURN-SIGN-09 ← C29
- TURN-SIGN-10 ← C18
- TURN-SIGN-11 ← C44
- TURN-SIGN-12 ← C3
- TURN-SIGN-13 ← C25
- TURN-PROC-01 ← C37
- TURN-PROC-02 ← C38
- TURN-PROC-03 ← C39
- TURN-PROC-05 ← C40
- TURN-PROC-07 ← C41, C46, C51
- TURN-PROC-08 ← C42
- TURN-PROC-09 ← C43
- TURN-PROC-10 ← C43
- TURN-IND-01 ← C32
- TURN-IND-02 ← C32
- TURN-IND-03 ← C36
- TURN-IND-04 ← C35
- TURN-IND-05 ← C68
- TURN-RT-02 ← C47
- TURN-RT-03 ← C48
- TURN-LT-01 ← C50
- TURN-LT-02 ← C52
- TURN-LT-03 ← C52
- TURN-LT-04 ← C1
- TURN-LT-05 ← C53
- TURN-LT-06 ← C54
- TURN-LT-07 ← C55
- TURN-LT-08 ← C56
- TURN-USER-01 ← C75
- TURN-USER-02 ← C76
- TURN-USER-03 ← C77
- TURN-USER-04 ← C78
- TURN-USER-07 ← C73
- TURN-USER-08 ← C81
- TURN-USER-09 ← C80

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| U-TURN | U-TURN |
| BLIND SPOT | (no gold equivalent) |
| LEFT-TURN CENTER LANE | SHARED LEFT-TURN LANE |
| MODERN ROUNDABOUT | (no gold equivalent) |
| GAP | (no gold equivalent) |
