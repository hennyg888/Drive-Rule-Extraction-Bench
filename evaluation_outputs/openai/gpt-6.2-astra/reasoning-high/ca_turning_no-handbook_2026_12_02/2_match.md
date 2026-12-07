# Semantic match: ca_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 59 covered, 12 partial, 14 missing |
| Extracted rules (64) | 52 match, 0 conflict, 0 duplicate, 5 out of scope, 7 extra |

## Partial gold rules (12)

- **TURN-SIG-03** (strength; strength): C6 says "MUST wait to signal the turn until reaching the INTERSECTION"; gold says "SHOULD signal when almost through".
  - gold: WHEN the DRIVER plans to turn shortly after crossing an INTERSECTION, the DRIVER SHOULD signal when almost through the INTERSECTION.
  - C6 (TURN-PREP-06): WHEN planning a turn just beyond an INTERSECTION, the DRIVER MUST wait to signal the turn until reaching the INTERSECTION.
- **TURN-RT-03** (action; faithfulness): C12 checks only riders "between the vehicle and the curb"; gold also requires watching "bicyclists and motorcyclists riding next to the vehicle".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C12 (TURN-RGT-03): WHEN preparing to turn right, the DRIVER MUST reduce speed, check mirrors and look over the right shoulder for pedestrians, bicyclists and motorcyclists between the vehicle and the curb.
  - C33 (TURN-YLD-03): WHEN a turn crosses the path of a pedestrian crossing the ROADWAY within a marked CROSSWALK or an unmarked CROSSWALK at an INTERSECTION, the DRIVER MUST yield the right-of-way and exercise due care by reducing speed or taking other action necessary to safeguard the pedestrian.
- **TURN-RT-09** (condition; conditions and exceptions): C15 applies to any right turn "from a one-way HIGHWAY"; gold limits it to turns "from a one-way street onto a one-way street".
  - gold: WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane of the one-way street being entered.
  - C15 (TURN-RGT-06): WHEN turning right from a one-way HIGHWAY at an INTERSECTION after approaching as close as practicable to the right-hand curb or edge, the DRIVER MAY complete the turn in any lane lawfully available to traffic in the new direction, UNLESS signs or markings prescribe a different turning course.
- **TURN-LT-06** (strength; strength): C22 says the driver "SHOULD finish in the left lane"; gold says MUST "complete the turn in the left lane".
  - gold: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - C21 (TURN-LFT-04): WHEN making a left turn at an INTERSECTION, the DRIVER MUST enter the INTERSECTION before starting the turn and leave it in a lane lawfully available to traffic traveling in the new direction.
  - C22 (TURN-LFT-05): WHEN making a left turn from the extreme left lawful lane onto a two-way street AND the turning path is not otherwise designated, the DRIVER SHOULD finish in the left lane nearest the middle of the street going in the new direction.
- **TURN-LT-09** (strength; strength): C22 says "SHOULD finish in the left lane nearest the middle"; gold says MUST end in that lane.
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C18 (TURN-LFT-01): WHEN approaching a left turn at an INTERSECTION, the DRIVER MUST approach as close as practicable to the left-hand edge of the extreme left lane or portion of ROADWAY lawfully available in the direction of travel, UNLESS a different approach is authorized by signs or markings or by the three-lane terminal intersection exception.
  - C22 (TURN-LFT-05): WHEN making a left turn from the extreme left lawful lane onto a two-way street AND the turning path is not otherwise designated, the DRIVER SHOULD finish in the left lane nearest the middle of the street going in the new direction.
- **TURN-LT-11** (condition; conditions and exceptions): C23 applies to any street "with multiple lanes"; gold requires a one-way street with "three or more lanes".
  - gold: WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
  - C23 (TURN-LFT-06): WHEN making a lawful left turn into a street with multiple lanes lawfully available in the new direction AND no sign or marking prescribes the receiving lane, the DRIVER MAY finish the turn in any such lane that is open and safe to enter.
- **TURN-LT-12** (strength; strength): C22 says "SHOULD finish in the left lane nearest the middle"; gold says MUST end in that lane.
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C18 (TURN-LFT-01): WHEN approaching a left turn at an INTERSECTION, the DRIVER MUST approach as close as practicable to the left-hand edge of the extreme left lane or portion of ROADWAY lawfully available in the direction of travel, UNLESS a different approach is authorized by signs or markings or by the three-lane terminal intersection exception.
  - C22 (TURN-LFT-05): WHEN making a left turn from the extreme left lawful lane onto a two-way street AND the turning path is not otherwise designated, the DRIVER SHOULD finish in the left lane nearest the middle of the street going in the new direction.
- **TURN-GEN-03** (action; faithfulness): C12 and C19 check only the shoulder on the turn side; gold requires "looking over the right and left shoulders".
  - gold: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
  - C12 (TURN-RGT-03): WHEN preparing to turn right, the DRIVER MUST reduce speed, check mirrors and look over the right shoulder for pedestrians, bicyclists and motorcyclists between the vehicle and the curb.
  - C19 (TURN-LFT-02): WHEN preparing to turn left, the DRIVER MUST look over the left shoulder and reduce speed.
- **TURN-UT-01** (condition; conditions and exceptions): C47 requires the far-left lane only "at a signal-controlled INTERSECTION"; gold applies to every U-TURN and also requires signaling.
  - gold: WHEN making a U-TURN, the DRIVER MUST signal and use the left turn lane or far-left lane.
  - C47 (TURN-UTRN-02): WHEN at a signal-controlled INTERSECTION AND a circular green light or green left-turn arrow permits the movement AND in the far left lane lawfully available in the direction of approach, the DRIVER MAY ONLY make an otherwise lawful U-TURN after yielding to conflicting traffic and pedestrians, UNLESS a sign prohibits a U-TURN.
- **TURN-UT-04** (condition; conditions and exceptions): C47 adds "in the far left lane lawfully available"; gold allows a U-TURN at an INTERSECTION on green without that condition.
  - gold: WHEN at an INTERSECTION AND facing a green light or green arrow, the DRIVER MAY make a U-TURN, UNLESS a sign prohibits U-TURNS.
  - C47 (TURN-UTRN-02): WHEN at a signal-controlled INTERSECTION AND a circular green light or green left-turn arrow permits the movement AND in the far left lane lawfully available in the direction of approach, the DRIVER MAY ONLY make an otherwise lawful U-TURN after yielding to conflicting traffic and pedestrians, UNLESS a sign prohibits a U-TURN.
- **TURN-YLD-01** (condition; conditions and exceptions): C33 covers pedestrians "within a marked CROSSWALK or an unmarked CROSSWALK at an INTERSECTION"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C33 (TURN-YLD-03): WHEN a turn crosses the path of a pedestrian crossing the ROADWAY within a marked CROSSWALK or an unmarked CROSSWALK at an INTERSECTION, the DRIVER MUST yield the right-of-way and exercise due care by reducing speed or taking other action necessary to safeguard the pedestrian.
- **TURN-RAB-03** (condition; conditions and exceptions): C63 requires signaling only at "the exit"; gold also requires signaling when "changing lanes in a ROUNDABOUT".
  - gold: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.
  - C63 (TURN-RND-02): WHEN using a roundabout to turn or reverse direction, the DRIVER MUST yield to pedestrians and circulating traffic, enter to the right when there is a safe gap, travel counterclockwise around the island and signal the exit.

## Conflicting extracted rules (0)


## Missing gold rules (14)

- TURN-LT-02: WHEN entering a designated left turn lane, the DRIVER MUST enter at the opening without crossing any solid line.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-15: WHEN preparing to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.
- TURN-CTL-06: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-03: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-04: WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using turn lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (0)

None.

## Out of scope (5)

- C4 (TURN-PREP-04): WHEN giving a turn signal, the DRIVER MAY signal by hand from the left side with hand and arm extended horizontally for left or upward for right, UNLESS signal lamps are required for the dimensions of the vehicle or combination. — hand-and-arm signals are human-only actions
- C9 (TURN-PREP-09): WHEN seeking to enter an INTERSECTION or marked CROSSWALK to turn AND there is insufficient space beyond it to accommodate the vehicle without obstructing through passage, the DRIVER MUST NOT enter the INTERSECTION or marked CROSSWALK. — not blocking an intersection is out of scope per scope notes
- C58 (TURN-BIKE-05): WHEN signaling a right turn by hand, the BICYCLIST MAY extend the right hand and arm horizontally to the right instead of extending the left hand and arm upward. — hand-and-arm signals are human-only actions
- C59 (TURN-USER-01): WHEN a large vehicle is signaling or making a right turn AND there is space between it and the right curb, the DRIVER MUST NOT enter that space to pass while the large vehicle is turning. — passing a turning large vehicle belongs to the overtaking gold set
- C64 (TURN-RND-03): WHEN the intended roundabout exit has been missed, the DRIVER MUST continue around to the exit again rather than stopping or backing up. — missed roundabout exit is out of scope per scope notes

## Extra (no gold equivalent) (7)

- C1 (TURN-PREP-01): WHEN intending to turn a vehicle from a direct course on a ROADWAY, the DRIVER MUST NOT turn until the movement can be made with reasonable safety.
- C5 (TURN-PREP-05): WHEN a turn signal is required AND the distance from the center of the top of the steering post exceeds 24 inches to the left outside limit of the body, cab or load or exceeds 14 feet to the rear limit of the body or load, the DRIVER of a motor vehicle MUST give the signal by signal lamp.
- C25 (TURN-LANE-01): WHEN a TWO-WAY LEFT-TURN LANE is designated at the turning point AND making a left turn or lawful U-TURN from the HIGHWAY, the DRIVER MUST make the turn from the TWO-WAY LEFT-TURN LANE rather than from another lane.
- C28 (TURN-LANE-04): WHEN turning left from a driveway or side street onto a HIGHWAY with a TWO-WAY LEFT-TURN LANE AND the first stage can be made safely after signaling, the DRIVER MAY turn into the TWO-WAY LEFT-TURN LANE and wait there to merge into a travel lane when safe.
- C32 (TURN-YLD-02): WHEN approaching from the opposite direction AND the turning driver has yielded as required and given any required signal and is making a left turn or U-TURN, the DRIVER MUST yield the right-of-way to the turning vehicle.
- C35 (TURN-YLD-05): WHEN turning across a sidewalk to enter or leave a driveway or other property, the DRIVER MUST yield to pedestrians on the sidewalk.
- C61 (TURN-USER-03): WHEN deciding whether the way is clear for a turn AND an approaching motorcycle has a turn signal on, the DRIVER MUST NOT assume the motorcycle will turn solely because its signal is on.

## Covered gold rules (59)

- TURN-SIG-01 ← C3
- TURN-SIG-02 ← C3, C2
- TURN-SIG-04 ← C7
- TURN-RT-01 ← C10
- TURN-RT-02 ← C11
- TURN-RT-04 ← C12
- TURN-RT-05 ← C37, C45
- TURN-RT-06 ← C13
- TURN-RT-07 ← C10, C14
- TURN-RT-08 ← C10, C15
- TURN-RT-10 ← C17
- TURN-RT-11 ← C45
- TURN-RT-12 ← C45
- TURN-LT-01 ← C18
- TURN-LT-03 ← C19
- TURN-LT-04 ← C37
- TURN-LT-05 ← C13
- TURN-LT-07 ← C20
- TURN-LT-10 ← C18
- TURN-LT-13 ← C18
- TURN-LT-14 ← C24
- TURN-CTL-01 ← C26
- TURN-CTL-02 ← C26
- TURN-CTL-03 ← C27
- TURN-CTL-04 ← C27
- TURN-CTL-05 ← C27
- TURN-MARK-01 ← C29
- TURN-MARK-02 ← C30
- TURN-SIGNL-01 ← C38
- TURN-SIGNL-02 ← C40
- TURN-SIGNL-03 ← C39
- TURN-SIGNL-04 ← C44
- TURN-SIGNL-05 ← C43
- TURN-SIGNL-06 ← C42
- TURN-SIGNL-07 ← C8
- TURN-SIGNL-08 ← C8
- TURN-SIGNL-09 ← C8, C16
- TURN-SIGNL-10 ← C41
- TURN-UT-02 ← C29
- TURN-UT-03 ← C49
- TURN-UT-05 ← C30
- TURN-UT-06 ← C46
- TURN-UT-07 ← C53
- TURN-UT-08 ← C30
- TURN-UT-09 ← C50
- TURN-UT-10 ← C52
- TURN-UT-11 ← C51
- TURN-UT-12 ← C48
- TURN-YLD-02 ← C31, C33
- TURN-YLD-04 ← C34
- TURN-YLD-05 ← C36
- TURN-USER-01 ← C60
- TURN-USER-02 ← C60
- TURN-BIKE-01 ← C55
- TURN-BIKE-02 ← C54
- TURN-BIKE-03 ← C56, C54
- TURN-BIKE-05 ← C57
- TURN-RAB-01 ← C62
- TURN-RAB-02 ← C62, C63

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| DIVIDED HIGHWAY | (no gold equivalent) |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
