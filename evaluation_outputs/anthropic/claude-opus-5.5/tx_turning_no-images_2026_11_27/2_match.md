# Semantic match: tx_turning_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_turning_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 50 covered, 6 partial, 4 missing |
| Extracted rules (63) | 56 match, 0 conflict, 1 duplicate, 6 out of scope, 0 extra |

## Partial gold rules (6)

- **TURN-SIGN-01** (condition; conditions and exceptions): C10 applies to any "sign with a turn arrow"; gold applies where "a one-way sign is posted".
  - gold: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
  - C10 (TURN-SIGN-01): WHEN wishing to TURN at an intersection where a sign with a turn arrow is posted, the DRIVER MUST TURN only in the direction indicated by the arrow.
- **TURN-SIGN-07** (condition; conditions and exceptions): C16 covers only "pavement marking of double solid white lines"; gold also covers a posted "Do Not Cross Double White Line" sign.
  - gold: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
  - C16 (TURN-SIGN-07): WHEN there is a pavement marking of double solid white lines, the DRIVER MUST NOT TURN across the double white lines.
- **TURN-SIGN-08** (strength; strength): C18 says "SHOULD NOT use the CENTER LEFT-TURN LANE for passing"; gold says "MUST NOT use".
  - gold: WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
  - C18 (TURN-SIGN-09): WHEN driving on a road with a CENTER LEFT-TURN LANE, the DRIVER SHOULD NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- **TURN-PROC-04** (strength; strength): C31 says "MUST move ... sooner the faster the traffic"; gold says "SHOULD move into the proper lane sooner".
  - gold: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
  - C31 (TURN-PROC-11): WHEN preparing to TURN, the DRIVER MUST move into the proper lane as soon as possible, and sooner the faster the traffic is moving.
- **TURN-LT-01** (condition; conditions and exceptions): C42 applies to any left turn "preparing to TURN left"; gold limits to "turn left from a two-way street".
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C42 (TURN-LT-01): WHEN preparing to TURN left, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
- **TURN-USER-05** (strength; strength): C56 says "SHOULD NOT TURN directly across the path"; gold says "MUST NOT turn directly across the path of the CYCLIST".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C56 (TURN-USER-05): WHEN making a TURN with bicycle traffic nearby, the DRIVER SHOULD NOT TURN directly across the path of bicycle traffic.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (1)

- C21 (TURN-PROC-01): WHEN going to make a TURN, the DRIVER MUST signal. — general signal duty already stated more fully by C22

## Out of scope (6)

- C24 (TURN-PROC-04): WHEN signaling a TURN, the DRIVER MAY use either turn signal lights or hand and arm signals. — about choosing hand and arm signals, a human technique
- C26 (TURN-PROC-06): WHEN using a hand signal for a TURN, the DRIVER MUST hold the signal until close enough to the intersection for others to know the DRIVER's intention. — about holding hand signals, a human technique
- C27 (TURN-PROC-07): WHEN making a TURN after giving a hand signal, the DRIVER MUST NOT hold the hand signal during the TURN. — about hand signals during a turn, a human technique
- C41 (TURN-RT-05): WHEN making a TURN, the DRIVER MUST TURN using both hands on the wheel. — hand position on the wheel is a human technique
- C59 (TURN-CYC-01): WHEN about to TURN right, the CYCLIST MUST signal using either the left arm pointing up or the right arm pointed horizontally. — cyclist hand-and-arm signals are a human technique
- C60 (TURN-CYC-02): WHEN about to TURN left, the CYCLIST MUST signal using the left arm pointed horizontally. — cyclist hand-and-arm signals are a human technique

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (50)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C2
- TURN-SIG-03 ← C3
- TURN-SIG-04 ← C6
- TURN-SIG-05 ← C46
- TURN-SIG-06 ← C5
- TURN-SIG-07 ← C7
- TURN-SIG-09 ← C8
- TURN-SIG-10 ← C9
- TURN-SIG-11 ← C4
- TURN-SIGN-02 ← C13
- TURN-SIGN-03 ← C14
- TURN-SIGN-04 ← C11
- TURN-SIGN-05 ← C12
- TURN-SIGN-06 ← C15
- TURN-SIGN-09 ← C17
- TURN-SIGN-10 ← C20
- TURN-SIGN-11 ← C19
- TURN-PROC-01 ← C29
- TURN-PROC-02 ← C30
- TURN-PROC-03 ← C31
- TURN-PROC-05 ← C32
- TURN-PROC-06 ← C49
- TURN-PROC-07 ← C33, C38, C43
- TURN-PROC-08 ← C34
- TURN-PROC-09 ← C35
- TURN-PROC-10 ← C36
- TURN-IND-01 ← C22
- TURN-IND-02 ← C25
- TURN-IND-03 ← C23
- TURN-IND-04 ← C28
- TURN-IND-05 ← C63
- TURN-RT-01 ← C37
- TURN-RT-02 ← C39
- TURN-RT-03 ← C40
- TURN-LT-02 ← C44
- TURN-LT-03 ← C45
- TURN-LT-04 ← C46
- TURN-LT-05 ← C47
- TURN-LT-06 ← C48
- TURN-LT-07 ← C50
- TURN-LT-08 ← C51
- TURN-USER-01 ← C52
- TURN-USER-02 ← C53
- TURN-USER-03 ← C54
- TURN-USER-04 ← C55
- TURN-USER-06 ← C57
- TURN-USER-07 ← C58
- TURN-USER-08 ← C61
- TURN-USER-09 ← C62

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TURN | (no gold equivalent) |
| RIGHT TURN ON RED | (no gold equivalent) |
| YIELD | YIELD |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| MOTORCYCLE | MOTORCYCLE |
| CENTER LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
