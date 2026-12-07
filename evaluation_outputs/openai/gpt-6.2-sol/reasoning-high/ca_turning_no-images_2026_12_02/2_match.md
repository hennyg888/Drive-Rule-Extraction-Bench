# Semantic match: ca_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 77 covered, 4 partial, 4 missing |
| Extracted rules (120) | 84 match, 0 conflict, 3 duplicate, 10 out of scope, 23 extra |

## Partial gold rules (4)

- **TURN-YLD-05** (condition; conditions and exceptions): C97 applies "WHEN turning to enter traffic" generally; gold is specific to "entering a road from a driveway, alley or private road".
  - gold: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
  - C97 (TURN-ROW-07): WHEN turning to enter traffic, the DRIVER MUST proceed with caution and YIELD to traffic already occupying the lanes.
- **TURN-BIKE-01** (condition; conditions and exceptions): C26 applies only "WHEN using a BICYCLE LANE for a TURN"; gold forbids driving in the bike lane generally "on a road with a BIKE LANE".
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C26 (TURN-LANE-07): WHEN using a BICYCLE LANE for a TURN, the DRIVER MUST NOT drive in the BICYCLE LANE, UNLESS turning within 200 feet of an INTERSECTION.
  - C28 (TURN-LANE-09): WHEN preparing to enter a BICYCLE LANE to make a TURN, the DRIVER MUST NOT enter the lane more than 200 feet before starting the turn.
- **TURN-BIKE-05** (condition; conditions and exceptions): C57 limits the permission to "a left turn from a one-way street onto a one-way street"; gold applies to any left turn.
  - gold: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
  - C57 (TURN-PATH-05): WHEN making a left turn from a one-way street onto a one-way street, the CYCLIST MAY use the left turn lane.
- **TURN-RAB-02** (action; faithfulness): C109 says only "enter and continue around"; gold requires to "enter in the left lane".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C109 (TURN-ROND-03): WHEN using a multilane ROUNDABOUT to turn left, the DRIVER MUST enter and continue around until reaching the exit in the intended direction.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- TURN-CTL-01: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (3)

- C10 (TURN-GEN-10): WHEN approaching a TURN, the DRIVER SHOULD signal at least 100 feet before the turn. — weaker SHOULD repeat of C32 and C44 signaling 100 feet before
- C22 (TURN-LANE-03): WHEN choosing a lane for a left turn, the DRIVER SHOULD use the left lane. — weaker SHOULD repeat of C41 left-lane rule
- C96 (TURN-ROW-06): WHEN making a TURN on a green traffic signal light, the DRIVER MUST proceed with caution and YIELD to pedestrians. — repeats C86 yielding to pedestrians when turning

## Out of scope (10)

- C1 (TURN-GEN-01): WHEN making a TURN, the DRIVER MUST keep both hands on the steering wheel whenever possible. — hand position on the steering wheel
- C2 (TURN-GEN-02): WHEN using hand-to-hand steering to make a TURN, the DRIVER MUST start and keep the hands at 9 and 3 o’clock or 8 and 4 o’clock without crossing them over the middle of the wheel. — steering hand technique
- C3 (TURN-GEN-03): WHEN making a TURN at low speed, the DRIVER MUST use hand-over-hand steering by starting at 8 and 4 o’clock, reaching across to grasp the opposite side, releasing the other hand, and reaching across the arm still holding the wheel to grip and pull up. — steering hand technique
- C4 (TURN-GEN-04): WHEN turning while backing up to see where the vehicle is going behind, the DRIVER MAY steer with one hand. — one-handed steering technique
- C5 (TURN-GEN-05): WHEN steering with one hand while turning and backing up to see behind, the DRIVER MUST place that hand at 12 o’clock on the steering wheel. — hand position on the steering wheel
- C7 (TURN-GEN-07): WHEN signaling a TURN, the DRIVER MAY use the vehicle’s signal lights or hand-and-arm signals, UNLESS the signal lights are not functioning OR bright sunlight makes the signal lights hard to see. — concerns hand-and-arm signals
- C8 (TURN-GEN-08): WHEN signaling a TURN and the signal lights are not functioning OR signaling a TURN and bright sunlight makes the signal lights hard to see, the DRIVER MUST use hand-and-arm signals. — hand-and-arm signals
- C9 (TURN-GEN-09): WHEN signaling a TURN, the CYCLIST MAY hold an arm straight out in the direction of the intended turn. — cyclist hand signal
- C83 (TURN-CTRL-13): WHEN approaching an INTERSECTION to make a TURN, the DRIVER MUST NOT enter if pedestrians or vehicles block the path, if proceeding would endanger an oncoming vehicle, bicyclist, or pedestrian, or if there is not enough space to get completely across before the signal turns red. — not blocking an intersection is out of scope per scope notes
- C99 (TURN-ROW-09): WHEN preparing to make a TURN AND a PEDESTRIAN at the crossing makes eye contact with the DRIVER, the DRIVER MUST YIELD to the PEDESTRIAN. — triggered by eye contact, a human-only cue

## Extra (no gold equivalent) (23)

- C23 (TURN-LANE-04): WHEN preparing for and making a left turn or U-TURN on a two-way street with a CENTER LEFT TURN LANE, the DRIVER MUST use the CENTER LEFT TURN LANE for the maneuver.
- C71 (TURN-CTRL-01): WHEN approaching a YIELD LINE to make a TURN, the DRIVER MUST YIELD at the line and stop there if necessary.
- C72 (TURN-CTRL-02): WHEN at or approaching a traffic signal or sign to make a TURN, the DRIVER MUST YIELD to pedestrians, bicyclists, and other nearby vehicles that may have the right-of-way.
- C75 (TURN-CTRL-05): WHEN approaching a flashing red traffic light that controls the intended TURN, the DRIVER MUST stop before proceeding.
- C76 (TURN-CTRL-06): WHEN stopped at a flashing red traffic light that controls the intended TURN AND it is safe to proceed, the DRIVER MAY make the turn.
- C77 (TURN-CTRL-07): WHEN approaching to make a TURN at an INTERSECTION with a solid yellow traffic light for the approach, the DRIVER MUST stop if able to do so safely and otherwise cross the INTERSECTION cautiously.
- C80 (TURN-CTRL-10): WHEN approaching to make a TURN at a flashing yellow traffic light, the DRIVER MUST slow down, stay alert, and proceed with caution.
- C82 (TURN-CTRL-12): WHEN approaching an INTERSECTION to make a TURN on solid green AND a vehicle, bicyclist, or pedestrian is in the INTERSECTION, the DRIVER SHOULD stop for that road user.
- C85 (TURN-CTRL-15): WHEN approaching to make a TURN at an INTERSECTION whose traffic light is not working, the DRIVER MUST stop as at an all-way stop and then proceed cautiously when it is safe.
- C88 (TURN-CTRL-18): WHEN approaching a red yield sign to make a TURN, the DRIVER MUST slow down and be ready to stop to let any vehicle, bicyclist, or pedestrian pass before proceeding.
- C92 (TURN-ROW-02): WHEN making a TURN with the right-of-way, the DRIVER MUST never assume another driver will yield and give up the right-of-way when doing so will help prevent a collision.
- C93 (TURN-ROW-03): WHEN about to enter an INTERSECTION to make a TURN, the DRIVER MUST look left, right, and ahead for vehicles, bicyclists, and pedestrians, and be ready to slow down or stop if necessary.
- C94 (TURN-ROW-04): WHEN approaching to make a TURN at an INTERSECTION without stop or yield signs or other controls directing priority OR stopped at an all-way stop before making a TURN, the DRIVER MUST YIELD to vehicles that arrived first and to any vehicle, pedestrian, or bicyclist on the right that arrives at the same time.
- C101 (TURN-ROW-11): WHEN turning across a CROSSWALK equipped with flashing lights, the DRIVER MUST look for pedestrians and be ready to stop whether or not the lights are flashing.
- C103 (TURN-ROW-13): WHEN turning near a PEDESTRIAN who is partially or totally blind, the DRIVER SHOULD be careful, particularly when driving a hybrid or electric vehicle.
- C104 (TURN-ROW-14): WHEN making a TURN across a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.
- C105 (TURN-ROW-15): WHEN making a TURN near a blind PEDESTRIAN, the DRIVER MUST NOT honk at the PEDESTRIAN.
- C106 (TURN-ROW-16): WHEN waiting to turn at an INTERSECTION AND a blind PEDESTRIAN pulls in their cane and steps away from the INTERSECTION AND the turn is otherwise safe and permitted, the DRIVER MAY proceed with the turn.
- C113 (TURN-SHAR-04): WHEN a law enforcement officer or firefighter gives a direction, order, or signal governing the intended TURN, the DRIVER MUST obey it even if it conflicts with an existing sign, signal, or law.
- C114 (TURN-SHAR-05): WHEN preparing to make a TURN, the CYCLIST MUST look over the shoulder before turning to make sure the lane is clear.
- C115 (TURN-SHAR-06): WHEN making a TURN that conflicts with a PEDESTRIAN, the CYCLIST MUST YIELD to the PEDESTRIAN.
- C117 (TURN-SHAR-08): WHEN traveling slower than traffic and preparing to turn left OR traveling slower than traffic and approaching a right turn, the CYCLIST MAY ride away from the right curb or edge of the road.
- C120 (TURN-SHAR-11): WHEN turning to enter or exit a driveway or alley, the DRIVER MAY drive on or cross the sidewalk to make the maneuver.

## Covered gold rules (77)

- TURN-SIG-01 ← C6
- TURN-SIG-02 ← C32, C44
- TURN-SIG-03 ← C11
- TURN-SIG-04 ← C12
- TURN-RT-01 ← C29, C59
- TURN-RT-02 ← C30
- TURN-RT-03 ← C15, C31
- TURN-RT-04 ← C33
- TURN-RT-05 ← C34, C73, C74, C87
- TURN-RT-06 ← C35
- TURN-RT-07 ← C29, C36, C59
- TURN-RT-08 ← C29, C58
- TURN-RT-09 ← C58
- TURN-RT-10 ← C38
- TURN-RT-11 ← C39
- TURN-RT-12 ← C40
- TURN-LT-01 ← C41, C53, C55
- TURN-LT-02 ← C42
- TURN-LT-03 ← C45
- TURN-LT-04 ← C46, C73, C74, C87
- TURN-LT-05 ← C47
- TURN-LT-06 ← C48, C49
- TURN-LT-07 ← C49
- TURN-LT-08 ← C50
- TURN-LT-09 ← C54, C48
- TURN-LT-10 ← C54
- TURN-LT-11 ← C56
- TURN-LT-12 ← C55, C48
- TURN-LT-13 ← C55
- TURN-LT-14 ← C59
- TURN-LT-15 ← C52
- TURN-CTL-02 ← C24, C43
- TURN-CTL-03 ← C25
- TURN-CTL-04 ← C25
- TURN-CTL-05 ← C25
- TURN-CTL-06 ← C43
- TURN-MARK-01 ← C20
- TURN-MARK-02 ← C21
- TURN-GEN-01 ← C13
- TURN-GEN-02 ← C14
- TURN-GEN-03 ← C16
- TURN-GEN-04 ← C17
- TURN-GEN-05 ← C18
- TURN-GEN-06 ← C19
- TURN-SIGNL-01 ← C37
- TURN-SIGNL-02 ← C74
- TURN-SIGNL-03 ← C51
- TURN-SIGNL-04 ← C78, C79
- TURN-SIGNL-05 ← C81
- TURN-SIGNL-06 ← C84
- TURN-SIGNL-07 ← C89
- TURN-SIGNL-09 ← C53
- TURN-UT-01 ← C60
- TURN-UT-02 ← C20
- TURN-UT-03 ← C61
- TURN-UT-04 ← C62
- TURN-UT-05 ← C63
- TURN-UT-06 ← C64
- TURN-UT-07 ← C65
- TURN-UT-08 ← C66
- TURN-UT-09 ← C67
- TURN-UT-10 ← C68
- TURN-UT-11 ← C69
- TURN-UT-12 ← C70
- TURN-UT-13 ← C90
- TURN-YLD-01 ← C86, C98, C100
- TURN-YLD-02 ← C95
- TURN-YLD-03 ← C91
- TURN-YLD-04 ← C102
- TURN-USER-01 ← C111
- TURN-USER-02 ← C112
- TURN-USER-03 ← C110
- TURN-BIKE-02 ← C27, C118
- TURN-BIKE-03 ← C119
- TURN-BIKE-04 ← C116
- TURN-RAB-01 ← C108
- TURN-RAB-03 ← C107

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| YIELD LINE | (no gold equivalent) |
| YIELD | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| YELLOW LINE BARRIER | BARRIER |
| BICYCLE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| ROUNDABOUT | ROUNDABOUT |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
