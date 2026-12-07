# Semantic match: tx_turning_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 51 covered, 8 partial, 1 missing |
| Extracted rules (94) | 50 match, 0 conflict, 0 duplicate, 22 out of scope, 22 extra |

## Partial gold rules (8)

- **TURN-SIG-10** (strength; strength): C28 only says "MAY make the left TURN" on green; gold says "MUST NOT turn left, UNLESS a green signal" is shown.
  - gold: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
  - C28 (TURN-SIG-16): WHEN a Left Turn Signal sign identifies the applicable signal AND that signal shows green, the DRIVER MAY make the left TURN subject to the applicable yielding rules.
- **TURN-PROC-04** (strength; strength): C50 says "MUST ... moving over sooner when traffic is moving faster"; gold says "SHOULD move into the proper lane sooner".
  - gold: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
  - C50 (TURN-PROC-07): WHEN approaching a planned TURN, the DRIVER MUST move into the proper lane as soon as possible, moving over sooner when traffic is moving faster.
- **TURN-PROC-06** (condition; conditions and exceptions): C56 narrows to a one-way road "whose lanes are marked with broken white lines"; gold applies to any "one-way road".
  - gold: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
  - C56 (TURN-PATH-01): WHEN preparing to TURN from a one-way road whose lanes are marked with broken white lines, the DRIVER MUST move into the lane closest to the intended TURN well in advance, UNLESS applicable signs or markings permit a different turn lane.
- **TURN-USER-02** (condition; granularity): C85 asks to "check mirrors and the BLIND SPOT for motorcycles" generally; gold requires looking "in all directions" when turning left across approaching traffic.
  - gold: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
  - C85 (TURN-USER-04): WHEN at an intersection OR preparing to enter or leave a lane to make a TURN, the DRIVER MUST check mirrors and the BLIND SPOT for motorcycles and take a second look before turning at an intersection, particularly before turning left.
- **TURN-USER-03** (condition; conditions and exceptions): C86 limits to "preparing to TURN across an approaching motorcycle's path"; gold applies whenever "a MOTORCYCLE shows a flashing turn signal".
  - gold: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
  - C86 (TURN-USER-05): WHEN preparing to TURN across an approaching motorcycle's path AND the motorcycle's turn signal is flashing, the DRIVER MUST wait until sure the motorcycle is going to TURN before proceeding in reliance on its signal.
- **TURN-USER-05** (strength; strength): C87 says "SHOULD ... instead of cutting directly across its path"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C87 (TURN-USER-06): WHEN preparing to TURN right where bicycle traffic is traveling alongside or near the intended turn path, the DRIVER SHOULD slow down and merge with bicycle traffic before turning instead of cutting directly across its path.
- **TURN-USER-07** (strength; strength): C83 says "SHOULD NOT pass the truck on its right"; gold says "MUST NOT pass the truck on the right".
  - gold: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
  - C83 (TURN-USER-02): WHEN a truck ahead may be preparing to make a right TURN, the DRIVER SHOULD NOT pass the truck on its right.
- **TURN-COND-01** (strength; strength): C72 says "MUST take precautions ... start slowing down"; gold says "SHOULD take precautions".
  - gold: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.
  - C72 (TURN-HAZ-04): WHEN approaching a TURN in winter driving conditions, the DRIVER MUST take precautions for possible ice, especially on bridges and in shaded areas, and start slowing down before reaching the turning point.

## Conflicting extracted rules (0)


## Missing gold rules (1)

- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.

## Duplicates (0)

None.

## Out of scope (22)

- C8 (TURN-YLD-08): WHEN turning onto a road, street, or highway from a private road, alley, building, or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and pedestrians. — entering a road from a driveway or alley is out of scope
- C10 (TURN-YLD-10): WHEN turning across a PEDESTRIAN's path at an intersection AND there is no sign or signal controlling the PEDESTRIAN's entry into the CROSSWALK, the PEDESTRIAN has a WALK SIGNAL, the PEDESTRIAN has a green light with no separate pedestrian signal, or the light changed after the PEDESTRIAN entered the CROSSWALK, the DRIVER MUST YIELD to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C11 (TURN-YLD-11): WHEN a TURN leads across a marked CROSSWALK with a Yield Here to Pedestrians sign and advance yield line AND a PEDESTRIAN is crossing, the DRIVER MUST YIELD at the advance yield line. — pedestrians' right of way at crosswalks is out of scope
- C12 (TURN-YLD-12): WHEN a TURN leads across an unsignalized CROSSWALK with an in-street or overhead pedestrian yield sign AND a PEDESTRIAN is crossing, the DRIVER MUST YIELD to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C14 (TURN-SIG-02): WHEN approaching a PEDESTRIAN HYBRID BEACON displaying alternating flashing red before turning across its CROSSWALK, the DRIVER MUST stop and proceed only if the CROSSWALK is clear. — pedestrian crosswalk beacon applies regardless of turning
- C15 (TURN-SIG-03): WHEN approaching a steady red light to make a TURN, the DRIVER MUST stop behind the STOP LINE if present, otherwise before entering the CROSSWALK or intersection, UNLESS a green arrow is displayed for the intended TURN OR a law enforcement officer directing traffic instructs otherwise. — stopping behind a stop line is out of scope
- C45 (TURN-PROC-02): WHEN signaling an intended TURN, the DRIVER MAY use the turn signal lights or the appropriate hand and arm signal. — concerns hand and arm signals, a human technique
- C46 (TURN-PROC-03): WHEN using a hand and arm signal for a TURN, the DRIVER MUST extend the left arm well out of the driver-side window, pointing it horizontally for a left TURN or bending it upward for a right TURN. — hand and arm signal positions
- C52 (TURN-PROC-09): WHEN using a hand signal for a TURN, the DRIVER MUST hold it until close enough to the intersection for others to know the intended movement, then release it before turning and use both hands on the wheel. — hand signal and hands on wheel
- C61 (TURN-PATH-06): WHEN making a right TURN, the DRIVER MUST use both hands on the steering wheel. — hand positions on the wheel
- C69 (TURN-HAZ-01): WHEN driving on a wet road marked by a slippery-road warning sign, the DRIVER MUST NOT TURN suddenly. — sudden turning means steering, out of scope
- C70 (TURN-HAZ-02): WHEN driving on a road surface covered with loose gravel, the DRIVER MUST NOT make a sharp TURN. — sharp turning means steering, out of scope
- C71 (TURN-HAZ-03): WHEN on a bridge marked Watch for Ice on Bridge, the DRIVER SHOULD NOT make a sharp or sudden TURN. — sharp or sudden turning means steering, out of scope
- C74 (TURN-RND-01): WHEN approaching a MODERN ROUNDABOUT, the DRIVER MUST slow down and observe any posted advisory speed signs. — roundabout approach and circulation is out of scope
- C75 (TURN-RND-02): WHEN entering a MODERN ROUNDABOUT, the DRIVER MUST YIELD to traffic already in the circle, wait for an acceptable gap, then enter and travel counterclockwise. — roundabout entry is out of scope
- C77 (TURN-RND-04): WHEN navigating a MODERN ROUNDABOUT, the DRIVER MUST observe signs and pavement markings and look for cyclists and pedestrians at approach and exit crosswalks. — roundabout circulation is out of scope
- C78 (TURN-RND-05): WHEN approaching a multilane MODERN ROUNDABOUT, the DRIVER MUST use the advance lane movement sign to choose the entry lane for the intended movement. — roundabout entry lane is out of scope
- C79 (TURN-RND-06): WHEN driving in the circle of a multilane MODERN ROUNDABOUT, the DRIVER MUST NOT change lanes. — roundabout circulation is out of scope
- C80 (TURN-RND-07): WHEN navigating a MODERN ROUNDABOUT near a large vehicle that needs more than one lane to circulate, the DRIVER MUST give the large vehicle space to maneuver. — roundabout circulation is out of scope
- C81 (TURN-RND-08): WHEN yielding to an emergency vehicle at a MODERN ROUNDABOUT, the DRIVER MUST pull over on the approach or exit and, if already in the circle, clear it before pulling over rather than stopping in it. — roundabout circulation and emergency vehicles, out of scope
- C93 (TURN-BIKE-03): WHEN signaling a right TURN, the CYCLIST MUST point the left arm up or point the right arm horizontally. — cyclist hand and arm signals, a human technique
- C94 (TURN-BIKE-04): WHEN preparing to make a left TURN, the CYCLIST MUST signal the TURN by pointing the left arm horizontally. — cyclist hand and arm signals, a human technique

## Extra (no gold equivalent) (22)

- C1 (TURN-YLD-01): WHEN preparing to TURN AND another driver does not yield as required, the DRIVER MUST YIELD to that driver.
- C2 (TURN-YLD-02): WHEN turning from a one-lane or two-lane road onto a divided road or a road with three or more lanes, the DRIVER MUST YIELD to vehicles traveling on that road.
- C3 (TURN-YLD-03): WHEN turning from an unpaved road onto a paved road, the DRIVER MUST YIELD to vehicles traveling on the paved road.
- C4 (TURN-YLD-04): WHEN approaching to TURN at an intersection not controlled by signs, signals, lane counts, or pavement type, the DRIVER MUST YIELD to any vehicle that has entered or is approaching the intersection from the right.
- C5 (TURN-YLD-05): WHEN about to TURN at an intersection not controlled by signs, signals, lane counts, or pavement type, the DRIVER MUST check for vehicles approaching from the left and make sure they yield before proceeding.
- C6 (TURN-YLD-06): WHEN preparing to TURN at an intersection not controlled by signs, signals, lane counts, or pavement type AND the road to the right is clear OR preparing to TURN at such an intersection AND vehicles approaching from the right are far enough away to make the maneuver safe, the DRIVER MAY proceed with the TURN after making sure traffic from the left yields.
- C13 (TURN-SIG-01): WHEN making a TURN at an intersection controlled by signs or signals, the DRIVER MUST obey the applicable signs and signals, UNLESS a law enforcement officer directing traffic gives a different instruction.
- C18 (TURN-SIG-06): WHEN approaching a flashing red traffic light to make a TURN, the DRIVER MUST stop completely behind the STOP LINE if present, otherwise before entering the CROSSWALK or intersection, and proceed only when it is safe, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C19 (TURN-SIG-07): WHEN approaching a steady yellow light to make a TURN AND able to stop safely, the DRIVER MUST stop behind the STOP LINE if present, otherwise before entering the nearest CROSSWALK, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C20 (TURN-SIG-08): WHEN approaching a steady yellow light to make a TURN AND unable to stop safely, the DRIVER MAY proceed cautiously through the intersection before the light changes to red, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C21 (TURN-SIG-09): WHEN approaching a flashing yellow traffic light to make a TURN, the DRIVER MUST slow down and proceed with caution, UNLESS a law enforcement officer directing traffic instructs otherwise.
- C24 (TURN-SIG-12): WHEN preparing to TURN at a steady green light, the DRIVER MUST watch for vehicles and pedestrians in the intersection and for drivers crossing to beat a red light.
- C35 (TURN-SGN-07): WHEN approaching a Stop sign to make a TURN, the DRIVER MUST come to a complete stop behind the STOP LINE if present, otherwise before the CROSSWALK, intersection, or Stop sign as applicable, then YIELD to pedestrians and other vehicles before proceeding carefully.
- C36 (TURN-SGN-08): WHEN the intended TURN would enter a road or street in the direction prohibited by a Do Not Enter sign, the DRIVER MUST NOT make that TURN.
- C37 (TURN-SGN-09): WHEN approaching a Yield sign to turn onto another road, the DRIVER MUST slow down or stop if necessary to YIELD to vehicles, pedestrians, and bicycles on the other road.
- C40 (TURN-SGN-12): WHEN approaching to TURN at a Stop sign with a 4-Way or All-Way plaque, the DRIVER MUST stop and proceed in order of arrival, yielding to a vehicle on the right if both vehicles arrive at the same time.
- C73 (TURN-HAZ-05): WHEN floodwater is on the road ahead, the DRIVER SHOULD turn around and choose an alternate route instead of driving through the water.
- C82 (TURN-USER-01): WHEN approaching or making a TURN, the DRIVER SHOULD watch for pedestrians regardless of who has the right-of-way.
- C84 (TURN-USER-03): WHEN driving near a truck approaching a possible turning point, the DRIVER MUST pay attention to the truck's turn signals.
- C88 (TURN-USER-07): WHEN turning or preparing to TURN AND seeing a PEDESTRIAN crossing or attempting to cross the street, the DRIVER MUST slow down, use the horn if necessary, and be prepared to stop.
- C89 (TURN-USER-08): WHEN turning or preparing to TURN AND a PEDESTRIAN is crossing or attempting to cross the street, the DRIVER MUST take the necessary precautions to avoid injuring or endangering the PEDESTRIAN and come to a full stop if injury or danger can only be avoided by stopping.
- C90 (TURN-USER-09): WHEN preparing to TURN where pedestrians may be present, the DRIVER MUST be alert for a PEDESTRIAN guided by an assistance animal or carrying a white cane.

## Covered gold rules (51)

- TURN-SIG-01 ← C16
- TURN-SIG-02 ← C17
- TURN-SIG-03 ← C16, C17
- TURN-SIG-04 ← C23
- TURN-SIG-05 ← C23, C7
- TURN-SIG-06 ← C22
- TURN-SIG-07 ← C25
- TURN-SIG-08 ← C26
- TURN-SIG-09 ← C27
- TURN-SIG-11 ← C22
- TURN-SIGN-01 ← C30
- TURN-SIGN-02 ← C33
- TURN-SIGN-03 ← C34
- TURN-SIGN-04 ← C31
- TURN-SIGN-05 ← C32
- TURN-SIGN-06 ← C43
- TURN-SIGN-07 ← C38
- TURN-SIGN-08 ← C41
- TURN-SIGN-09 ← C42
- TURN-SIGN-10 ← C29, C9
- TURN-SIGN-11 ← C55
- TURN-SIGN-12 ← C9
- TURN-SIGN-13 ← C39
- TURN-PROC-01 ← C48
- TURN-PROC-02 ← C49
- TURN-PROC-03 ← C50
- TURN-PROC-05 ← C51
- TURN-PROC-07 ← C58, C63, C53
- TURN-PROC-08 ← C53
- TURN-PROC-09 ← C54
- TURN-PROC-10 ← C54
- TURN-IND-01 ← C44
- TURN-IND-02 ← C44
- TURN-IND-03 ← C47
- TURN-IND-05 ← C76
- TURN-RT-01 ← C57, C49
- TURN-RT-02 ← C59
- TURN-RT-03 ← C60
- TURN-LT-01 ← C62, C49
- TURN-LT-02 ← C64
- TURN-LT-03 ← C64
- TURN-LT-04 ← C7
- TURN-LT-05 ← C65
- TURN-LT-06 ← C66
- TURN-LT-07 ← C67
- TURN-LT-08 ← C68
- TURN-USER-01 ← C85
- TURN-USER-04 ← C87
- TURN-USER-06 ← C7
- TURN-USER-08 ← C91
- TURN-USER-09 ← C92

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| YIELD | YIELD |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
| CENTER LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| MODERN ROUNDABOUT | (no gold equivalent) |
| PEDESTRIAN HYBRID BEACON | (no gold equivalent) |
| WALK SIGNAL | (no gold equivalent) |
