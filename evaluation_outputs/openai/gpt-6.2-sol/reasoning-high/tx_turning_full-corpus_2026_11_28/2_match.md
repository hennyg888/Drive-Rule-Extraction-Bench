# Semantic match: tx_turning_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 57 covered, 2 partial, 1 missing |
| Extracted rules (108) | 54 match, 0 conflict, 0 duplicate, 28 out of scope, 26 extra |

## Partial gold rules (2)

- **TURN-USER-02** (action; faithfulness): C99 says "take a second look for motorcycles"; gold says "look carefully in all directions for approaching MOTORCYCLES" on left turns across traffic.
  - gold: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
  - C99 (TURN-USER-04): WHEN about to turn at an intersection, the DRIVER MUST take a second look for motorcycles before turning, particularly before a left turn.
- **TURN-USER-05** (strength; strength): C103 says "SHOULD ... instead of turning directly across its path"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C103 (TURN-USER-08): WHEN preparing to turn right where bicycle traffic is traveling alongside or on the right, the DRIVER of a motor vehicle SHOULD slow down and merge with bicycle traffic before turning instead of turning directly across its path.

## Conflicting extracted rules (0)


## Missing gold rules (1)

- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.

## Duplicates (0)

None.

## Out of scope (28)

- C8 (TURN-YLD-08): WHEN turning onto a road, street, or highway from a private road, alley, building, or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and PEDESTRIANS. — entering a road from a driveway or alley is out of scope
- C11 (TURN-YLD-11): WHEN turning through a CROSSWALK at an intersection AND no sign or signal controls the PEDESTRIAN's entry into the CROSSWALK, the DRIVER MUST YIELD to the crossing PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C12 (TURN-YLD-12): WHEN turning across a CROSSWALK AND a PEDESTRIAN has a walk indication, the DRIVER MUST YIELD to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C14 (TURN-YLD-14): WHEN preparing to turn across a CROSSWALK AND the light changes after a PEDESTRIAN has entered the CROSSWALK, the DRIVER MUST continue to YIELD to that PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C15 (TURN-YLD-15): WHEN a turn takes the vehicle across a marked CROSSWALK preceded by a yield line and a Yield Here to Pedestrians sign, the DRIVER MUST YIELD to crossing PEDESTRIANS at the indicated yield line. — pedestrians' right of way at crosswalks is out of scope
- C16 (TURN-YLD-16): WHEN turning across a CROSSWALK without signals AND an in-street or overhead pedestrian crossing sign directs drivers to yield, the DRIVER MUST YIELD to PEDESTRIANS using the CROSSWALK. — pedestrians' right of way at crosswalks is out of scope
- C39 (TURN-CTRL-23): WHEN approaching an intersection to turn AND a sign, signal, or PEDESTRIAN in the CROSSWALK requires a stop AND there is no STOP LINE, the DRIVER MUST stop before the CROSSWALK. — stopping position before crosswalk applies whatever the driver is heading for
- C40 (TURN-CTRL-24): WHEN a traffic sign or signal requires a stop before a turn AND a STOP LINE is present, the DRIVER MUST stop behind the STOP LINE. — stopping behind a stop line is out of scope
- C55 (TURN-SIG-02): WHEN signaling a turn, the DRIVER MAY use turn signal lights or hand and arm signals. — hand and arm signals are a human technique
- C57 (TURN-SIG-04): WHEN using a hand and arm signal for a left turn from a car, the DRIVER MUST extend the left arm well out of the driver's window and point it horizontally to the left. — hand and arm signal
- C58 (TURN-SIG-05): WHEN using a hand and arm signal for a right turn from a car, the DRIVER MUST extend the left arm well out of the driver's window and bend it upward at the elbow. — hand and arm signal
- C60 (TURN-SIG-07): WHEN using a hand signal on approach to a turn at an intersection, the DRIVER MUST hold the signal until close enough for others to know the intention, then release it and use both hands on the wheel for the turn. — hand signals and hands on the wheel
- C61 (TURN-SIG-08): WHEN signaling a right turn, the CYCLIST MUST point the left arm up or point the right arm horizontally to the right. — cyclist hand and arm signal
- C62 (TURN-SIG-09): WHEN preparing to turn left, the CYCLIST MUST signal by pointing the left arm horizontally to the left. — cyclist hand and arm signal
- C74 (TURN-PROC-12): WHEN steering through a right turn, the DRIVER MUST use both hands on the steering wheel. — hand position on the steering wheel
- C82 (TURN-COND-01): WHEN the road is wet in a section marked by a slippery-road warning sign, the DRIVER MUST NOT turn suddenly. — sudden turning means steering, out of scope
- C83 (TURN-COND-02): WHEN driving on a road surface covered with loose gravel, the DRIVER MUST NOT make sharp turns. — sharp turns on gravel means steering, out of scope
- C84 (TURN-COND-03): WHEN turning on a bridge marked Watch for Ice on Bridge, the DRIVER SHOULD NOT make sharp or sudden movements. — sudden movements on bridge are steering, out of scope
- C85 (TURN-COND-04): WHEN approaching the turn shown on a turn warning sign with an advisory speed plaque, the DRIVER SHOULD NOT take the turn faster than the speed shown on the plaque. — turn warning sign refers to a bend in the road
- C87 (TURN-RND-01): WHEN approaching a ROUNDABOUT, the DRIVER MUST slow down and observe any posted advisory speed signs. — roundabout approach and entry are out of scope
- C88 (TURN-RND-02): WHEN entering a ROUNDABOUT, the DRIVER MUST YIELD to traffic already in the circle and enter only when there is an acceptable gap. — roundabout entry is out of scope
- C89 (TURN-RND-03): WHEN driving in a ROUNDABOUT, the DRIVER MUST travel counterclockwise around the center island. — roundabout circulation is out of scope
- C91 (TURN-RND-05): WHEN approaching, navigating, or exiting a ROUNDABOUT, the DRIVER MUST observe traffic signs and pavement markings and look for CYCLISTS and PEDESTRIANS using the approach and exit CROSSWALKS. — roundabout circulation rule, out of scope
- C92 (TURN-RND-06): WHEN approaching a multi-lane ROUNDABOUT, the DRIVER MUST use the advance lane movement sign to choose the entry lane for the intended movement. — roundabout entry lane is out of scope
- C93 (TURN-RND-07): WHEN driving in the circle of a multi-lane ROUNDABOUT, the DRIVER MUST NOT change lanes. — roundabout circulation is out of scope
- C94 (TURN-RND-08): WHEN navigating a ROUNDABOUT with a large vehicle that needs more than one lane to travel around the circle, the DRIVER MUST give the large vehicle space to use the lanes it needs. — roundabout circulation is out of scope
- C95 (TURN-RND-09): WHEN giving way to an emergency vehicle at a ROUNDABOUT, the DRIVER MUST pull over on an approach or exit, clearing the circle first if already inside it rather than stopping there for the emergency vehicle. — emergency vehicles at roundabouts, not turning
- C97 (TURN-USER-02): WHEN trying to reach a turning point near a truck or bus, the DRIVER MUST NOT cut in front of the truck or bus to make the turn. — cutting in front of a truck to reach a turn is out of scope

## Extra (no gold equivalent) (26)

- C1 (TURN-YLD-01): WHEN making a turn AND another driver fails to yield when required, the DRIVER MUST YIELD to the other driver.
- C2 (TURN-YLD-02): WHEN turning from a single- or two-lane road at its intersection with a divided road or a road with at least three lanes, the DRIVER MUST YIELD to vehicles traveling on the divided road or the road with at least three lanes.
- C3 (TURN-YLD-03): WHEN turning from an unpaved road at its intersection with a paved road, the DRIVER MUST YIELD to vehicles traveling on the paved road.
- C4 (TURN-YLD-04): WHEN approaching an intersection to turn AND no sign, signal, difference in lane count, or difference in pavement determines priority, the DRIVER MUST YIELD to any vehicle that has entered or is approaching the intersection from the right.
- C5 (TURN-YLD-05): WHEN waiting to turn at an intersection where no sign, signal, difference in lane count, or difference in pavement determines priority AND the road to the right is clear or approaching vehicles on it are far enough away to make the turn safe, the DRIVER MAY proceed with the turn after checking traffic from the left and making sure other drivers who must yield do so.
- C6 (TURN-YLD-06): WHEN waiting to turn at an intersection where no sign, signal, difference in lane count, or difference in pavement determines priority, the DRIVER MUST check for approaching vehicles from the left and make sure any other driver who must yield does so before proceeding.
- C10 (TURN-YLD-10): WHEN preparing to turn or making a turn, the DRIVER SHOULD watch for PEDESTRIANS whether or not they have the right-of-way.
- C13 (TURN-YLD-13): WHEN turning on a green light AND a PEDESTRIAN is crossing the road at the intersection AND there is no pedestrian control signal, the DRIVER MUST YIELD to the PEDESTRIAN.
- C17 (TURN-CTRL-01): WHEN approaching or making a turn AND traffic signs or signals control the movement, the DRIVER MUST obey the applicable signs and signals, UNLESS a law enforcement officer directing traffic gives a different direction.
- C18 (TURN-CTRL-02): WHEN a law enforcement officer directing traffic gives a direction about the turn, the DRIVER MUST follow the direction even if the maneuver is ordinarily prohibited.
- C19 (TURN-CTRL-03): WHEN approaching an intersection to turn AND facing a steady red light, the DRIVER MUST stop before entering the CROSSWALK or intersection, UNLESS a law enforcement officer directing traffic gives a different direction.
- C23 (TURN-CTRL-07): WHEN approaching a turn controlled by a flashing red signal, the DRIVER MUST stop completely before entering the CROSSWALK or intersection and proceed only when it is safe, UNLESS a law enforcement officer directing traffic gives a different direction.
- C24 (TURN-CTRL-08): WHEN approaching an intersection to turn AND facing a steady yellow light AND able to stop safely, the DRIVER MUST stop before entering the nearest CROSSWALK, UNLESS a law enforcement officer directing traffic gives a different direction.
- C25 (TURN-CTRL-09): WHEN approaching an intersection to turn AND facing a steady yellow light AND unable to stop safely, the DRIVER MAY proceed cautiously through the intersection before the light changes to red, UNLESS a law enforcement officer directing traffic gives a different direction.
- C26 (TURN-CTRL-10): WHEN approaching a turn at a flashing circular yellow light, the DRIVER MUST slow down and proceed with caution, UNLESS a law enforcement officer directing traffic gives a different direction.
- C30 (TURN-CTRL-14): WHEN preparing to turn on a steady green light, the DRIVER MUST watch for cars and PEDESTRIANS already in the intersection and for drivers trying to beat a red light.
- C32 (TURN-CTRL-16): WHEN a turn is controlled by a pedestrian hybrid beacon showing alternating flashing red lights, the DRIVER MUST stop and then proceed only if the CROSSWALK is clear, UNLESS a law enforcement officer directing traffic gives a different direction.
- C33 (TURN-CTRL-17): WHEN approaching a turn controlled by a stop sign, the DRIVER MUST come to a complete stop before the CROSSWALK, intersection, or stop sign, YIELD to PEDESTRIANS and other vehicles, and then proceed carefully, UNLESS a law enforcement officer directing traffic gives a different direction.
- C34 (TURN-CTRL-18): WHEN approaching a turn where a yield sign controls entry to another road, the DRIVER MUST slow down or stop if necessary to YIELD to vehicles, PEDESTRIANS, and CYCLISTS on the other road, UNLESS a law enforcement officer directing traffic gives a different direction.
- C37 (TURN-CTRL-21): WHEN approaching to turn at an intersection with an all-way or four-way stop, the DRIVER MUST stop and proceed in arrival order, yielding to the vehicle on the right if both vehicles arrive at the same time, UNLESS a law enforcement officer directing traffic gives a different direction.
- C53 (TURN-LANE-13): WHEN preparing for or making a turn in a location marked by a single solid white line, the DRIVER SHOULD NOT cross the line if crossing can be avoided.
- C98 (TURN-USER-03): WHEN entering or leaving a traffic lane to prepare for a turn OR checking for traffic at an intersection before a turn, the DRIVER MUST check mirrors and BLIND SPOTS for motorcycles.
- C105 (TURN-USER-10): WHEN preparing to turn or turning AND a PEDESTRIAN is seen crossing or attempting to cross the street in the vehicle's intended path, the DRIVER MUST slow down, use the horn if necessary, and be prepared to stop.
- C106 (TURN-USER-11): WHEN preparing to turn or turning AND a PEDESTRIAN is crossing or attempting to cross the street in the vehicle's intended path, the DRIVER MUST take the precautions necessary to avoid injuring or endangering the PEDESTRIAN.
- C107 (TURN-USER-12): WHEN preparing to turn or turning AND injury or danger to a crossing or attempting-to-cross PEDESTRIAN can only be avoided by stopping, the DRIVER MUST bring the vehicle to a full stop.
- C108 (TURN-USER-13): WHEN approaching or making a turn where PEDESTRIANS may be present, the DRIVER MUST be alert for PEDESTRIANS using a white cane or guided by an assistance animal, including at intersections, bus stops, business areas, and near schools for the blind.

## Covered gold rules (57)

- TURN-SIG-01 ← C20
- TURN-SIG-02 ← C21
- TURN-SIG-03 ← C22
- TURN-SIG-04 ← C29
- TURN-SIG-05 ← C29, C7
- TURN-SIG-06 ← C28
- TURN-SIG-07 ← C31
- TURN-SIG-08 ← C35
- TURN-SIG-09 ← C36
- TURN-SIG-10 ← C38
- TURN-SIG-11 ← C27
- TURN-SIGN-01 ← C42
- TURN-SIGN-02 ← C45
- TURN-SIGN-03 ← C46
- TURN-SIGN-04 ← C43
- TURN-SIGN-05 ← C44
- TURN-SIGN-06 ← C51
- TURN-SIGN-07 ← C47
- TURN-SIGN-08 ← C49
- TURN-SIGN-09 ← C50
- TURN-SIGN-10 ← C41, C9
- TURN-SIGN-11 ← C81
- TURN-SIGN-12 ← C9
- TURN-SIGN-13 ← C48
- TURN-PROC-01 ← C63
- TURN-PROC-02 ← C64
- TURN-PROC-03 ← C65
- TURN-PROC-04 ← C65
- TURN-PROC-05 ← C66
- TURN-PROC-06 ← C52
- TURN-PROC-07 ← C71, C67
- TURN-PROC-08 ← C68
- TURN-PROC-09 ← C69
- TURN-PROC-10 ← C69
- TURN-IND-01 ← C54
- TURN-IND-02 ← C56
- TURN-IND-03 ← C59
- TURN-IND-05 ← C90
- TURN-RT-01 ← C70, C64
- TURN-RT-02 ← C72
- TURN-RT-03 ← C73
- TURN-LT-01 ← C75, C64
- TURN-LT-02 ← C76
- TURN-LT-03 ← C76
- TURN-LT-04 ← C7
- TURN-LT-05 ← C77
- TURN-LT-06 ← C78
- TURN-LT-07 ← C79
- TURN-LT-08 ← C80
- TURN-USER-01 ← C99
- TURN-USER-03 ← C100
- TURN-USER-04 ← C103
- TURN-USER-06 ← C104
- TURN-USER-07 ← C96
- TURN-USER-08 ← C101
- TURN-USER-09 ← C102
- TURN-COND-01 ← C86

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| CROSSWALK | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| CENTER TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
