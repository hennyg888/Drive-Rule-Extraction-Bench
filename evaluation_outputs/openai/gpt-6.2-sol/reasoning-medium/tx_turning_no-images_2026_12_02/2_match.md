# Semantic match: tx_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 51 covered, 4 partial, 5 missing |
| Extracted rules (82) | 50 match, 0 conflict, 0 duplicate, 18 out of scope, 14 extra |

## Partial gold rules (4)

- **TURN-PROC-04** (strength; strength): C7 says "MUST ... moving over sooner when traffic is moving faster"; gold says "SHOULD move into the proper lane sooner".
  - gold: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
  - C7 (TURN-PREP-07): WHEN approaching a planned turn, the DRIVER MUST move into the proper lane as soon as possible, moving over sooner when traffic is moving faster.
- **TURN-PROC-06** (condition; conditions and exceptions): C46 narrows to "multilane one-way road marked with broken white lane lines"; gold applies to any "one-way road".
  - gold: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
  - C46 (TURN-LANE-11): WHEN preparing to turn from a multilane one-way road marked with broken white lane lines, the DRIVER MUST move into the lane closest to the intended turn well in advance, UNLESS applicable signs or markings permit use of another lane for the turn.
- **TURN-LT-05** (condition; conditions and exceptions): C57 limits to "from a two-way road onto a two-way road"; gold applies to "completing a left turn" generally.
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C57 (TURN-LEFT-05): WHEN completing a left turn from a two-way road onto a two-way road, the DRIVER SHOULD enter to the right of the destination road's center line in the lane that interferes least with other traffic.
- **TURN-USER-05** (strength; strength): C70 says "SHOULD ... rather than turning directly across its path"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C70 (TURN-SPEC-10): WHEN preparing to turn right where bicycle traffic is traveling alongside or across the intended turn path, the DRIVER SHOULD slow down and merge with bicycle traffic for a safe right turn rather than turning directly across its path.

## Conflicting extracted rules (0)


## Missing gold rules (5)

- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIG-11: WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.

## Duplicates (0)

None.

## Out of scope (18)

- C2 (TURN-PREP-02): WHEN signaling a turn, the DRIVER MAY use turn signal lights or hand and arm signals. — permission to use hand and arm signals, a human technique
- C3 (TURN-PREP-03): WHEN using a hand and arm signal before turning, the DRIVER MUST extend the hand and arm well out of the window, hold the signal until close enough for others to know the turning intention, and end the signal before turning so both hands are on the wheel. — hand and arm signal technique and hand position
- C18 (TURN-ROW-07): WHEN turning onto a road, street, or highway from a private road, alley, building, or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and pedestrians. — entering a road from a driveway or alley, out of scope per notes
- C20 (TURN-ROW-09): WHEN turning across the path of a PEDESTRIAN at an intersection with no signs or signals controlling pedestrian entry to the crosswalk OR turning across the path of a PEDESTRIAN who has a walk signal OR turning across the path of a PEDESTRIAN who has a green light and no pedestrian control signal OR turning across the path of a PEDESTRIAN still in the crosswalk after the light changes, the DRIVER MUST YIELD to that PEDESTRIAN. — pedestrians' right of way at crosswalks, out of scope per notes
- C61 (TURN-SPEC-01): WHEN making a turn for which an advisory speed sign gives a speed, the DRIVER SHOULD NOT exceed the advisory speed shown for the turn. — advisory speed for a bend in the road
- C62 (TURN-SPEC-02): WHEN driving on a wet road under a warning for slippery conditions, the DRIVER MUST NOT turn suddenly. — sudden steering on slippery road, not a turning maneuver
- C63 (TURN-SPEC-03): WHEN driving on a road surface covered with loose gravel, the DRIVER MUST NOT make sharp turns. — sharp steering on gravel, not a turning maneuver
- C64 (TURN-SPEC-04): WHEN driving at a bridge posted with a warning for ice, the DRIVER SHOULD NOT make sharp or sudden steering movements. — steering on icy bridge
- C67 (TURN-SPEC-07): WHEN positioning for a turn near a truck, the DRIVER MUST NOT cut in front of the truck. — cutting in front of a truck, out of scope per notes
- C71 (TURN-ROND-01): WHEN approaching a ROUNDABOUT, the DRIVER MUST slow down, observe posted advisory speeds, and YIELD to traffic already in the circle. — roundabout entry, out of scope per notes
- C72 (TURN-ROND-02): WHEN entering a ROUNDABOUT, the DRIVER MUST wait for an acceptable gap before entering and travel counterclockwise around the circle. — roundabout entry and circulation
- C74 (TURN-ROND-04): WHEN approaching or exiting a ROUNDABOUT, the DRIVER MUST observe traffic signs and pavement markings and look for bicyclists and pedestrians using the approach or exit crosswalk. — general roundabout approach observation, not the exit turn
- C75 (TURN-ROND-05): WHEN approaching a multilane ROUNDABOUT, the DRIVER MUST use the advance lane movement sign to choose the correct entry lane. — roundabout entry lane choice
- C76 (TURN-ROND-06): WHEN driving in the circle of a multilane ROUNDABOUT, the DRIVER MUST NOT change lanes. — roundabout circulation
- C77 (TURN-ROND-07): WHEN navigating a ROUNDABOUT near a large vehicle that needs more than one lane to travel around the circle, the DRIVER MUST give the large vehicle space to complete its maneuver. — roundabout circulation
- C78 (TURN-ROND-08): WHEN inside a ROUNDABOUT AND an emergency vehicle requires the driver to pull over, the DRIVER MUST clear the circle before pulling over for the emergency vehicle. — emergency vehicles in roundabout circulation
- C81 (TURN-BIKE-03): WHEN signaling an intended right turn, the CYCLIST MUST signal with the left arm pointing up or the right arm pointing horizontally. — cyclist arm signals, a human technique
- C82 (TURN-BIKE-04): WHEN preparing to turn left, the CYCLIST MUST signal the turn with the left arm pointing horizontally. — cyclist arm signals, a human technique

## Extra (no gold equivalent) (14)

- C12 (TURN-ROW-01): WHEN preparing to turn AND another driver who should yield does not do so, the DRIVER MUST YIELD to that driver.
- C13 (TURN-ROW-02): WHEN turning at an intersection from a single- or two-lane road that intersects a divided road or a road with three or more lanes, the DRIVER MUST YIELD to vehicles traveling on the divided road or the road with three or more lanes.
- C14 (TURN-ROW-03): WHEN turning from an unpaved road onto an intersecting paved road, the DRIVER MUST YIELD to vehicles traveling on the paved road.
- C15 (TURN-ROW-04): WHEN approaching to turn at an intersection not controlled by signs, signals, lane-count priority, or paved-road priority, the DRIVER MUST YIELD to vehicles that have entered or are approaching the intersection on the right.
- C16 (TURN-ROW-05): WHEN preparing to turn at an intersection not controlled by signs, signals, lane-count priority, or paved-road priority, the DRIVER MUST check for vehicles approaching from the left and make sure any driver who owes the right-of-way yields before proceeding.
- C21 (TURN-ROW-10): WHEN preparing to turn or turning AND a PEDESTRIAN is crossing or trying to cross the street in the turn path, the DRIVER MUST slow down, use the horn if necessary, and be prepared to stop.
- C22 (TURN-ROW-11): WHEN turning toward a PEDESTRIAN crossing or attempting to cross the street, the DRIVER MUST take the necessary precautions to avoid injuring or endangering the PEDESTRIAN and come to a full stop if only stopping can avoid the injury or danger.
- C23 (TURN-SIG-01): WHEN turning at an intersection controlled by traffic signs or signals, the DRIVER MUST obey the signs and signals governing the turn, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C27 (TURN-SIG-05): WHEN preparing to turn at a flashing red light, the DRIVER MUST stop completely behind the white stop line if present or otherwise before entering the crosswalk or intersection, then proceed only when safe, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C28 (TURN-SIG-06): WHEN approaching a steady yellow light to turn AND a safe stop can be made, the DRIVER MUST stop behind the white stop line if present or otherwise before entering the nearest crosswalk, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C29 (TURN-SIG-07): WHEN approaching a steady yellow light to make a permitted turn AND a safe stop cannot be made, the DRIVER MAY proceed cautiously through the intersection before the light changes to red.
- C30 (TURN-SIG-08): WHEN approaching a flashing yellow light to make a permitted turn, the DRIVER MUST slow down and proceed with caution, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C33 (TURN-SIG-11): WHEN preparing to turn on a steady green light, the DRIVER MUST watch for cars and pedestrians in the intersection and for drivers entering against the red light.
- C47 (TURN-LANE-12): WHEN the intended turn would cross a single solid white line, the DRIVER SHOULD NOT cross the line, UNLESS avoiding the crossing is not possible.

## Covered gold rules (51)

- TURN-SIG-01 ← C25
- TURN-SIG-02 ← C26
- TURN-SIG-03 ← C24
- TURN-SIG-04 ← C32
- TURN-SIG-05 ← C17
- TURN-SIG-06 ← C31
- TURN-SIG-07 ← C34
- TURN-SIG-09 ← C35
- TURN-SIG-10 ← C44
- TURN-SIGN-01 ← C36
- TURN-SIGN-02 ← C39
- TURN-SIGN-03 ← C40
- TURN-SIGN-04 ← C37
- TURN-SIGN-05 ← C38
- TURN-SIGN-06 ← C45
- TURN-SIGN-07 ← C41
- TURN-SIGN-08 ← C42
- TURN-SIGN-09 ← C43
- TURN-SIGN-11 ← C48
- TURN-SIGN-12 ← C19
- TURN-PROC-01 ← C5
- TURN-PROC-02 ← C6
- TURN-PROC-03 ← C7
- TURN-PROC-05 ← C8
- TURN-PROC-07 ← C9, C50, C54
- TURN-PROC-08 ← C10
- TURN-PROC-09 ← C11
- TURN-PROC-10 ← C11
- TURN-IND-01 ← C1
- TURN-IND-02 ← C1
- TURN-IND-03 ← C4
- TURN-IND-05 ← C73
- TURN-RT-01 ← C49
- TURN-RT-02 ← C51
- TURN-RT-03 ← C52
- TURN-LT-01 ← C53
- TURN-LT-02 ← C55
- TURN-LT-03 ← C56
- TURN-LT-04 ← C17
- TURN-LT-06 ← C58
- TURN-LT-07 ← C59
- TURN-LT-08 ← C60
- TURN-USER-01 ← C68
- TURN-USER-02 ← C55, C68
- TURN-USER-03 ← C69
- TURN-USER-04 ← C70
- TURN-USER-06 ← C17
- TURN-USER-07 ← C66
- TURN-USER-08 ← C80
- TURN-USER-09 ← C79
- TURN-COND-01 ← C65

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
