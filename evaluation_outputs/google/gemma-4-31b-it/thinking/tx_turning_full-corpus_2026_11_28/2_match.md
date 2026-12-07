# Semantic match: tx_turning_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 24 covered, 4 partial, 32 missing |
| Extracted rules (30) | 29 match, 0 conflict, 0 duplicate, 1 out of scope, 0 extra |

## Partial gold rules (4)

- **TURN-SIG-03** (condition; conditions and exceptions): C15 applies the yield duty only "when turning right when the red signal is on"; gold applies to any "turning on a steady red light".
  - gold: WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.
  - C15 (TURN-RIGHT-05): WHEN turning right when the red signal is on, the DRIVER MUST come to a complete stop before the crosswalk, intersection, or stop sign, yield to pedestrians or other vehicles, and then proceed carefully, UNLESS prohibited by law.
- **TURN-LT-01** (condition; conditions and exceptions): C18 applies to any "preparing to turn left"; gold limits moving to the center lane to turning "from a two-way street".
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C18 (TURN-LEFT-01): WHEN preparing to turn left, the DRIVER MUST signal for a lane change and move into the center lane when it is safe.
- **TURN-LT-05** (strength; strength): C23 says "MUST turn to the right of the center line"; gold says "SHOULD turn to the right of the center line".
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C23 (TURN-LEFT-06): WHEN completing a left turn, the DRIVER MUST turn to the right of the center line of the road into which the DRIVER is turning by entering the lane in which the DRIVER will interfere the least with other traffic.
- **TURN-LT-07** (strength; strength): C24 says "MUST turn from the left lane into the right lane"; gold says "SHOULD turn from the left lane".
  - gold: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
  - C24 (TURN-LEFT-07): WHEN turning left from a one-way street onto a two-way street, the DRIVER MUST turn from the left lane into the right lane, moving in the same direction.

## Conflicting extracted rules (0)


## Missing gold rules (32)

- TURN-SIG-02: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-06: WHEN turning left on a flashing yellow arrow, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.
- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIG-11: WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.
- TURN-SIGN-01: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-08: WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-03: WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-USER-01: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
- TURN-USER-02: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-05: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-07: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
- TURN-USER-08: WHEN preparing for a left turn at an intersection or onto a private road or driveway, the CYCLIST MAY leave the right side of the road, change lanes and take the full lane.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (0)

None.

## Out of scope (1)

- C10 (TURN-GEN-10): WHEN making a TURN, the DRIVER MUST use both hands on the wheel. — hand position on the wheel is a human technique

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (24)

- TURN-SIG-01 ← C15
- TURN-SIG-05 ← C26
- TURN-SIG-07 ← C27
- TURN-SIGN-02 ← C30
- TURN-SIGN-03 ← C29
- TURN-SIGN-04 ← C28
- TURN-SIGN-06 ← C17
- TURN-PROC-01 ← C1
- TURN-PROC-02 ← C2
- TURN-PROC-05 ← C3
- TURN-PROC-07 ← C6, C12, C19
- TURN-PROC-08 ← C7
- TURN-PROC-09 ← C8
- TURN-PROC-10 ← C9
- TURN-IND-01 ← C4, C12, C19
- TURN-IND-03 ← C5
- TURN-RT-01 ← C11
- TURN-RT-02 ← C13
- TURN-RT-03 ← C14
- TURN-LT-02 ← C20
- TURN-LT-03 ← C21
- TURN-LT-04 ← C22
- TURN-LT-08 ← C25
- TURN-USER-04 ← C16

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PROPER LANE | (no gold equivalent) |
| TURN | (no gold equivalent) |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| UNPROTECTED LEFT TURN | (no gold equivalent) |
