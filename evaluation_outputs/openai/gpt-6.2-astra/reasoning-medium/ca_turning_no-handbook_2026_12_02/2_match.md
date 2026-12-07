# Semantic match: ca_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 40 covered, 16 partial, 29 missing |
| Extracted rules (46) | 38 match, 1 conflict, 0 duplicate, 2 out of scope, 5 extra |

## Partial gold rules (16)

- **TURN-SIG-01** (condition; conditions and exceptions): C2 applies only "when another vehicle may be affected"; gold requires signaling "even when no other vehicles are seen".
  - gold: WHEN preparing to turn, the DRIVER MUST signal the turn, even when no other vehicles are seen around the DRIVER.
  - C2 (TURN-PREP-02): WHEN preparing to turn AND another vehicle may be affected by the movement, the DRIVER MUST give the appropriate turn signal continuously during at least the last 100 feet traveled before turning.
- **TURN-SIG-02** (condition; conditions and exceptions): C2 limits the 100-foot signal to "another vehicle may be affected"; gold applies "when preparing to turn" always.
  - gold: WHEN preparing to turn, the DRIVER MUST start signaling about 100 feet before the turn.
  - C2 (TURN-PREP-02): WHEN preparing to turn AND another vehicle may be affected by the movement, the DRIVER MUST give the appropriate turn signal continuously during at least the last 100 feet traveled before turning.
- **TURN-RT-03** (condition; granularity): C4 says generally "look for ... pedestrians, bicyclists and motorcyclists in the intended path"; gold names those between vehicle and curb and beside it.
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C4 (TURN-PREP-04): WHEN moving into position for a turn, the DRIVER MUST check mirrors and the blind spot on the turning side and look for traffic, pedestrians, bicyclists and motorcyclists in the intended path.
- **TURN-RT-05** (condition; conditions and exceptions): C7 applies to "a steady circular red signal"; gold also covers "a red arrow or a stop sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C7 (TURN-CTRL-02): WHEN facing a steady circular red signal before a turn, the DRIVER MUST stop at the marked limit line or, if none, before entering the near CROSSWALK or, if none, before entering the INTERSECTION.
- **TURN-LT-04** (condition; conditions and exceptions): C7 applies to "a steady circular red signal"; gold also covers "a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C7 (TURN-CTRL-02): WHEN facing a steady circular red signal before a turn, the DRIVER MUST stop at the marked limit line or, if none, before entering the near CROSSWALK or, if none, before entering the INTERSECTION.
- **TURN-LT-09** (strength; strength): C22 says "SHOULD complete the turn in the left lane nearest the center line"; gold says MUST end there.
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C20 (TURN-LFT-01): WHEN turning left at an INTERSECTION, the DRIVER MUST approach in the extreme left-hand lane lawfully available in the direction of travel and enter the INTERSECTION before turning left, UNLESS official signs or markings direct or permit a different movement.
  - C22 (TURN-LFT-03): WHEN turning left from a two-way street into another two-way street from the lane nearest the center line, the DRIVER SHOULD complete the turn in the left lane nearest the center line of the street entered, UNLESS signs or markings direct otherwise.
- **TURN-LT-11** (condition; conditions and exceptions): C21 allows "any lane lawfully available" on any left turn; gold only onto a one-way street with "three or more lanes".
  - gold: WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
  - C21 (TURN-LFT-02): WHEN completing a left turn at an INTERSECTION, the DRIVER MAY enter any lane lawfully available to traffic moving in the intended direction on the roadway entered, UNLESS signs or markings prescribe a particular path.
- **TURN-LT-14** (action; faithfulness): C16 allows only "turn right from the middle lane"; gold allows turning "either right or left from the center lane".
  - gold: WHEN turning at a T INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.
  - C16 (TURN-RT-03): WHEN a highway with three marked lanes for traffic moving in one direction ends at an intersecting highway carrying traffic in both directions, the DRIVER MAY turn right from the middle lane into a lane lawfully available to traffic traveling in that direction, UNLESS official controls prohibit the movement.
- **TURN-GEN-03** (action; faithfulness): C4 checks "the blind spot on the turning side"; gold requires looking over "the right and left shoulders".
  - gold: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
  - C4 (TURN-PREP-04): WHEN moving into position for a turn, the DRIVER MUST check mirrors and the blind spot on the turning side and look for traffic, pedestrians, bicyclists and motorcyclists in the intended path.
- **TURN-UT-01** (condition; conditions and exceptions): C35 requires the "far-left lane" only "at an INTERSECTION with a green light"; gold applies to every U-turn.
  - gold: WHEN making a U-TURN, the DRIVER MUST signal and use the left turn lane or far-left lane.
  - C35 (TURN-UT-04): WHEN at an INTERSECTION with a green light or a green left arrow AND the U-TURN can be made safely, the DRIVER MAY make a U-TURN from the far-left lane lawfully available in the direction of travel, UNLESS a sign prohibits the U-TURN.
- **TURN-YLD-01** (condition; conditions and exceptions): C40 applies "across a CROSSWALK in which a pedestrian is crossing"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C40 (TURN-USER-01): WHEN turning across a CROSSWALK in which a pedestrian is crossing, the DRIVER MUST yield the right-of-way to the pedestrian and exercise due care for the pedestrian's safety.
- **TURN-YLD-02** (condition; conditions and exceptions): C40 yields only to pedestrians in a CROSSWALK; gold requires giving right-of-way to "any PEDESTRIAN".
  - gold: WHEN turning left at an INTERSECTION, the DRIVER MUST check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN, and to any approaching vehicle that is close enough to be dangerous.
  - C23 (TURN-LFT-04): WHEN turning left or making a U-TURN onto a highway or turning left into public or private property or an alley, the DRIVER MUST yield to vehicles approaching from the opposite direction that are close enough to constitute a hazard at any time during the movement and continue yielding until the turn can be made with reasonable safety.
  - C40 (TURN-USER-01): WHEN turning across a CROSSWALK in which a pedestrian is crossing, the DRIVER MUST yield the right-of-way to the pedestrian and exercise due care for the pedestrian's safety.
- **TURN-YLD-04** (condition; conditions and exceptions): C45 applies only where "the DRIVER intends to turn right"; gold applies "WHEN turning" in any direction.
  - gold: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
  - C45 (TURN-USER-06): WHEN a blind pedestrian using a white cane or guide dog is waiting to cross at the corner where the DRIVER intends to turn right, the DRIVER MUST NOT turn right without looking for the pedestrian or turn across the pedestrian's path.
- **TURN-USER-02** (action; faithfulness): C46 only forbids turning "in front of an approaching light-rail vehicle"; gold adds completing the turn "only when the traffic light indicates".
  - gold: WHEN about to turn across light rail tracks, the DRIVER MUST check for approaching LIGHT RAIL VEHICLES and complete the turn only when the traffic light indicates the DRIVER may proceed.
  - C46 (TURN-USER-07): WHEN turning across light-rail tracks, the DRIVER MUST NOT turn in front of an approaching light-rail vehicle.
- **TURN-BIKE-01** (action; faithfulness): C17 only says "entering no more than 200 feet before the turn"; gold also forbids driving in the BIKE LANE otherwise.
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C17 (TURN-RT-04): WHEN a turn requires crossing an adjacent BIKE LANE AND entry into that lane is permitted, the DRIVER of a motor vehicle MUST yield to bicyclists and merge safely into the BIKE LANE before turning, entering no more than 200 feet before the turn.
- **TURN-BIKE-03** (action; faithfulness): C43 says "MUST NOT overtake the bicyclist and turn immediately in front"; gold requires to "merge safely behind the BICYCLIST".
  - gold: WHEN preparing to make a turn AND a BICYCLIST is in the path toward the turn, the DRIVER MUST merge safely behind the BICYCLIST.
  - C43 (TURN-USER-04): WHEN preparing to turn right across the path of a bicyclist traveling in the same direction, the DRIVER MUST NOT overtake the bicyclist and turn immediately in front of them.
  - C17 (TURN-RT-04): WHEN a turn requires crossing an adjacent BIKE LANE AND entry into that lane is permitted, the DRIVER of a motor vehicle MUST yield to bicyclists and merge safely into the BIKE LANE before turning, entering no more than 200 feet before the turn.

## Conflicting extracted rules (1)

- **C21 (TURN-LFT-02): WHEN completing a left turn at an INTERSECTION, the DRIVER MAY enter any lane lawfully available to traffic moving in the intended direction on the roadway entered, UNLESS signs or markings prescribe a particular path.** (action; faithfulness): C21 says "MAY enter any lane lawfully available"; gold requires completing the turn "in the left lane" closest to the middle.
  - gold TURN-LT-06: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - gold TURN-LT-12: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.

## Missing gold rules (29)

- TURN-SIG-03: WHEN the DRIVER plans to turn shortly after crossing an INTERSECTION, the DRIVER SHOULD signal when almost through the INTERSECTION.
- TURN-SIG-04: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
- TURN-RT-02: WHEN preparing to make a right turn AND a designated right turn lane is available, the DRIVER MUST enter the right turn lane at its opening.
- TURN-RT-12: WHEN turning right from a DEDICATED RIGHT TURN LANE AND there is a traffic light or sign on the right curb of that lane, the DRIVER MUST obey that light or sign.
- TURN-LT-02: WHEN entering a designated left turn lane, the DRIVER MUST enter at the opening without crossing any solid line.
- TURN-LT-06: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-12: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
- TURN-LT-15: WHEN preparing to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.
- TURN-CTL-01: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane.
- TURN-CTL-03: WHEN preparing to turn left from a CENTER LEFT TURN LANE, the DRIVER MUST look for other vehicles coming toward the DRIVER in the CENTER LEFT TURN LANE.
- TURN-CTL-04: WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.
- TURN-CTL-06: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-04: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-03: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-04: WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using turn lanes.
- TURN-BIKE-05: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.
- TURN-RAB-01: WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the right lane and exit in the right lane.
- TURN-RAB-02: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
- TURN-RAB-03: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.

## Duplicates (0)

None.

## Out of scope (2)

- C3 (TURN-PREP-03): WHEN signaling a turn, the DRIVER MAY use the corresponding signal lamp or signal from the left side with the hand and arm horizontal for left or extended upward for right, UNLESS a signal lamp is required for the vehicle. — hand-and-arm signals are a human-only task
- C13 (TURN-CTRL-08): WHEN turning at an INTERSECTION AND there is insufficient space on the other side for the vehicle without obstructing through passage from either side, the DRIVER MUST NOT enter the INTERSECTION or marked CROSSWALK. — not blocking an intersection is out of scope per scope notes

## Extra (no gold equivalent) (5)

- C24 (TURN-LFT-05): WHEN approaching from the opposite direction AND a turning driver has yielded as required, given any required signal and begun a left turn or U-TURN, the DRIVER MUST yield the right-of-way to the turning vehicle.
- C26 (TURN-MARK-01): WHEN a TWO-WAY LEFT-TURN LANE is provided AND preparing for a left turn or a permitted U-TURN from the highway, the DRIVER MUST use that lane rather than turning from another lane, UNLESS another lane is designated for the turn.
- C29 (TURN-MARK-04): WHEN turning left from a driveway or side street onto a highway with a TWO-WAY LEFT-TURN LANE AND entry is safe, the DRIVER MAY turn into the TWO-WAY LEFT-TURN LANE and wait there until it is safe to merge into traffic.
- C41 (TURN-USER-02): WHEN turning into or out of a driveway across a sidewalk, the DRIVER MUST yield the right-of-way to pedestrians on the sidewalk.
- C44 (TURN-USER-05): WHEN a large vehicle ahead signals a right turn and swings left to make the turn, the DRIVER MUST NOT drive between the turning vehicle and the right curb.

## Covered gold rules (40)

- TURN-RT-01 ← C14
- TURN-RT-04 ← C4, C5
- TURN-RT-06 ← C5, C1
- TURN-RT-07 ← C14, C15, C16
- TURN-RT-08 ← C14
- TURN-RT-09 ← C15
- TURN-RT-10 ← C18
- TURN-RT-11 ← C19
- TURN-LT-01 ← C20
- TURN-LT-03 ← C4, C5
- TURN-LT-05 ← C5, C1
- TURN-LT-07 ← C25
- TURN-LT-10 ← C20
- TURN-LT-13 ← C20
- TURN-CTL-02 ← C27
- TURN-CTL-05 ← C28
- TURN-MARK-01 ← C30
- TURN-MARK-02 ← C31
- TURN-SIGNL-01 ← C8
- TURN-SIGNL-02 ← C10
- TURN-SIGNL-03 ← C9
- TURN-SIGNL-05 ← C12
- TURN-SIGNL-06 ← C11
- TURN-SIGNL-07 ← C6
- TURN-SIGNL-08 ← C6
- TURN-SIGNL-09 ← C6
- TURN-UT-02 ← C30
- TURN-UT-03 ← C34
- TURN-UT-04 ← C35
- TURN-UT-05 ← C31
- TURN-UT-06 ← C6
- TURN-UT-07 ← C36
- TURN-UT-08 ← C31
- TURN-UT-09 ← C32
- TURN-UT-10 ← C37
- TURN-UT-11 ← C38, C39
- TURN-UT-12 ← C33
- TURN-YLD-05 ← C42
- TURN-USER-01 ← C46
- TURN-BIKE-02 ← C17, C4

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| U-TURN | U-TURN |
| INTERSECTION | INTERSECTION |
| BIKE LANE | BIKE LANE |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| CROSSWALK | CROSSWALK |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
