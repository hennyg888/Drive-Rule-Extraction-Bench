# Semantic match: tx_turning_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_turning_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 20 covered, 6 partial, 34 missing |
| Extracted rules (36) | 18 match, 0 conflict, 0 duplicate, 7 out of scope, 11 extra |

## Partial gold rules (6)

- **TURN-PROC-03** (strength; strength): C4 says "SHOULD move into the proper lane well before the turn"; gold says "MUST move into the proper lane as soon as possible".
  - gold: WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.
  - C4 (TURN-GEN-04): WHEN intending to turn, the DRIVER SHOULD move into the proper lane well before the turn, slow down, and look for vehicles, PEDESTRIANS and CYCLISTS before turning.
- **TURN-RT-02** (strength; strength): C4 says "SHOULD ... look for vehicles, PEDESTRIANS and CYCLISTS"; gold says "MUST look both ways".
  - gold: WHEN about to start a right turn, the DRIVER MUST look both ways.
  - C4 (TURN-GEN-04): WHEN intending to turn, the DRIVER SHOULD move into the proper lane well before the turn, slow down, and look for vehicles, PEDESTRIANS and CYCLISTS before turning.
- **TURN-LT-02** (strength; strength): C4 says "SHOULD ... look for vehicles" before turning; gold says "MUST look in all directions".
  - gold: WHEN about to start a left turn, the DRIVER MUST look in all directions.
  - C4 (TURN-GEN-04): WHEN intending to turn, the DRIVER SHOULD move into the proper lane well before the turn, slow down, and look for vehicles, PEDESTRIANS and CYCLISTS before turning.
- **TURN-USER-02** (strength; strength): C25 says "SHOULD check for ... motorcyclists ... from the opposite direction"; gold says "MUST look carefully in all directions for approaching MOTORCYCLES".
  - gold: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
  - C25 (TURN-YLD-08): WHEN turning right or left, the DRIVER SHOULD check for CYCLISTS and motorcyclists, including those approaching from behind on the right or from the opposite direction, and not turn across their path.
- **TURN-USER-05** (strength; strength): C25 says "SHOULD ... not turn across their path"; gold says "MUST NOT turn directly across the path of the CYCLIST".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C25 (TURN-YLD-08): WHEN turning right or left, the DRIVER SHOULD check for CYCLISTS and motorcyclists, including those approaching from behind on the right or from the opposite direction, and not turn across their path.
- **TURN-USER-06** (strength; strength): C25 says "SHOULD check for CYCLISTS ... from the opposite direction"; gold says "MUST look out for oncoming CYCLISTS".
  - gold: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
  - C25 (TURN-YLD-08): WHEN turning right or left, the DRIVER SHOULD check for CYCLISTS and motorcyclists, including those approaching from behind on the right or from the opposite direction, and not turn across their path.

## Conflicting extracted rules (0)


## Missing gold rules (34)

- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIG-11: WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.
- TURN-SIGN-01: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-01: WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn.
- TURN-PROC-02: WHEN preparing to turn AND about to change lanes, the DRIVER MUST look behind and to both sides to see where other vehicles are.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-05: WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-PROC-07: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-PROC-10: WHEN completing a turn, the DRIVER MUST finish the turn in the proper lane.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-LT-03: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
- TURN-LT-05: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-LT-07: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
- TURN-LT-08: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
- TURN-USER-01: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-04: WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.
- TURN-USER-07: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
- TURN-USER-08: WHEN preparing for a left turn at an intersection or onto a private road or driveway, the CYCLIST MAY leave the right side of the road, change lanes and take the full lane.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (0)

None.

## Out of scope (7)

- C13 (TURN-SIG-03): WHEN the vehicle is constructed or loaded so that a hand and arm signal would not be visible to the front and rear, the DRIVER MUST give the TURN SIGNAL by signal lamps. — about hand-and-arm signal visibility, a human signalling technique
- C14 (TURN-SIG-04): WHEN giving a hand and arm TURN SIGNAL for a left turn, the DRIVER MUST extend the hand and arm horizontally from the left side of the vehicle. — hand-and-arm signal, a human technique
- C15 (TURN-SIG-05): WHEN giving a hand and arm TURN SIGNAL for a right turn, the DRIVER MUST extend the hand and arm upward from the left side of the vehicle. — hand-and-arm signal, a human technique
- C16 (TURN-SIG-06): WHEN giving a hand and arm signal to stop or decrease speed before a turn, the DRIVER MUST extend the hand and arm downward from the left side of the vehicle. — hand-and-arm signal, a human technique
- C22 (TURN-YLD-05): WHEN turning onto a highway from a private road or driveway, the DRIVER MUST yield the right-of-way to each vehicle approaching on the highway. — entering a road from a driveway is out of scope per scope notes
- C23 (TURN-YLD-06): WHEN turning across a CROSSWALK where a PEDESTRIAN is crossing on the half of the roadway the vehicle is on OR approaching so closely from the opposite half as to be in danger, the DRIVER MUST yield the right-of-way to the PEDESTRIAN, slowing or stopping if necessary. — pedestrians' right of way at crosswalks is out of scope per scope notes
- C24 (TURN-YLD-07): WHEN approaching an INTERSECTION or CROSSWALK where a PEDESTRIAN carrying a WHITE CANE or accompanied by an ASSISTANCE ANIMAL is crossing or attempting to cross, the DRIVER MUST yield the right-of-way to the PEDESTRIAN and take necessary precautions to avoid injuring or endangering the PEDESTRIAN, stopping if necessary. — pedestrian right of way at crosswalks applies to all drivers, out of scope

## Extra (no gold equivalent) (11)

- C2 (TURN-GEN-02): WHEN turning at an INTERSECTION AND authorized markers, buttons or signs within or next to the INTERSECTION direct a course for turning vehicles different from the normal course, the DRIVER MUST turn only as directed by the markers, buttons or signs.
- C7 (TURN-POS-03): WHEN making a left turn at an INTERSECTION, the DRIVER MUST after entering the INTERSECTION, turn left and leave the INTERSECTION so as to arrive in a position to lawfully move in the new direction.
- C8 (TURN-POS-04): WHEN making a left turn at an INTERSECTION, the DRIVER MUST turn in the portion of the INTERSECTION to the left of the center of the INTERSECTION, to the extent practicable.
- C9 (TURN-POS-05): WHEN about to make a right turn AND there is an IMPROVED SHOULDER to the right of the main traveled portion of the roadway AND it is necessary AND it can be done safely, the DRIVER MAY ONLY drive on the IMPROVED SHOULDER to decelerate before making the right turn.
- C10 (TURN-POS-06): WHEN a vehicle ahead on the main traveled portion of the highway is slowing, stopped or preparing to make a left turn AND there is an IMPROVED SHOULDER to the right AND it is necessary AND it can be done safely, the DRIVER MAY ONLY drive on the IMPROVED SHOULDER to pass that vehicle.
- C17 (TURN-SIG-07): WHEN the vehicle is not about to turn or change lanes, the DRIVER MUST NOT use the turn signal lamps as a courtesy or 'do pass' signal to the operator of another vehicle.
- C20 (TURN-YLD-03): WHEN turning into or across a roadway after stopping at a stop sign, the DRIVER MUST yield the right-of-way to a vehicle that has entered the INTERSECTION from another highway or that is approaching so closely as to be an immediate hazard.
- C21 (TURN-YLD-04): WHEN turning at an INTERSECTION controlled by a yield sign facing the DRIVER, the DRIVER MUST slow to a reasonable speed, stop if necessary, and yield the right-of-way to vehicles in the INTERSECTION or approaching so closely as to be an immediate hazard.
- C33 (TURN-LANE-02): WHEN using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST use it only to turn left into or out of the roadway.
- C35 (TURN-UTRN-01): WHEN approaching a curve or the crest of a grade AND the vehicle is not visible to the operator of another vehicle approaching from either direction within 500 feet, the DRIVER MUST NOT make a U-TURN.
- C36 (TURN-UTRN-02): WHEN considering a U-TURN, the DRIVER SHOULD NOT make the U-TURN, UNLESS it is permitted at that location AND it can be made safely without interfering with other traffic.

## Covered gold rules (20)

- TURN-SIG-01 ← C28, C29
- TURN-SIG-02 ← C30
- TURN-SIG-03 ← C29, C30
- TURN-SIG-04 ← C26, C1
- TURN-SIG-05 ← C18, C19
- TURN-SIG-06 ← C31
- TURN-SIG-07 ← C27
- TURN-SIG-08 ← C27
- TURN-SIG-09 ← C27
- TURN-SIGN-02 ← C3
- TURN-SIGN-03 ← C3
- TURN-SIGN-04 ← C32
- TURN-SIGN-05 ← C32
- TURN-SIGN-06 ← C32
- TURN-SIGN-08 ← C34
- TURN-IND-01 ← C12
- TURN-RT-01 ← C5, C11
- TURN-RT-03 ← C5
- TURN-LT-01 ← C6, C11
- TURN-LT-04 ← C18

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
| ONE-WAY ROADWAY | (no gold equivalent) |
| CIRCULAR GREEN SIGNAL | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| STEADY RED SIGNAL | (no gold equivalent) |
| FLASHING YELLOW ARROW | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| IMPROVED SHOULDER | (no gold equivalent) |
| TURN SIGNAL | (no gold equivalent) |
| WHITE CANE | (no gold equivalent) |
| ASSISTANCE ANIMAL | (no gold equivalent) |
