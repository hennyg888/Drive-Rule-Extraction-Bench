# Semantic match: tx_turning_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 6 covered, 1 partial, 53 missing |
| Extracted rules (15) | 4 match, 1 conflict, 0 duplicate, 2 out of scope, 8 extra |

## Partial gold rules (1)

- **TURN-SIG-03** (condition; conditions and exceptions): C2 requires "way is clear of conflicting traffic and pedestrians" only for right turns on red; gold applies "WHEN turning on a steady red light".
  - gold: WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.
  - C2 (TURN-GEN-02): WHEN facing a RED TRAFFIC CONTROL SIGNAL AND the DRIVER has come to a complete stop AND the way is clear of conflicting traffic and pedestrians, the DRIVER MAY make a right turn onto a perpendicular street, UNLESS a NO TURN ON RED sign is posted.

## Conflicting extracted rules (1)

- **C3 (TURN-GEN-03): WHEN facing a RED TRAFFIC CONTROL SIGNAL, the DRIVER MUST NOT make a left turn, UNLESS a sign permits a left turn on red.** (action; faithfulness): C3 says "MUST NOT make a left turn" on red unless signed; gold says "MAY turn left" on red between one-way streets.
  - gold TURN-SIG-02: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.

## Missing gold rules (53)

- TURN-SIG-02: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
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
- TURN-PROC-07: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-PROC-10: WHEN completing a turn, the DRIVER MUST finish the turn in the proper lane.
- TURN-IND-01: WHEN about to make a turn, the DRIVER MUST signal the direction of the turn continuously for at least 100 feet before turning.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-RT-01: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
- TURN-RT-02: WHEN about to start a right turn, the DRIVER MUST look both ways.
- TURN-LT-01: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
- TURN-LT-02: WHEN about to start a left turn, the DRIVER MUST look in all directions.
- TURN-LT-03: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
- TURN-LT-05: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-LT-07: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
- TURN-LT-08: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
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

## Duplicates (0)

None.

## Out of scope (2)

- C1 (TURN-GEN-01): WHEN about to make a turn from a through highway or when making a turn from any street or highway, the DRIVER MUST give a distinct hand and arm signal in advance and continue such signal until the movement has been completed. — about hand and arm signals, a human technique
- C13 (TURN-YIEL-03): WHEN entering an INTERSECTION where vehicles are already proceeding through it, the DRIVER MUST yield the right-of-way to those vehicles. — general intersection right-of-way, applies whatever the driver is heading for

## Extra (no gold equivalent) (8)

- C5 (TURN-PROC-02): WHEN making a left turn, the DRIVER MUST approach the turn as close as practicable to the centerline of the roadway and make the turn into the nearest LANE lawfully available in the direction of travel.
- C6 (TURN-PROC-03): WHEN making a turn, the DRIVER SHOULD keep the turn within reasonable limits so as not to endanger any other person or property lawfully using the highway.
- C7 (TURN-LOC-01): WHEN on a curve or on the upgrade side of a crest of a hill where the DRIVER cannot see approaching vehicles for at least 200 feet, the DRIVER MUST NOT make a U-turn.
- C8 (TURN-LOC-02): WHEN in a business district, the DRIVER MUST NOT make a U-turn, UNLESS the U-turn can be made safely and without interfering with the normal flow of traffic.
- C10 (TURN-LOC-04): WHEN making a U-turn on a two-lane road, the DRIVER MUST cross only a BROKEN LINE centerline.
- C12 (TURN-YIEL-02): WHEN turning into a PEDESTRIAN CROSSING where pedestrians are present, the DRIVER MUST yield the right-of-way to pedestrians.
- C14 (TURN-MARK-01): WHEN a dedicated turn LANE is provided, the DRIVER MUST use the designated turn LANE for the intended turn.
- C15 (TURN-MARK-02): WHEN in a dedicated turn LANE, the DRIVER MUST NOT pass another vehicle.

## Covered gold rules (6)

- TURN-SIG-01 ← C2
- TURN-SIG-05 ← C11
- TURN-SIG-06 ← C11
- TURN-SIGN-03 ← C9
- TURN-RT-03 ← C4
- TURN-LT-04 ← C11

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| LANE | (no gold equivalent) |
| PEDESTRIAN CROSSING | (no gold equivalent) |
| MEDIAN | (no gold equivalent) |
