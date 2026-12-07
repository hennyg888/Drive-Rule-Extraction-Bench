# Semantic match: tx_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 17 covered, 13 partial, 30 missing |
| Extracted rules (51) | 21 match, 0 conflict, 0 duplicate, 20 out of scope, 10 extra |

## Partial gold rules (13)

- **TURN-SIG-02** (strength; strength): C28 says "MAY ONLY turn left" on red; gold grants a plain permission "MAY turn left".
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C28 (TURN-LITE-07): WHEN facing only a steady red signal AND both intersecting streets are one-way AND a left turn is otherwise permissible AND the DRIVER has stopped as required AND the INTERSECTION can be entered safely AND PEDESTRIANS lawfully in an adjacent CROSSWALK and other traffic lawfully using the INTERSECTION have been yielded to, the DRIVER MAY ONLY turn left, UNLESS a sign prohibits the turn on red.
- **TURN-SIG-07** (strength; strength): C23 says "MAY ONLY enter cautiously"; gold says "MAY proceed carefully in the direction of the arrow".
  - gold: WHEN a green arrow is displayed at the same time as a red light AND the DRIVER has given the RIGHT-OF-WAY to other vehicles and PEDESTRIANS, the DRIVER MAY proceed carefully in the direction of the arrow.
  - C23 (TURN-LITE-02): WHEN facing a green arrow displayed alone or with another signal AND the intended turn is indicated by the arrow or permitted by another signal displayed at the same time, the DRIVER MAY ONLY enter cautiously to make the permitted turn after yielding to PEDESTRIANS lawfully in an adjacent CROSSWALK and to other traffic lawfully using the INTERSECTION.
- **TURN-SIGN-02** (exception; conditions and exceptions): C16 adds "UNLESS a police officer directs the DRIVER to make it"; gold "MUST NOT turn left" has no exception.
  - gold: WHEN at an intersection where a no-left-turn sign, a left-turn arrow in a red circle with a red slash, is posted, the DRIVER MUST NOT turn left.
  - C16 (TURN-MARK-01): WHEN an OFFICIAL DEVICE prohibits the intended right turn, left turn or U-TURN under the displayed conditions, the DRIVER MUST NOT make the prohibited turn, UNLESS a police officer directs the DRIVER to make it.
- **TURN-SIGN-03** (exception; conditions and exceptions): C16 adds "UNLESS a police officer directs the DRIVER"; gold "MUST NOT make a U-TURN" has no exception.
  - gold: WHEN at an intersection where a no-U-TURN sign, a U-shaped arrow in a red circle with a red slash, is posted, the DRIVER MUST NOT make a U-TURN.
  - C16 (TURN-MARK-01): WHEN an OFFICIAL DEVICE prohibits the intended right turn, left turn or U-TURN under the displayed conditions, the DRIVER MUST NOT make the prohibited turn, UNLESS a police officer directs the DRIVER to make it.
- **TURN-SIGN-12** (condition; conditions and exceptions): C37 applies only "at an uncontrolled INTERSECTION"; gold applies at any T intersection on the street that ends.
  - gold: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
  - C37 (TURN-YLD-06): WHEN turning from a ROADWAY that ends at an uncontrolled INTERSECTION with a through ROADWAY, the DRIVER MUST stop and yield to traffic that has entered or is approaching on the through ROADWAY before turning when safe.
- **TURN-PROC-06** (action; faithfulness): C5/C6 require approaching in the right or leftmost lane but omit gold's "well in advance of the turn".
  - gold: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
  - C5 (TURN-POS-01): WHEN making a right turn at an INTERSECTION, the DRIVER MUST make both the approach and the turn as closely as practicable to the right-hand curb or edge of the ROADWAY, UNLESS an OFFICIAL DEVICE directs a different course.
  - C6 (TURN-POS-02): WHEN making a left turn at an INTERSECTION, the DRIVER MUST approach in the extreme left-hand lane lawfully available to traffic moving in the DRIVER's direction and turn after entering the INTERSECTION so as to leave it in a lane lawfully available to traffic moving in the intended direction on the ROADWAY being entered, UNLESS an OFFICIAL DEVICE directs a different course.
- **TURN-PROC-07** (action; faithfulness): C3 says "drive at an appropriate reduced speed"; gold requires slowing "at least 100 feet from the corner".
  - gold: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
  - C3 (TURN-GEN-03): WHEN approaching and crossing an INTERSECTION to turn, the DRIVER MUST drive at an appropriate reduced speed.
- **TURN-RT-01** (action; faithfulness): C5 requires approaching close to the right curb but omits gold's "signal for a lane change well ahead".
  - gold: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
  - C5 (TURN-POS-01): WHEN making a right turn at an INTERSECTION, the DRIVER MUST make both the approach and the turn as closely as practicable to the right-hand curb or edge of the ROADWAY, UNLESS an OFFICIAL DEVICE directs a different course.
- **TURN-LT-01** (action; faithfulness): C6 requires approaching in the extreme left lane but omits gold's "signal for a lane change well ahead".
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C6 (TURN-POS-02): WHEN making a left turn at an INTERSECTION, the DRIVER MUST approach in the extreme left-hand lane lawfully available to traffic moving in the DRIVER's direction and turn after entering the INTERSECTION so as to leave it in a lane lawfully available to traffic moving in the intended direction on the ROADWAY being entered, UNLESS an OFFICIAL DEVICE directs a different course.
- **TURN-LT-02** (action; faithfulness): C4 says "look in both directions"; gold says "look in all directions" before a left turn.
  - gold: WHEN about to start a left turn, the DRIVER MUST look in all directions.
  - C4 (TURN-GEN-04): WHEN about to begin a right or left turn, the DRIVER MUST look in both directions for traffic and PEDESTRIANS before starting the turn.
- **TURN-LT-05** (action; faithfulness): C6 says leave "in a lane lawfully available"; gold adds the lane "in which the DRIVER will interfere the least".
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C6 (TURN-POS-02): WHEN making a left turn at an INTERSECTION, the DRIVER MUST approach in the extreme left-hand lane lawfully available to traffic moving in the DRIVER's direction and turn after entering the INTERSECTION so as to leave it in a lane lawfully available to traffic moving in the intended direction on the ROADWAY being entered, UNLESS an OFFICIAL DEVICE directs a different course.
- **TURN-USER-07** (condition; conditions and exceptions): C47 applies when the truck "is turning right or swinging left"; gold applies whenever there is "a possibility" it might turn right.
  - gold: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
  - C47 (TURN-USER-05): WHEN a large truck ahead is turning right or swinging left to prepare for a right turn, the DRIVER MUST NOT move into the space between the truck and the right curb or edge of the ROADWAY to pass it.
- **TURN-USER-08** (condition; conditions and exceptions): C48 adds "WHEN traveling slower than other traffic"; gold permits the cyclist's move whenever preparing a left turn.
  - gold: WHEN preparing for a left turn at an intersection or onto a private road or driveway, the CYCLIST MAY leave the right side of the road, change lanes and take the full lane.
  - C48 (TURN-USER-06): WHEN traveling slower than other traffic AND preparing to turn left at an INTERSECTION or onto a private road or driveway, the CYCLIST MAY move away from the right curb or edge of the ROADWAY into a lawful left-turn position when the move can be made safely.

## Conflicting extracted rules (0)


## Missing gold rules (30)

- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-04: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-06: WHEN driving in the right lane where a "Right Lane Must Turn Right" sign is posted, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-PROC-01: WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-PROC-10: WHEN completing a turn, the DRIVER MUST finish the turn in the proper lane.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-LT-03: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-LT-07: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
- TURN-LT-08: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
- TURN-USER-01: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
- TURN-USER-02: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-04: WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (0)

None.

## Out of scope (20)

- C12 (TURN-IND-02): WHEN required to give a turn signal, the DRIVER MUST signal with approved signal lamps or by the prescribed hand-and-arm method, UNLESS the vehicle's dimensions require signaling with lamps. — about choosing hand-and-arm signals versus lamps, a human technique
- C14 (TURN-IND-04): WHEN giving an authorized hand-and-arm signal for a left turn, the DRIVER MUST extend the hand and arm horizontally from the left side. — hand-and-arm signal technique
- C15 (TURN-IND-05): WHEN giving an authorized hand-and-arm signal for a right turn, the DRIVER MUST extend the hand and arm upward from the left side, UNLESS the DRIVER is a CYCLIST extending the right hand and arm horizontally. — hand-and-arm signal technique
- C26 (TURN-LITE-05): WHEN approaching to turn AND facing only a steady red signal, the DRIVER MUST come to a complete stop at the clearly marked stop line or, if there is no such line, before entering the near-side CROSSWALK or the INTERSECTION if there is no CROSSWALK, UNLESS a police officer directs the DRIVER to proceed. — stopping behind the stop line at red applies whatever the driver is heading for
- C29 (TURN-LITE-08): WHEN approaching an INTERSECTION to turn AND facing a flashing red signal, the DRIVER MUST stop at the clearly marked stop line or, if none, before the near-side CROSSWALK or, if neither is present, at the nearest point with a view of approaching traffic before entering, then apply the right-of-way rules for proceeding from a stop sign, UNLESS a police officer directs the DRIVER to proceed. — flashing red stop rule applies whatever the driver is heading for
- C30 (TURN-LITE-09): WHEN approaching an INTERSECTION to turn AND facing a flashing circular yellow signal, the DRIVER MAY ONLY proceed with caution while observing the applicable right-of-way and turn rules. — flashing yellow ball rule applies whatever the driver is heading for
- C31 (TURN-LITE-10): WHEN approaching an INTERSECTION to turn AND a traffic-control signal is present but displays no indication in any signal head, the DRIVER MUST stop and yield and turn only when the INTERSECTION can be entered safely without interference or collision with traffic using a different street or ROADWAY, UNLESS a police officer directs the DRIVER to proceed. — dark signal stop rule applies to all drivers, not turning
- C33 (TURN-YLD-02): WHEN approaching an INTERSECTION to turn AND a stop sign controls the approach, the DRIVER MUST stop before entering the near-side CROSSWALK or, if none, at the clearly marked stop line or, if neither is present, at the nearest point to the intersecting ROADWAY with a view of approaching traffic, then yield to vehicles that have entered from another highway or are approaching closely enough to be an immediate hazard, UNLESS a police officer or traffic-control signal directs the DRIVER to proceed. — stop sign stop-line rule applies whatever the driver is heading for
- C34 (TURN-YLD-03): WHEN approaching an INTERSECTION to turn AND a yield sign controls the approach, the DRIVER MUST slow to a speed reasonable for existing conditions, stop at the prescribed stop location if safety requires and give way to vehicles in the INTERSECTION or approaching on another highway closely enough to be an immediate hazard. — yield sign rule applies whatever the driver is heading for
- C35 (TURN-YLD-04): WHEN turning from an all-way stop AND another vehicle stopped first or a vehicle on the right stopped at the same time, the DRIVER MUST let that vehicle proceed first before making the turn. — all-way stop priority applies to all drivers, not turning
- C36 (TURN-YLD-05): WHEN approaching an uncontrolled INTERSECTION to turn AND a vehicle from the right has entered the INTERSECTION or is approaching closely enough to be a hazard, the DRIVER MUST stop and grant that vehicle immediate use of the INTERSECTION before turning. — uncontrolled intersection priority applies to all drivers
- C38 (TURN-YLD-07): WHEN turning from an unpaved ROADWAY onto a paved ROADWAY at an uncontrolled INTERSECTION, the DRIVER MUST stop and yield to traffic that has entered or is approaching on the paved ROADWAY before turning when safe. — unpaved-to-paved priority applies whatever the driver is heading for
- C39 (TURN-YLD-08): WHEN turning at an uncontrolled INTERSECTION from a one-lane or two-lane ROADWAY onto a divided highway or a ROADWAY with three or more marked traffic lanes, the DRIVER MUST stop and yield to traffic that has entered or is approaching on the divided highway or the ROADWAY with three or more marked lanes before turning when safe. — narrow-to-major road priority applies whatever the driver is heading for
- C40 (TURN-YLD-09): WHEN about to turn onto a highway from an alley, building, private road or driveway AND a vehicle is approaching on that highway, the DRIVER MUST yield the right-of-way to the approaching vehicle. — entering a road from a driveway or alley is out of scope
- C41 (TURN-YLD-10): WHEN emerging from an alley, driveway or building in a business or residence district to turn onto a street, the DRIVER MUST stop before moving onto the sidewalk or the sidewalk area extending across the exit. — emerging from an alley or driveway is out of scope
- C42 (TURN-YLD-11): WHEN turning on an access or feeder road of a controlled-access highway AND another vehicle is entering or about to enter that road from the highway or leaving or about to leave that road to enter the highway, the DRIVER MUST yield the right-of-way to that vehicle. — frontage-road ramp priority applies whatever the driver is heading for
- C43 (TURN-USER-01): WHEN turning across a CROSSWALK where no traffic-control signal is in place or operating AND a PEDESTRIAN is crossing on the half of the ROADWAY in which the vehicle is traveling or is approaching from the opposite half closely enough to be in danger, the DRIVER MUST stop and yield the right-of-way to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C44 (TURN-USER-02): WHEN turning across the path of a PEDESTRIAN lawfully crossing on a walk indication or lawfully finishing a crossing begun on a walk indication, the DRIVER MUST yield the right-of-way to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C45 (TURN-USER-03): WHEN turning into or out of an alley, building, private road or driveway AND a PEDESTRIAN is approaching on the sidewalk extending across the entrance or exit, the DRIVER MUST stop and yield the right-of-way to the PEDESTRIAN. — driveway and alley pedestrian yielding is out of scope
- C49 (TURN-USER-07): WHEN preparing to turn or completing a turn AND an authorized emergency vehicle is immediately approaching with the required audible and visual signals or a police vehicle is lawfully using an audible or visual signal, the DRIVER MUST yield and immediately pull parallel to and as close as possible to the right-hand edge or curb clear of the INTERSECTION, stop and remain stopped until the emergency vehicle has passed, UNLESS a police officer directs otherwise. — yielding to emergency vehicles applies whatever the driver is heading for

## Extra (no gold equivalent) (10)

- C1 (TURN-GEN-01): WHEN turning at an INTERSECTION OR turning into an alley, private road or driveway OR otherwise turning from a direct course, the DRIVER MUST NOT make the turn, UNLESS the movement can be made safely.
- C2 (TURN-GEN-02): WHEN a police officer is lawfully directing the DRIVER's turning movement, the DRIVER MUST follow the officer's direction even if an OFFICIAL DEVICE indicates otherwise.
- C7 (TURN-POS-03): WHEN making a left turn at an INTERSECTION, the DRIVER MUST turn to the left of the center of the INTERSECTION when practicable, UNLESS an OFFICIAL DEVICE directs a different course.
- C10 (TURN-POS-06): WHEN decelerating before making a right turn AND using the IMPROVED SHOULDER to the right of the main traveled portion is necessary AND that use can be made safely, the DRIVER MAY drive on the IMPROVED SHOULDER to decelerate.
- C13 (TURN-IND-03): WHEN a turn signal is required AND either vehicle dimension exceeds its applicable limit of 24 inches from the center of the top of the steering post to the left outside limit of the body, cab or load or 14 feet from that center to the rear limit of the body or load, the DRIVER MUST give the turn signal with approved signal lamps.
- C17 (TURN-MARK-02): WHEN an OFFICIAL DEVICE prescribes movements from the DRIVER's lane OR an OFFICIAL DEVICE prescribes the course of a turn, the DRIVER MUST make only a permitted movement from that lane and follow any prescribed turn course, UNLESS a police officer directs a different movement.
- C19 (TURN-MARK-04): WHEN making a lawful left turn into or out of an alley, private road or driveway AND the crossing can be made safely, the DRIVER MAY cross a no-passing pavement marking including a single or double solid yellow line.
- C25 (TURN-LITE-04): WHEN approaching an INTERSECTION to turn AND the signal governing the turn changes to steady yellow before the DRIVER enters AND the DRIVER can stop safely, the DRIVER MUST stop before entering the INTERSECTION or the near-side CROSSWALK.
- C50 (TURN-UTRN-01): WHEN approaching a curve or the crest of a grade AND the vehicle is not visible to another DRIVER approaching from either direction within 500 feet, the DRIVER MUST NOT make a U-TURN.
- C51 (TURN-UTRN-02): WHEN making a U-TURN where an OFFICIAL DEVICE directs U-turning traffic to yield to right-turning traffic, the DRIVER MUST yield to conflicting right-turning traffic before completing the U-TURN.

## Covered gold rules (17)

- TURN-SIG-01 ← C27
- TURN-SIG-03 ← C27, C28
- TURN-SIG-04 ← C22
- TURN-SIG-05 ← C32
- TURN-SIG-06 ← C24, C32
- TURN-SIG-11 ← C24
- TURN-SIGN-01 ← C21
- TURN-SIGN-08 ← C18
- TURN-SIGN-13 ← C20
- TURN-PROC-02 ← C8
- TURN-PROC-03 ← C8
- TURN-PROC-05 ← C9
- TURN-IND-01 ← C11
- TURN-RT-02 ← C4
- TURN-RT-03 ← C5
- TURN-LT-04 ← C32
- TURN-USER-05 ← C46

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| OFFICIAL DEVICE | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
| IMPROVED SHOULDER | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
