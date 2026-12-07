# Semantic match: tx_turning_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 10 covered, 5 partial, 45 missing |
| Extracted rules (10) | 7 match, 0 conflict, 1 duplicate, 0 out of scope, 2 extra |

## Partial gold rules (5)

- **TURN-SIGN-03** (exception; conditions and exceptions): C8 adds "UNLESS ... directed by a law enforcement officer"; gold has no exception to "MUST NOT make a U-TURN".
  - gold: WHEN at an intersection where a no-U-TURN sign, a U-shaped arrow in a red circle with a red slash, is posted, the DRIVER MUST NOT make a U-TURN.
  - C8 (TURN-U-TURN-08): WHEN at an INTERSECTION where a 'No U-Turn' sign is posted, the DRIVER MUST NOT make a U-turn, UNLESS the sign is not posted or the driver is directed by a law enforcement officer.
- **TURN-PROC-10** (condition; conditions and exceptions): C2 requires to "finish the turn in the proper lane" only for left turns; gold applies "WHEN completing a turn" of any kind.
  - gold: WHEN completing a turn, the DRIVER MUST finish the turn in the proper lane.
  - C2 (TURN-LEFT-INT-02): WHEN approaching an INTERSECTION to make a left turn, the DRIVER MUST well ahead of the turning point signal for a lane change, move into the center lane, use the left turn signal, slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line into the lane in which you will interfere the least with other traffic, and finish the turn in the proper lane.
- **TURN-IND-01** (action; faithfulness): C1/C2 say only "use the right/left turn signal"; gold requires signaling "continuously for at least 100 feet before turning".
  - gold: WHEN about to make a turn, the DRIVER MUST signal the direction of the turn continuously for at least 100 feet before turning.
  - C1 (TURN-RIGHT-INT-01): WHEN approaching an INTERSECTION to make a right turn, the DRIVER MUST signal for a lane change well ahead, move the vehicle to the far right lane, use the right turn signal, slow down at least 100 feet from the corner, look both ways before starting to turn, keep as close as possible to the right edge of the road, and turn using both hands on the wheel.
  - C2 (TURN-LEFT-INT-02): WHEN approaching an INTERSECTION to make a left turn, the DRIVER MUST well ahead of the turning point signal for a lane change, move into the center lane, use the left turn signal, slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line into the lane in which you will interfere the least with other traffic, and finish the turn in the proper lane.
- **TURN-LT-05** (strength; strength): C2 says "MUST ... turn to the right of the center line"; gold says "SHOULD turn to the right of the center line".
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C2 (TURN-LEFT-INT-02): WHEN approaching an INTERSECTION to make a left turn, the DRIVER MUST well ahead of the turning point signal for a lane change, move into the center lane, use the left turn signal, slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line into the lane in which you will interfere the least with other traffic, and finish the turn in the proper lane.
- **TURN-LT-07** (strength; strength): C3 says "MUST turn from the left lane into the right lane"; gold says "SHOULD turn from the left lane".
  - gold: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
  - C3 (TURN-LEFT-INT-03): WHEN turning left from a one-way street onto a two-way street, the DRIVER MUST turn from the left lane into the right lane, moving in the same direction.

## Conflicting extracted rules (0)


## Missing gold rules (45)

- TURN-SIG-01: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.
- TURN-SIG-02: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
- TURN-SIG-03: WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.
- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-06: WHEN turning left on a flashing yellow arrow, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.
- TURN-SIG-07: WHEN a green arrow is displayed at the same time as a red light AND the DRIVER has given the RIGHT-OF-WAY to other vehicles and PEDESTRIANS, the DRIVER MAY proceed carefully in the direction of the arrow.
- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIG-11: WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.
- TURN-SIGN-01: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
- TURN-SIGN-02: WHEN at an intersection where a no-left-turn sign, a left-turn arrow in a red circle with a red slash, is posted, the DRIVER MUST NOT turn left.
- TURN-SIGN-04: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-06: WHEN driving in the right lane where a "Right Lane Must Turn Right" sign is posted, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-08: WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-01: WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn.
- TURN-PROC-02: WHEN preparing to turn AND about to change lanes, the DRIVER MUST look behind and to both sides to see where other vehicles are.
- TURN-PROC-03: WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-05: WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-USER-01: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
- TURN-USER-02: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-04: WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.
- TURN-USER-05: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-07: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
- TURN-USER-08: WHEN preparing for a left turn at an intersection or onto a private road or driveway, the CYCLIST MAY leave the right side of the road, change lanes and take the full lane.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (1)

- C10 (TURN-LEFT-YIELD-ON-GREEN-10): WHEN approaching an INTERSECTION with a 'Left Turn Yield on Green' sign or signal, the DRIVER MUST yield the right-of-way to all traffic that is approaching from the opposite direction before turning. — repeats C9's duty to yield to oncoming traffic on a left turn on green

## Out of scope (0)

None.

## Extra (no gold equivalent) (2)

- C6 (TURN-LEFT-INT-06): WHEN turning left from a one-way street onto a two-way street at an INTERSECTION, the DRIVER MUST stop and yield the right-of-way to vehicles on the through street.
- C7 (TURN-LEFT-INT-07): WHEN turning left from a two-way street onto a one-way street at an INTERSECTION, the DRIVER MUST stop and yield the right-of-way to vehicles on the through street.

## Covered gold rules (10)

- TURN-SIG-05 ← C9
- TURN-PROC-07 ← C1, C2
- TURN-RT-01 ← C1
- TURN-RT-02 ← C1
- TURN-RT-03 ← C1
- TURN-LT-01 ← C2
- TURN-LT-02 ← C2
- TURN-LT-03 ← C2
- TURN-LT-04 ← C2, C5
- TURN-LT-08 ← C4

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
