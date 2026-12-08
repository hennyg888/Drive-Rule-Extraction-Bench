# Semantic match: ca_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_turning_no-images_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261208-142032-eval-match-7-extractions` |
| Gold rules | 60 covered, 10 partial, 15 missing |
| Extracted rules (93) | 73 match, 0 conflict, 1 duplicate, 12 out of scope, 7 extra |

## Partial gold rules (10)

- **TURN-SIG-02** (strength; strength): C2 says "SHOULD begin signaling at least 100 feet"; gold says "MUST start signaling about 100 feet".
  - gold: WHEN preparing to turn, the DRIVER MUST start signaling about 100 feet before the turn.
  - C2 (TURN-GEN-02): WHEN making a RIGHT TURN or LEFT TURN, the DRIVER SHOULD begin signaling at least 100 feet before the turn.
- **TURN-SIG-04** (strength; strength): C4 says "SHOULD turn off the signal"; gold says "MUST turn off the turn signal".
  - gold: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
  - C4 (TURN-GEN-04): WHEN the turn signal is no longer needed after a turn, the DRIVER SHOULD turn off the signal.
- **TURN-RT-03** (action; faithfulness): C14 only covers users "between the vehicle and the curb"; gold also requires watching pedestrians crossing and cyclists "riding next to the vehicle".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C14 (TURN-GEN-14): WHEN making a turn, the DRIVER MUST watch for pedestrians, bicyclists, and motorcyclists between the vehicle and the curb.
- **TURN-LT-09** (strength; strength): C54 says "SHOULD start and end the turn in the left lane"; gold says "MUST start the turn in the left lane".
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C54 (TURN-LT-13): WHEN making a LEFT TURN from a two-way street onto a two-way street, the DRIVER SHOULD start and end the turn in the left lane closest to the middle of the street.
  - C17 (TURN-GEN-17): WHEN signs or arrows indicate that a turn may be made from or ended in more than one lane, the DRIVER MAY turn from or end in any indicated lane.
- **TURN-LT-12** (strength; strength): C57 says "SHOULD end the turn in the left lane closest to the middle"; gold says MUST end it there.
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C56 (TURN-LT-15): WHEN making a LEFT TURN from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane.
  - C57 (TURN-LT-16): WHEN making a LEFT TURN from a one-way street onto a two-way street, the DRIVER SHOULD end the turn in the left lane closest to the middle of the street going in the vehicle's direction.
  - C17 (TURN-GEN-17): WHEN signs or arrows indicate that a turn may be made from or ended in more than one lane, the DRIVER MAY turn from or end in any indicated lane.
  - C24 (TURN-GEN-24): WHEN making a RIGHT TURN or LEFT TURN at a T intersection from a one-way street onto a two-way street, the DRIVER MAY turn from the center lane.
- **TURN-CTL-04** (action; faithfulness): C10 only requires to "look over the shoulder to check blind spots"; gold also requires to "signal" when moving into the lane.
  - gold: WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.
  - C10 (TURN-GEN-10): WHEN turning left from a CENTER LEFT TURN LANE, the DRIVER MUST look over the shoulder to check blind spots.
- **TURN-GEN-03** (action; faithfulness): C34/C47 check only one shoulder per turn direction; gold requires "looking over the right and left shoulders" at every intersection turn.
  - gold: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
  - C34 (TURN-RT-03): WHEN making a RIGHT TURN, the DRIVER MUST look over the right shoulder and reduce speed.
  - C47 (TURN-LT-06): WHEN making a LEFT TURN, the DRIVER MUST look over the left shoulder and reduce speed.
- **TURN-YLD-01** (condition; conditions and exceptions): C20 limits yielding to pedestrians "in the CROSSWALK"; gold requires yielding to pedestrians "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C20 (TURN-GEN-20): WHEN turning into or across a CROSSWALK, the DRIVER MUST yield to pedestrians in the CROSSWALK.
- **TURN-YLD-03** (condition; conditions and exceptions): C23 applies at any T intersection; gold limits it to one "without stop or yield signs".
  - gold: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
  - C23 (TURN-GEN-23): WHEN making a turn at a T intersection where the through road continues straight, the DRIVER MUST yield to vehicles, bicyclists, and pedestrians on the through road.
- **TURN-RAB-02** (action; faithfulness): C93 says only "enter and continue driving"; gold requires to "enter in the left lane" and drive counter-clockwise.
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C93 (TURN-RB-12): WHEN turning left in a ROUNDABOUT, the DRIVER MUST enter and continue driving until reaching the chosen exit.

## Conflicting extracted rules (0)


## Missing gold rules (15)

- TURN-CTL-01: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane.
- TURN-MARK-01: WHEN turning left to enter or exit a driveway or private road AND there is a single set of double solid yellow lines, the DRIVER MAY cross the double yellow lines to make the turn.
- TURN-MARK-02: WHEN there is a BARRIER beside the DRIVER's lane, the DRIVER MUST NOT make a left turn or a U-TURN across the BARRIER, UNLESS the turn is made at a designated opening in the BARRIER.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-07: WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-03: WHEN preparing to make a turn AND a BICYCLIST is in the path toward the turn, the DRIVER MUST merge safely behind the BICYCLIST.
- TURN-BIKE-05: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (1)

- C5 (TURN-GEN-05): WHEN planning a LEFT TURN, the DRIVER SHOULD use the left lane to turn left. — weaker SHOULD repeat of C42's left-lane rule

## Out of scope (12)

- C19 (TURN-GEN-19): WHEN pedestrians or vehicles block the pathway across an intersection AND the traffic signal light is green, the DRIVER MUST NOT start across the intersection. — about not blocking an intersection, out of scope per notes
- C79 (TURN-SIG-06): WHEN a green traffic signal light is displayed, the DRIVER MUST proceed only with enough space to clear the intersection without creating a danger. — about clearing/not blocking the intersection, out of scope per notes
- C80 (TURN-SIG-07): WHEN a green traffic signal light is displayed, the DRIVER MUST NOT enter the intersection if the DRIVER cannot get completely across before the traffic signal light turns red. — about not blocking the intersection on green, out of scope per notes
- C82 (TURN-RB-01): WHEN approaching a ROUNDABOUT, the DRIVER MUST slow down. — entering a roundabout, out of scope per notes
- C83 (TURN-RB-02): WHEN approaching a ROUNDABOUT, the DRIVER MUST yield to all traffic already in the ROUNDABOUT. — entering a roundabout, out of scope per notes
- C84 (TURN-RB-03): WHEN entering a ROUNDABOUT, the DRIVER MUST enter heading to the right when there is a big enough gap in traffic to merge safely. — entering a roundabout, out of scope per notes
- C85 (TURN-RB-04): WHEN using a ROUNDABOUT, the DRIVER MUST watch for signs and lane markings that guide the DRIVER. — circulating in a roundabout, out of scope per notes
- C86 (TURN-RB-05): WHEN using a ROUNDABOUT, the DRIVER MUST travel in a counter-clockwise direction. — circulating in a roundabout, out of scope per notes
- C87 (TURN-RB-06): WHEN using a ROUNDABOUT, the DRIVER MUST NOT stop or pass. — circulating in a roundabout, out of scope per notes
- C89 (TURN-RB-08): WHEN the DRIVER misses an exit from a ROUNDABOUT, the DRIVER MUST continue around the ROUNDABOUT until returning to the exit. — missed roundabout exit, out of scope per notes
- C90 (TURN-RB-09): WHEN using a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the entry or exit lane based on the destination. — general roundabout lane choice, circulating out of scope
- C92 (TURN-RB-11): WHEN going straight in a ROUNDABOUT, the DRIVER MAY choose either lane and exit in the lane the DRIVER entered. — going straight at a roundabout, out of scope per notes

## Extra (no gold equivalent) (7)

- C18 (TURN-GEN-18): WHEN stopping behind a vehicle at a LIMIT LINE, the DRIVER MUST leave enough space to see the vehicle's rear wheels.
- C21 (TURN-GEN-21): WHEN the DRIVER is at or approaching a traffic signal or sign while making a turn, the DRIVER MUST yield to pedestrians, bicyclists, and other nearby vehicles that may have the right-of-way.
- C22 (TURN-GEN-22): WHEN making a turn at an intersection without stop or yield signs, the DRIVER MUST yield to the vehicle, pedestrian, or bicyclist that arrived first, or to the vehicle, pedestrian, or bicyclist on the right if arriving at the same time.
- C25 (TURN-GEN-25): WHEN a CROSSWALK has a LIMIT LINE before it AND a pedestrian is crossing the CROSSWALK, the DRIVER MUST stop at the LIMIT LINE and allow the pedestrian to cross.
- C29 (TURN-GEN-29): WHEN turning across railroad tracks AND the DRIVER does not have enough room to completely cross the tracks, the DRIVER MUST NOT begin the turn.
- C30 (TURN-GEN-30): WHEN about to make a turn, the BICYCLIST MUST look over the shoulder to make sure the lane is clear.
- C78 (TURN-SIG-05): WHEN a green traffic signal light is displayed, the DRIVER SHOULD stop for any vehicle, bicyclist, or pedestrian in the intersection.

## Covered gold rules (60)

- TURN-SIG-01 ← C1
- TURN-SIG-03 ← C3
- TURN-RT-01 ← C32, C17, C24
- TURN-RT-02 ← C33
- TURN-RT-04 ← C34
- TURN-RT-05 ← C15, C38
- TURN-RT-06 ← C16
- TURN-RT-07 ← C35, C32, C17, C24, C41
- TURN-RT-08 ← C40, C17
- TURN-RT-09 ← C41
- TURN-RT-10 ← C37
- TURN-RT-11 ← C38
- TURN-RT-12 ← C39
- TURN-LT-01 ← C42, C17, C24
- TURN-LT-02 ← C43
- TURN-LT-03 ← C47
- TURN-LT-04 ← C15
- TURN-LT-05 ← C16
- TURN-LT-06 ← C48, C49, C59, C17
- TURN-LT-07 ← C50
- TURN-LT-08 ← C51, C52
- TURN-LT-10 ← C55, C17
- TURN-LT-11 ← C59
- TURN-LT-13 ← C58, C17
- TURN-LT-14 ← C24
- TURN-LT-15 ← C60
- TURN-CTL-02 ← C44, C8
- TURN-CTL-03 ← C9
- TURN-CTL-05 ← C11
- TURN-CTL-06 ← C45, C46
- TURN-GEN-01 ← C6
- TURN-GEN-02 ← C7
- TURN-SIGNL-01 ← C36
- TURN-SIGNL-02 ← C74, C75
- TURN-SIGNL-03 ← C53, C15
- TURN-SIGNL-04 ← C76
- TURN-SIGNL-05 ← C77
- TURN-SIGNL-06 ← C81
- TURN-SIGNL-09 ← C17
- TURN-UT-01 ← C62
- TURN-UT-02 ← C63
- TURN-UT-03 ← C64
- TURN-UT-04 ← C65
- TURN-UT-05 ← C66
- TURN-UT-06 ← C67
- TURN-UT-07 ← C68
- TURN-UT-08 ← C69
- TURN-UT-09 ← C70
- TURN-UT-10 ← C71
- TURN-UT-11 ← C72
- TURN-UT-12 ← C73
- TURN-YLD-02 ← C61
- TURN-YLD-04 ← C26
- TURN-USER-01 ← C27
- TURN-USER-02 ← C28
- TURN-BIKE-01 ← C12
- TURN-BIKE-02 ← C13
- TURN-BIKE-04 ← C31
- TURN-RAB-01 ← C91
- TURN-RAB-03 ← C88

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| NO TURN ON RED SIGN | (no gold equivalent) |
| NO U-TURN SIGN | (no gold equivalent) |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| ROUNDABOUT | ROUNDABOUT |
