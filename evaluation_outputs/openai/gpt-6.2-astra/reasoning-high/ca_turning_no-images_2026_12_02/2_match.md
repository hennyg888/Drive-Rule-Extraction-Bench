# Semantic match: ca_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 73 covered, 7 partial, 5 missing |
| Extracted rules (92) | 75 match, 0 conflict, 2 duplicate, 11 out of scope, 4 extra |

## Partial gold rules (7)

- **TURN-RT-05** (condition; conditions and exceptions): C26 applies only "WHEN stopping" and gives the stop position; gold requires the stop when "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C26 (TURN-OBS-02): WHEN stopping before an INTERSECTION for a right or left turn, the DRIVER MUST stop behind the LIMIT LINE, or if there is none before entering the CROSSWALK, or if neither exists before entering the INTERSECTION.
- **TURN-LT-04** (condition; conditions and exceptions): C26 applies only "WHEN stopping" and gives the stop position; gold requires the stop when "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C26 (TURN-OBS-02): WHEN stopping before an INTERSECTION for a right or left turn, the DRIVER MUST stop behind the LIMIT LINE, or if there is none before entering the CROSSWALK, or if neither exists before entering the INTERSECTION.
- **TURN-YLD-01** (condition; conditions and exceptions): C28 limits yielding to pedestrians "in the CROSSWALK"; gold requires yielding to pedestrians crossing "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C28 (TURN-OBS-04): WHEN turning across a CROSSWALK, the DRIVER MUST YIELD to pedestrians in the CROSSWALK whether it is marked or unmarked.
- **TURN-YLD-04** (strength; strength): C31 says "SHOULD be careful"; gold says "MUST give the PEDESTRIAN the RIGHT-OF-WAY".
  - gold: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
  - C31 (TURN-OBS-07): WHEN turning near a PEDESTRIAN using a guide dog or white cane, the DRIVER SHOULD be careful as the PEDESTRIAN has the right-of-way at all times.
- **TURN-BIKE-01** (condition; conditions and exceptions): C22 prohibits bike-lane driving only "WHEN using a BICYCLE LANE to prepare for a turn"; gold prohibits it whenever "on a road with a BIKE LANE".
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C22 (TURN-LANE-07): WHEN using a BICYCLE LANE to prepare for a turn rather than to park where permitted or enter or leave the road, the DRIVER MUST NOT drive in the BICYCLE LANE, UNLESS turning within 200 feet of an INTERSECTION.
  - C23 (TURN-LANE-08): WHEN moving toward the curb or entering a BICYCLE LANE to turn, the DRIVER MUST merge only when safe, check BLIND SPOTS for bicyclists before entering the BICYCLE LANE and enter it no more than 200 feet before starting the turn.
- **TURN-RAB-02** (action; faithfulness): C79 says only "enter and continue counterclockwise"; gold requires to "enter in the left lane".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C79 (TURN-JCT-04): WHEN using a multilane ROUNDABOUT to turn left, the DRIVER MUST enter and continue counterclockwise until reaching the exit in the intended direction.
- **TURN-RAB-03** (condition; conditions and exceptions): C80 covers only "exiting a ROUNDABOUT"; gold also requires signaling when "changing lanes in a ROUNDABOUT".
  - gold: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.
  - C80 (TURN-JCT-05): WHEN exiting a ROUNDABOUT to complete a turn, the DRIVER MUST signal the exit.

## Conflicting extracted rules (0)


## Missing gold rules (5)

- TURN-SIGNL-07: WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (2)

- C5 (TURN-SIG-05): WHEN approaching a turn, the DRIVER SHOULD signal at least 100 feet before the turn. — repeats C36/C46 at weaker SHOULD strength
- C18 (TURN-LANE-03): WHEN choosing a lane to turn left, the DRIVER MUST use the left lane, UNLESS signs or arrows indicate another starting lane is permitted OR the turn is permitted from the center lane of a one-way street at a T intersection with a two-way street. — repeats C43 on left-turn starting lane

## Out of scope (11)

- C2 (TURN-SIG-02): WHEN signaling a turn, the DRIVER MAY use hand-and-arm signals or, if functioning and not hard to see in bright sunlight, the vehicle's signal lights. — about hand-and-arm signals, a human-only action
- C3 (TURN-SIG-03): WHEN signaling a turn AND the signal lights are not functioning or bright sunlight makes them hard to see, the DRIVER MUST use a hand-and-arm signal for the intended turn. — about hand-and-arm signals, a human-only action
- C4 (TURN-SIG-04): WHEN signaling a turn, the CYCLIST MAY hold an arm straight out pointing in the intended direction. — cyclist arm signal, a human-only action
- C8 (TURN-CTRL-01): WHEN using hand-to-hand steering for a turn, the DRIVER MUST start with the hands at 9 and 3 o'clock or 8 and 4 o'clock and keep them in those positions without crossing them over the middle of the wheel. — hand positions on the steering wheel
- C9 (TURN-CTRL-02): WHEN turning at low speeds, the DRIVER MUST use hand-over-hand steering: start at 8 and 4 o'clock, reach across to grip the opposite side, release the other hand, then reach across the holding arm with the free hand, grip and pull up. — hand positions on the steering wheel
- C10 (TURN-CTRL-03): WHEN steering one-handed to turn while backing up and looking behind, the DRIVER MUST place the steering hand at 12 o'clock on the wheel. — hand positions on the steering wheel
- C29 (TURN-OBS-05): WHEN about to turn through an INTERSECTION AND pedestrians or vehicles block the path or there is not enough space to cross completely before the signal turns red, the DRIVER MUST NOT enter the INTERSECTION even on a green light. — not blocking an intersection is out of scope per scope notes
- C81 (TURN-JCT-06): WHEN the intended exit for a turn has been missed in a ROUNDABOUT, the DRIVER MUST continue around until reaching that exit again. — missed roundabout exit is out of scope per scope notes
- C83 (TURN-SHARE-02): WHEN the driver ahead is turning left AND it is safe to pass on the right, the DRIVER MAY pass that vehicle on the right without leaving the paved or main-traveled part of the road. — passing a left-turning driver belongs to overtaking set
- C84 (TURN-SHARE-03): WHEN the driver ahead is signaling a left turn, the DRIVER MUST NOT pass that driver on the left. — passing a left-turning driver belongs to overtaking set
- C85 (TURN-SHARE-04): WHEN following a large vehicle and about to pass it, the DRIVER MUST look at its turn signals before starting to pass. — large vehicle turn signals before passing belongs to overtaking set

## Extra (no gold equivalent) (4)

- C30 (TURN-OBS-06): WHEN entering an INTERSECTION to turn, the DRIVER MUST look left, right and ahead for vehicles, bicyclists and pedestrians and be prepared to slow down and stop if necessary, even if other traffic faces a red light or stop sign.
- C74 (TURN-LIGHT-07): WHEN turning on a solid green light, the DRIVER MUST proceed with caution, YIELD to pedestrians and proceed only with enough space to avoid endangering any oncoming vehicle, bicyclist or PEDESTRIAN.
- C89 (TURN-SHARE-08): WHEN preparing to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear before turning.
- C91 (TURN-SHARE-10): WHEN traveling slower than the flow of traffic AND preparing to turn left or approaching a right turn, the CYCLIST MAY ride away from the right curb or edge of the road.

## Covered gold rules (73)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C36, C46
- TURN-SIG-03 ← C6
- TURN-SIG-04 ← C7
- TURN-RT-01 ← C34
- TURN-RT-02 ← C35
- TURN-RT-03 ← C25, C37
- TURN-RT-04 ← C37
- TURN-RT-06 ← C27
- TURN-RT-07 ← C34, C38
- TURN-RT-08 ← C34
- TURN-RT-09 ← C42
- TURN-RT-10 ← C39
- TURN-RT-11 ← C40
- TURN-RT-12 ← C41
- TURN-LT-01 ← C43
- TURN-LT-02 ← C44
- TURN-LT-03 ← C47
- TURN-LT-05 ← C27
- TURN-LT-06 ← C48, C49
- TURN-LT-07 ← C49
- TURN-LT-08 ← C50, C51
- TURN-LT-09 ← C52, C48
- TURN-LT-10 ← C52
- TURN-LT-11 ← C53
- TURN-LT-12 ← C54
- TURN-LT-13 ← C54
- TURN-LT-14 ← C76
- TURN-LT-15 ← C55
- TURN-CTL-01 ← C19
- TURN-CTL-02 ← C20, C45
- TURN-CTL-03 ← C21
- TURN-CTL-04 ← C21
- TURN-CTL-05 ← C21
- TURN-CTL-06 ← C45
- TURN-MARK-01 ← C16
- TURN-MARK-02 ← C17
- TURN-GEN-01 ← C11
- TURN-GEN-02 ← C12
- TURN-GEN-03 ← C32
- TURN-GEN-04 ← C33
- TURN-GEN-05 ← C14
- TURN-GEN-06 ← C15
- TURN-SIGNL-01 ← C68
- TURN-SIGNL-02 ← C69
- TURN-SIGNL-03 ← C70
- TURN-SIGNL-04 ← C71, C72
- TURN-SIGNL-05 ← C73
- TURN-SIGNL-06 ← C75
- TURN-SIGNL-09 ← C24
- TURN-UT-01 ← C57
- TURN-UT-02 ← C16
- TURN-UT-03 ← C58
- TURN-UT-04 ← C59
- TURN-UT-05 ← C60
- TURN-UT-06 ← C61
- TURN-UT-07 ← C62
- TURN-UT-08 ← C63
- TURN-UT-09 ← C64
- TURN-UT-10 ← C65
- TURN-UT-11 ← C66
- TURN-UT-12 ← C67
- TURN-UT-13 ← C13
- TURN-YLD-02 ← C56
- TURN-YLD-03 ← C77
- TURN-USER-01 ← C87
- TURN-USER-02 ← C88
- TURN-USER-03 ← C86
- TURN-BIKE-02 ← C23
- TURN-BIKE-03 ← C92
- TURN-BIKE-04 ← C90
- TURN-BIKE-05 ← C82
- TURN-RAB-01 ← C78

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| YIELD | (no gold equivalent) |
| BLIND SPOTS | BLIND SPOT |
| U-TURN | U-TURN |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BICYCLE LANE | BIKE LANE |
| DOUBLE YELLOW BARRIER | BARRIER |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
