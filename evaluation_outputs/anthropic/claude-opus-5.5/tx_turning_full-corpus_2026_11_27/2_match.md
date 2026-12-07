# Semantic match: tx_turning_full-corpus_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_turning_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 53 covered, 4 partial, 3 missing |
| Extracted rules (61) | 56 match, 0 conflict, 0 duplicate, 5 out of scope, 0 extra |

## Partial gold rules (4)

- **TURN-LT-01** (condition; conditions and exceptions): C45 applies to any "preparing to turn left"; gold limits it to "turn left from a two-way street".
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C45 (TURN-LT-01): WHEN preparing to turn left, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
- **TURN-USER-05** (strength; strength): C57 says "SHOULD NOT turn directly across the path"; gold says "MUST NOT turn directly across".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C57 (TURN-USER-05): WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD NOT turn directly across the path of the CYCLIST.
- **TURN-USER-06** (strength; strength): C58 says "SHOULD look out for oncoming CYCLISTS"; gold says "MUST look out for oncoming CYCLISTS".
  - gold: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
  - C58 (TURN-USER-06): WHEN turning left at an intersection, the DRIVER SHOULD look out for oncoming CYCLISTS and judge their speed before turning in front of them.
- **TURN-COND-01** (condition; conditions and exceptions): C61 applies "on snow or ice"; gold applies whenever "driving in winter".
  - gold: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.
  - C61 (TURN-COND-01): WHEN approaching a turn on snow or ice, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- TURN-SIG-11: WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.

## Duplicates (0)

None.

## Out of scope (5)

- C32 (TURN-PROC-11): WHEN making a turn, the DRIVER MUST keep both hands on the steering wheel. — hand position on the steering wheel is a human technique
- C34 (TURN-IND-02): WHEN signaling a turn, the DRIVER MAY use either turn signal lights or hand and arm signals. — permission to use hand and arm signals, a human technique
- C36 (TURN-IND-04): WHEN signaling a turn by hand, the DRIVER MUST extend the left hand and arm well out of the car window, held horizontally to signal a left turn and bent upward to signal a right turn. — hand-and-arm signal positions are a human technique
- C37 (TURN-IND-05): WHEN using a hand signal for a turn, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention, and not hold it while making the turn. — about holding hand signals, a human technique
- C41 (TURN-IND-09): WHEN about to turn, the CYCLIST MUST signal a right turn with the left arm pointing up or the right arm pointing horizontally, and signal a left turn with the left arm pointing horizontally. — cyclist hand-and-arm signals are a human technique

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (53)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C2
- TURN-SIG-03 ← C3
- TURN-SIG-04 ← C4
- TURN-SIG-05 ← C5
- TURN-SIG-06 ← C6
- TURN-SIG-07 ← C7
- TURN-SIG-08 ← C8
- TURN-SIG-09 ← C9
- TURN-SIG-10 ← C10
- TURN-SIGN-01 ← C11
- TURN-SIGN-02 ← C12
- TURN-SIGN-03 ← C13
- TURN-SIGN-04 ← C14
- TURN-SIGN-05 ← C15
- TURN-SIGN-06 ← C16
- TURN-SIGN-07 ← C17
- TURN-SIGN-08 ← C18
- TURN-SIGN-09 ← C19
- TURN-SIGN-10 ← C20
- TURN-SIGN-11 ← C21
- TURN-PROC-01 ← C22
- TURN-PROC-02 ← C23
- TURN-PROC-03 ← C24
- TURN-PROC-04 ← C25
- TURN-PROC-05 ← C26
- TURN-PROC-06 ← C27
- TURN-PROC-07 ← C28
- TURN-PROC-08 ← C29
- TURN-PROC-09 ← C30
- TURN-PROC-10 ← C31
- TURN-IND-01 ← C33
- TURN-IND-02 ← C35
- TURN-IND-03 ← C38
- TURN-IND-04 ← C39
- TURN-IND-05 ← C40
- TURN-RT-01 ← C42
- TURN-RT-02 ← C43
- TURN-RT-03 ← C44
- TURN-LT-02 ← C46
- TURN-LT-03 ← C47
- TURN-LT-04 ← C48
- TURN-LT-05 ← C49
- TURN-LT-06 ← C50
- TURN-LT-07 ← C51
- TURN-LT-08 ← C52
- TURN-USER-01 ← C53
- TURN-USER-02 ← C54
- TURN-USER-03 ← C55
- TURN-USER-04 ← C56
- TURN-USER-07 ← C59
- TURN-USER-08 ← C60
- TURN-USER-09 ← C60

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| YIELD | YIELD |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| ONCOMING TRAFFIC | ONCOMING TRAFFIC |
| PEDESTRIAN | PEDESTRIAN |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| U-TURN | U-TURN |
| MOTORCYCLE | MOTORCYCLE |
