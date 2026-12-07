# Semantic match: tx_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 30 covered, 11 partial, 19 missing |
| Extracted rules (67) | 28 match, 0 conflict, 0 duplicate, 12 out of scope, 27 extra |

## Partial gold rules (11)

- **TURN-SIG-02** (strength; strength): C38 says "MAY ONLY turn left on that red light"; gold says "MAY turn left", a plain permission.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C38 (TURN-LIGHT-07): WHEN stopped as required facing a steady circular red light on a one-way street AND the receiving street is one-way to the left AND the turn can be made safely AND no TRAFFIC CONTROL DEVICE prohibits it, the DRIVER MAY ONLY turn left on that red light after yielding to pedestrians lawfully in an adjacent CROSSWALK and to other traffic lawfully using the INTERSECTION.
- **TURN-PROC-04** (strength; strength): C3 says "MUST ... make this move earlier in faster traffic"; gold says "SHOULD move into the proper lane sooner".
  - gold: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
  - C3 (TURN-PREP-03): WHEN approaching a planned turn, the DRIVER MUST move safely into the proper lane as soon as possible and make this move earlier in faster traffic.
- **TURN-PROC-05** (strength; strength): C4 says "SHOULD continue straight"; gold says "MUST continue straight ahead".
  - gold: WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.
  - C4 (TURN-PREP-04): WHEN unable to get into the proper lane at least one-half block before a planned turn, the DRIVER SHOULD continue straight instead of making the turn.
- **TURN-PROC-06** (condition; faithfulness): C15/C18 keep turns close to the curb but omit gold's "well in advance of the turn" lane move.
  - gold: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
  - C15 (TURN-PATH-01): WHEN making a right turn at an INTERSECTION, the DRIVER MUST make both the approach and the turn as closely as practicable to the right-hand curb or edge of the ROADWAY, UNLESS a TRAFFIC CONTROL DEVICE authorizes a different turn path.
  - C18 (TURN-PATH-04): WHEN making a left turn on a ROADWAY restricted to one-way traffic, the DRIVER MUST make the turn as closely as practicable to the left-hand curb or edge of that ROADWAY, UNLESS a TRAFFIC CONTROL DEVICE directs or permits a different course.
- **TURN-PROC-07** (action; faithfulness): C5 says "slow to a reasonable turning speed"; gold adds "at least 100 feet from the corner".
  - gold: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
  - C5 (TURN-PREP-05): WHEN approaching a turn, the DRIVER MUST slow to a reasonable turning speed before beginning the turn.
- **TURN-LT-05** (action; faithfulness): C19 says "complete the turn to the right of the center line"; gold adds "into the lane ... interfere the least".
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C19 (TURN-PATH-05): WHEN turning left from one two-way ROADWAY onto another at an INTERSECTION without special turn-lane designations, the DRIVER MUST approach just to the right of the center line and complete the turn to the right of the center line of the ROADWAY entered.
- **TURN-LT-07** (strength; strength): C20 says "MUST turn from the left lane"; gold says "SHOULD turn from the left lane into the right lane".
  - gold: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
  - C20 (TURN-PATH-06): WHEN turning left from a one-way ROADWAY onto a two-way ROADWAY at an INTERSECTION without special turn-lane designations, the DRIVER MUST turn from the left lane into the lane just to the right of the center line of the two-way ROADWAY.
- **TURN-LT-08** (action; faithfulness): C21 requires "into the left lane of the one-way ROADWAY"; gold says the lane that will "interfere the least".
  - gold: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
  - C21 (TURN-PATH-07): WHEN turning left from a two-way ROADWAY onto a one-way ROADWAY at an INTERSECTION without special turn-lane designations, the DRIVER MUST turn from the lane just to the right of the center line into the left lane of the one-way ROADWAY.
- **TURN-USER-01** (condition; conditions and exceptions): C61 applies only "preparing to turn left across oncoming traffic"; gold applies to any turn "at an intersection".
  - gold: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
  - C61 (TURN-USER-04): WHEN preparing to turn left across oncoming traffic, the DRIVER MUST look carefully for an approaching motorcycle before beginning the turn.
- **TURN-USER-07** (condition; conditions and exceptions): C62 applies when a truck "is making a right turn"; gold applies when there is "a possibility" it might turn.
  - gold: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
  - C62 (TURN-USER-05): WHEN a truck or bus ahead is making a right turn or is swinging left to set up a right turn, the DRIVER MUST NOT move between the turning vehicle and the curb to its right.
- **TURN-USER-08** (condition; conditions and exceptions): C60 adds "riding slower than the other traffic"; gold has no such condition.
  - gold: WHEN preparing for a left turn at an intersection or onto a private road or driveway, the CYCLIST MAY leave the right side of the road, change lanes and take the full lane.
  - C60 (TURN-USER-03): WHEN riding slower than the other traffic on the ROADWAY AND preparing to turn left at an INTERSECTION or into a private road or driveway, the BICYCLIST MAY move away from the right curb or edge to prepare for the left turn when safe.

## Conflicting extracted rules (0)


## Missing gold rules (19)

- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-01: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-PROC-10: WHEN completing a turn, the DRIVER MUST finish the turn in the proper lane.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-04: WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (0)

None.

## Out of scope (12)

- C10 (TURN-SIG-03): WHEN giving a turn signal AND signaling by lamp is not specifically required for the vehicle, the DRIVER MAY use the prescribed hand-and-arm signal or an approved turn-signal lamp. — about hand-and-arm signals, a human technique
- C12 (TURN-SIG-05): WHEN using a hand-and-arm signal for a left turn, the DRIVER MUST extend the left hand and arm horizontally from the left side. — hand-and-arm signal technique
- C13 (TURN-SIG-06): WHEN using a hand-and-arm signal for a right turn, the DRIVER MUST extend the left hand and arm upward from the left side, UNLESS the DRIVER is a BICYCLIST extending the right hand and arm horizontally from the right side. — hand-and-arm signal technique
- C14 (TURN-SIG-07): WHEN finishing a hand signal for a turn, the DRIVER of a motor vehicle MUST return the signaling hand to the steering wheel to make the turn with both hands. — hand positions on the wheel
- C36 (TURN-LIGHT-05): WHEN approaching a turn facing only a steady red signal, the DRIVER MUST stop at the marked stop line or if none before the near-side CROSSWALK or if neither exists at the nearest point short of the intersecting ROADWAY from which approaching traffic can be seen, UNLESS directed otherwise by a police officer controlling traffic. — stopping behind a stop line, out of scope per notes
- C44 (TURN-YLD-02): WHEN a stop sign controls the approach for the turn, the DRIVER MUST stop at the marked stop line or if none before the near-side CROSSWALK or if neither exists short of the intersecting ROADWAY at the nearest point with a view of approaching traffic and then YIELD to traffic in the INTERSECTION or approaching so closely as to be an IMMEDIATE HAZARD, UNLESS directed to proceed by a police officer or traffic signal. — stop-sign stopping at stop line applies whatever the driver is heading for
- C50 (TURN-YLD-08): WHEN turning onto a highway from an alley, building, private road or driveway, the DRIVER MUST YIELD to vehicles approaching on the highway being entered. — entering a road from a driveway or alley, out of scope per notes
- C51 (TURN-YLD-09): WHEN emerging from an alley, driveway or building in a business or residence district to turn onto a street, the DRIVER MUST stop before moving onto the sidewalk or the sidewalk area extending across the alley or driveway and YIELD to pedestrians to avoid a collision. — emerging from alley or driveway, out of scope per notes
- C53 (TURN-YLD-11): WHEN turning across a CROSSWALK where no traffic signal is in place or operating AND a pedestrian crossing there is on the half of the ROADWAY on which the vehicle is traveling or is approaching so closely from the other half as to be in danger, the DRIVER MUST stop and YIELD to the pedestrian. — pedestrians' right of way at crosswalks, out of scope per notes
- C54 (TURN-YLD-12): WHEN approaching a turn at an INTERSECTION or CROSSWALK where a pedestrian carrying a white cane or guided by an assistance animal is crossing or attempting to cross, the DRIVER MUST take necessary precautions to avoid endangering the pedestrian and come to a full stop before proceeding if necessary. — pedestrian right of way at crosswalks, out of scope per notes
- C65 (TURN-RND-01): WHEN approaching a multilane roundabout to make a right turn, left turn or U-TURN, the DRIVER MUST choose the entry lane indicated for the intended exit by lane-use signs and pavement arrows before entering. — roundabout entry lane, out of scope per notes
- C66 (TURN-RND-02): WHEN making a turn by way of a roundabout, the DRIVER MUST YIELD to circulating traffic before entering and travel counterclockwise to the intended exit. — roundabout circulation, out of scope per notes

## Extra (no gold equivalent) (27)

- C7 (TURN-PREP-07): WHEN proposing to turn from a direct course on a ROADWAY including to enter a private road or driveway, the DRIVER MUST NOT make the turn, UNLESS the movement can be made safely.
- C11 (TURN-SIG-04): WHEN the distance from the center of the top of the steering post to the left outside limit of the body, cab or load exceeds 2 feet OR the distance from that center to the rear limit of the body or load exceeds 14 feet, the DRIVER of a motor vehicle on a highway MUST give the required turn signal by lighting the signal lamps.
- C16 (TURN-PATH-02): WHEN deceleration for a right turn requires use of the IMPROVED SHOULDER to the right of the main traveled portion of the ROADWAY AND that use can be made safely, the DRIVER MAY drive on that shoulder to decelerate before turning right.
- C17 (TURN-PATH-03): WHEN making a left turn at an INTERSECTION, the DRIVER MUST approach in the extreme left-hand lane lawfully available for the direction of travel and after entering the INTERSECTION turn into a lane lawfully available for the new direction of travel, UNLESS a TRAFFIC CONTROL DEVICE directs or permits a different course.
- C22 (TURN-PATH-08): WHEN stopped waiting to turn left across opposing traffic, the DRIVER SHOULD keep the front wheels pointed straight ahead until starting the turn.
- C25 (TURN-MARK-03): WHEN a TRAFFIC CONTROL DEVICE designates an additional lane for a right or left turn, the DRIVER MAY turn in the indicated direction from that lane.
- C26 (TURN-MARK-04): WHEN turning where guide lines carry turning lanes through an INTERSECTION, the DRIVER MUST follow the guide lines for the departure lane into its corresponding receiving lane without cutting across an adjacent turn path.
- C28 (TURN-MARK-06): WHEN preparing for a left turn AND a TWO-WAY LEFT-TURN LANE serves the turning point AND entry can be made safely, the DRIVER MAY enter the shared lane to prepare for and make the turn.
- C29 (TURN-MARK-07): WHEN turning left into or from an alley or a private road or driveway AND the turn can be made safely, the DRIVER MAY cross the center striping marking a no-passing zone to make the turn, UNLESS another TRAFFIC CONTROL DEVICE prohibits the movement.
- C30 (TURN-MARK-08): WHEN a turn would cross a dividing space, physical barrier or clearly indicated dividing section constructed to impede vehicular traffic between ROADWAY sections, the DRIVER MUST NOT drive over, across or in the divider, UNLESS the turn is through an opening in the divider OR the turn is at a crossover or INTERSECTION established by a public authority.
- C31 (TURN-MARK-09): WHEN turning to enter or leave a limited-access or controlled-access ROADWAY, the DRIVER MUST NOT use a point other than an entrance or exit established by a public authority.
- C35 (TURN-LIGHT-04): WHEN approaching a turn on a steady yellow light or steady yellow arrow AND a stop can be made safely before entering, the DRIVER SHOULD stop rather than start the turn.
- C39 (TURN-LIGHT-08): WHEN facing a red light AND a sign prohibiting the intended turn on red is in effect, the DRIVER MUST NOT make that turn before a signal permits the movement, UNLESS directed otherwise by a police officer controlling traffic.
- C40 (TURN-LIGHT-09): WHEN facing a steady red arrow for the intended turn, the DRIVER MUST NOT proceed in the arrow's direction before the signal permits that movement, UNLESS a TRAFFIC CONTROL DEVICE expressly permits the turn after stopping OR a police officer directs the movement.
- C41 (TURN-LIGHT-10): WHEN a flashing red signal controls entry for the intended turn, the DRIVER MUST stop as at a stop sign and YIELD before proceeding, UNLESS directed otherwise by a police officer controlling traffic.
- C42 (TURN-LIGHT-11): WHEN turning at an INTERSECTION controlled on the approach by a flashing circular yellow signal, the DRIVER MUST proceed only with caution.
- C45 (TURN-YLD-03): WHEN a yield sign controls the turning lane or approach, the DRIVER MUST slow to a speed reasonable for existing conditions and YIELD to traffic in the INTERSECTION or approaching so closely as to be an IMMEDIATE HAZARD, stopping if necessary.
- C47 (TURN-YLD-05): WHEN turning at an uncontrolled INTERSECTION from a single-lane or two-lane road onto a divided highway or a highway having three or more marked traffic lanes, the DRIVER MUST stop and YIELD to a vehicle that has entered from the larger highway or is approaching on it closely enough to be a hazard.
- C48 (TURN-YLD-06): WHEN approaching an uncontrolled INTERSECTION to turn AND neither road has priority over the other, the DRIVER MUST YIELD to traffic already in the INTERSECTION and to a vehicle approaching from the right closely enough to be a hazard.
- C49 (TURN-YLD-07): WHEN waiting to turn at an all-way stop, the DRIVER MUST allow a vehicle that stopped first to go first and YIELD to a vehicle on the right if both stopped at the same time, UNLESS directed otherwise by a police officer controlling traffic.
- C52 (TURN-YLD-10): WHEN turning across a sidewalk to enter or leave a driveway or other access, the DRIVER MUST YIELD to a pedestrian approaching on the sidewalk.
- C55 (TURN-UTRN-01): WHEN approaching a curve or the crest of a grade AND the vehicle is not visible to a vehicle operator approaching from either direction within 500 feet, the DRIVER MUST NOT make a U-TURN.
- C56 (TURN-UTRN-02): WHEN a U-TURN can be made safely without conflicting with traffic having priority AND the location, turn path and traffic controls permit the movement, the DRIVER MAY make a U-TURN.
- C57 (TURN-UTRN-03): WHEN making a U-TURN where a sign directs U-turning traffic to yield to right-turning traffic, the DRIVER MUST YIELD to conflicting right-turning traffic.
- C58 (TURN-USER-01): WHEN preparing to turn right across the path of bicycle travel, the DRIVER MUST check mirrors and the right blind spot for a BICYCLIST before moving right or turning.
- C63 (TURN-USER-06): WHEN the vehicle cannot complete a right turn without swinging into another lane, the DRIVER of a truck or bus MUST turn slowly and take the extra width on completion rather than swinging left at the start, keeping the rear close to the curb.
- C64 (TURN-USER-07): WHEN a turn would cross a track in the path of an approaching light-rail vehicle or train, the DRIVER MUST NOT turn in front of the approaching rail vehicle.

## Covered gold rules (30)

- TURN-SIG-01 ← C37
- TURN-SIG-03 ← C37, C38
- TURN-SIG-04 ← C32
- TURN-SIG-05 ← C43
- TURN-SIG-06 ← C34
- TURN-SIG-07 ← C33
- TURN-SIG-08 ← C33
- TURN-SIG-09 ← C33
- TURN-SIG-11 ← C34
- TURN-SIGN-02 ← C23
- TURN-SIGN-03 ← C23
- TURN-SIGN-04 ← C24
- TURN-SIGN-05 ← C24
- TURN-SIGN-06 ← C24
- TURN-SIGN-08 ← C27
- TURN-SIGN-12 ← C46
- TURN-PROC-01 ← C1
- TURN-PROC-02 ← C2
- TURN-PROC-03 ← C3
- TURN-IND-01 ← C8
- TURN-IND-05 ← C67
- TURN-RT-01 ← C9, C15
- TURN-RT-02 ← C6
- TURN-RT-03 ← C15
- TURN-LT-01 ← C9, C19
- TURN-LT-02 ← C6
- TURN-LT-03 ← C19
- TURN-LT-04 ← C43
- TURN-USER-02 ← C61
- TURN-USER-05 ← C59

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| YIELD | YIELD |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| IMPROVED SHOULDER | (no gold equivalent) |
| U-TURN | U-TURN |
| IMMEDIATE HAZARD | (no gold equivalent) |
