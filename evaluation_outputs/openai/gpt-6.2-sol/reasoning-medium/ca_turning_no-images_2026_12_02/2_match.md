# Semantic match: ca_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 74 covered, 8 partial, 3 missing |
| Extracted rules (117) | 82 match, 0 conflict, 2 duplicate, 11 out of scope, 22 extra |

## Partial gold rules (8)

- **TURN-RT-03** (action; faithfulness): C28/C78 omit gold's "bicyclists and motorcyclists riding next to the vehicle"; only crossing pedestrians and those between vehicle and curb.
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C28 (TURN-RGHT-03): WHEN preparing to turn right, the DRIVER MUST check for crossing pedestrians and for pedestrians, bicyclists and motorcyclists between the vehicle and the curb.
  - C78 (TURN-YLD-02): WHEN making a turn, the DRIVER MUST watch for pedestrians, motorcycles and bicycles between the vehicle and the curb.
- **TURN-RT-05** (exception; conditions and exceptions): C31 has no exception; gold adds "UNLESS turning from a DEDICATED RIGHT TURN LANE" with no curb light or sign.
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C31 (TURN-RGHT-06): WHEN stopping before a right turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE if present, otherwise before entering the CROSSWALK if present, otherwise before entering the INTERSECTION.
- **TURN-RT-07** (exception; conditions and exceptions): C33's end-lane rule lacks gold's exception "the DRIVER is in the center lane at a T INTERSECTION".
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C26 (TURN-RGHT-01): WHEN approaching a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows authorize another starting lane used for the turn OR the turn is from the center lane at a T INTERSECTION from a one-way street onto a two-way street.
  - C33 (TURN-RGHT-08): WHEN completing a right turn, the DRIVER MUST finish in the lane closest to the right edge without swinging wide into another lane, UNLESS signs or arrows authorize another receiving lane used for the turn OR turning from a one-way street onto a one-way street and it is safe to finish in another lane.
- **TURN-RT-08** (condition; granularity): Only the general C26 "drive close to the right edge" applies; gold specifically requires starting "in the far-right lane" for one-way to one-way.
  - gold: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C26 (TURN-RGHT-01): WHEN approaching a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows authorize another starting lane used for the turn OR the turn is from the center lane at a T INTERSECTION from a one-way street onto a two-way street.
- **TURN-CTL-06** (condition; conditions and exceptions): C39 applies only "to turn left"; gold applies whenever "entering a two-way CENTER LEFT TURN LANE", including U-turns.
  - gold: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
  - C39 (TURN-LEFT-03): WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST enter within 200 feet of the turn, yield to vehicles, bicyclists and motorcyclists already in the lane and always yield to pedestrians.
- **TURN-SIGNL-01** (strength; strength): C34 says "MAY ONLY turn right"; gold says "MAY turn right", a permission without the added prohibition.
  - gold: WHEN facing a solid red light AND the DRIVER has made a complete stop at the stop or LIMIT LINE AND the DRIVER has yielded to PEDESTRIANS AND it is safe, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light.
  - C34 (TURN-RGHT-09): WHEN facing a solid red light AND no No Turn on Red sign is posted AND the vehicle has made a complete stop behind the LIMIT LINE or, if none, before the CROSSWALK or, if none, before the INTERSECTION AND the DRIVER has yielded to pedestrians and other road users with priority AND it is safe to turn, the DRIVER MAY ONLY turn right following the applicable right-turn procedure.
- **TURN-BIKE-05** (condition; conditions and exceptions): C113 limits to "turning left from a one-way street onto a one-way street"; gold applies to any "left turn".
  - gold: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
  - C113 (TURN-BIKE-02): WHEN turning left from a one-way street onto a one-way street with a left-turn lane, the CYCLIST MAY use the left-turn lane.
- **TURN-RAB-02** (action; faithfulness): C104 says only "enter and continue around"; gold requires "enter in the left lane".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C104 (TURN-RNDA-08): WHEN turning left through a multilane ROUNDABOUT, the DRIVER MUST enter and continue around to the exit in the intended direction.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- TURN-CTL-01: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.

## Duplicates (2)

- C6 (TURN-PREP-06): WHEN preparing to turn, the DRIVER SHOULD signal at least 100 feet before the turn. — weaker SHOULD repeat of C29/C40 signaling distance
- C9 (TURN-PREP-09): WHEN choosing a lane in preparation for a left turn, the DRIVER SHOULD use the left lane. — weaker repeat of C37 left-turn lane position

## Out of scope (11)

- C1 (TURN-PREP-01): WHEN using hand-to-hand steering for a turn, the DRIVER MUST start with hands at 9 and 3 o’clock or 8 and 4 o’clock, retain those positions through the turn and not cross the hands over the middle of the wheel. — hand positions on the steering wheel
- C2 (TURN-PREP-02): WHEN turning at low speed, the DRIVER MUST use hand-over-hand steering by starting at 8 and 4 o’clock, reaching across to grasp the opposite side, releasing the other hand and reaching it across the arm still holding the wheel to grip and pull up. — hand-over-hand steering technique
- C3 (TURN-PREP-03): WHEN steering with one hand while turning in reverse to see behind the vehicle, the DRIVER MUST place the steering hand at 12 o’clock on the wheel. — hand position on the steering wheel
- C5 (TURN-PREP-05): WHEN signaling a turn AND the signal lights are not functioning or are hard to see in bright sunlight, the DRIVER MUST use the appropriate hand-and-arm signal. — hand-and-arm signals
- C72 (TURN-CTRL-08): WHEN approaching an INTERSECTION to turn AND pedestrians or vehicles block the path or there is not enough space to cross completely before the traffic light turns red, the DRIVER MUST NOT enter the INTERSECTION even with a green light. — not blocking an intersection is out of scope per scope notes
- C93 (TURN-YLD-17): WHEN preparing to turn AND a PEDESTRIAN makes eye contact before crossing, the DRIVER MUST yield to the PEDESTRIAN. — triggered by eye contact, a human-only cue
- C97 (TURN-RNDA-01): WHEN approaching a ROUNDABOUT to turn, the DRIVER MUST slow down, yield to all traffic already in the ROUNDABOUT and enter heading right when there is a big enough gap to merge safely. — entering a roundabout is out of scope per scope notes
- C98 (TURN-RNDA-02): WHEN using a ROUNDABOUT to turn, the DRIVER MUST watch for signs and lane markings that guide the movement. — circulating in a roundabout is out of scope
- C99 (TURN-RNDA-03): WHEN circulating in a ROUNDABOUT to turn, the DRIVER MUST travel counterclockwise without stopping or passing. — circulating in a roundabout is out of scope
- C101 (TURN-RNDA-05): WHEN the intended turn exit in a ROUNDABOUT has been missed, the DRIVER MUST continue around until returning to that exit. — missed roundabout exit is out of scope per scope notes
- C112 (TURN-BIKE-01): WHEN signaling a turn, the CYCLIST MAY hold an arm straight out pointing in the intended turn direction. — hand-and-arm signals

## Extra (no gold equivalent) (22)

- C16 (TURN-MARK-03): WHEN a CENTER LEFT TURN LANE serves the intended left turn or U-TURN, the DRIVER MUST use that lane to prepare for and make the turn.
- C66 (TURN-CTRL-02): WHEN a flashing red signal governs the intended turn, the DRIVER MUST stop before proceeding with the turn.
- C67 (TURN-CTRL-03): WHEN stopped for a flashing red signal governing the intended turn AND it is safe to proceed, the DRIVER MAY proceed with the turn.
- C68 (TURN-CTRL-04): WHEN approaching an INTERSECTION to turn AND the governing signal shows a solid yellow light, the DRIVER MUST stop if able to do so safely, otherwise cross the INTERSECTION cautiously.
- C70 (TURN-CTRL-06): WHEN approaching a turn governed by a flashing yellow circular signal, the DRIVER MUST slow down and proceed alertly and with caution.
- C73 (TURN-CTRL-09): WHEN preparing to turn on a green traffic light AND a vehicle, bicyclist or pedestrian is in the INTERSECTION, the DRIVER SHOULD stop for that road user.
- C75 (TURN-CTRL-11): WHEN approaching an INTERSECTION to turn AND the traffic light is not working, the DRIVER MUST stop as at an all-way stop and then proceed cautiously when it is safe.
- C80 (TURN-YLD-04): WHEN at or approaching a traffic signal or sign to turn, the DRIVER MUST yield to pedestrians, bicyclists and nearby vehicles that have the right-of-way.
- C81 (TURN-YLD-05): WHEN turning where pedestrians are crossing AND the Don’t Walk or raised-hand signal is flashing, the DRIVER MUST yield to the pedestrians.
- C82 (TURN-YLD-06): WHEN approaching a stop sign to turn, the DRIVER MUST make a full stop at the LIMIT LINE if present, otherwise before entering the CROSSWALK if present, otherwise before entering the INTERSECTION, and check traffic in all directions before proceeding.
- C83 (TURN-YLD-07): WHEN approaching a red Yield sign to turn, the DRIVER MUST slow down and be ready to stop to let vehicles, bicyclists and pedestrians pass before proceeding.
- C85 (TURN-YLD-09): WHEN turning AND giving up the right-of-way will help prevent a collision, the DRIVER MUST give up the right-of-way without assuming that others will yield.
- C86 (TURN-YLD-10): WHEN about to enter an INTERSECTION to turn, the DRIVER MUST look left, right and ahead for vehicles, bicyclists and pedestrians and be prepared to slow or stop if necessary.
- C87 (TURN-YLD-11): WHEN preparing to turn at an INTERSECTION without stop or yield signs OR preparing to turn after stopping at an all-way stop, the DRIVER MUST yield to a vehicle that arrived first and, on simultaneous arrival, yield to a vehicle, bicyclist or pedestrian on the right, UNLESS a conflicting traffic control or a more specific right-of-way rule governs the movement.
- C90 (TURN-YLD-14): WHEN turning on a green traffic light, the DRIVER MUST proceed with caution, yield to pedestrians and proceed only if there is enough space to avoid endangering an oncoming vehicle, bicyclist or pedestrian.
- C95 (TURN-YLD-19): WHEN turning near a PEDESTRIAN using a white cane or guide dog, the DRIVER SHOULD be careful to avoid endangering the PEDESTRIAN.
- C96 (TURN-YLD-20): WHEN stopping to make a turn at a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.
- C102 (TURN-RNDA-06): WHEN choosing an entry or exit lane for a turn at a multilane ROUNDABOUT, the DRIVER MUST choose the lane based on the destination.
- C108 (TURN-SHRD-04): WHEN a law enforcement officer or firefighter directs or signals the turning movement, the DRIVER MUST obey the direction even if it conflicts with an existing sign, signal or law.
- C109 (TURN-SHRD-05): WHEN entering or exiting a driveway or alley, the DRIVER MAY drive on or cross the sidewalk for that maneuver.
- C114 (TURN-BIKE-03): WHEN turning, the CYCLIST MUST obey traffic signs, signal lights and basic right-of-way rules and yield to pedestrians.
- C115 (TURN-BIKE-04): WHEN about to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear.

## Covered gold rules (74)

- TURN-SIG-01 ← C4
- TURN-SIG-02 ← C29, C40
- TURN-SIG-03 ← C7
- TURN-SIG-04 ← C8
- TURN-RT-01 ← C26
- TURN-RT-02 ← C27
- TURN-RT-04 ← C30
- TURN-RT-06 ← C32
- TURN-RT-09 ← C33
- TURN-RT-10 ← C21
- TURN-RT-11 ← C35
- TURN-RT-12 ← C36
- TURN-LT-01 ← C37
- TURN-LT-02 ← C38
- TURN-LT-03 ← C41
- TURN-LT-04 ← C42
- TURN-LT-05 ← C43
- TURN-LT-06 ← C44, C45
- TURN-LT-07 ← C45
- TURN-LT-08 ← C46, C47
- TURN-LT-09 ← C49, C44
- TURN-LT-10 ← C49
- TURN-LT-11 ← C50
- TURN-LT-12 ← C51, C44
- TURN-LT-13 ← C51
- TURN-LT-14 ← C79
- TURN-LT-15 ← C52
- TURN-CTL-02 ← C17, C39
- TURN-CTL-03 ← C18
- TURN-CTL-04 ← C18
- TURN-CTL-05 ← C18
- TURN-MARK-01 ← C14
- TURN-MARK-02 ← C15
- TURN-GEN-01 ← C10
- TURN-GEN-02 ← C11
- TURN-GEN-03 ← C12
- TURN-GEN-04 ← C13
- TURN-GEN-05 ← C110
- TURN-GEN-06 ← C111
- TURN-SIGNL-02 ← C65
- TURN-SIGNL-03 ← C48
- TURN-SIGNL-04 ← C69
- TURN-SIGNL-05 ← C71
- TURN-SIGNL-06 ← C74
- TURN-SIGNL-07 ← C76
- TURN-SIGNL-09 ← C22
- TURN-UT-01 ← C53
- TURN-UT-02 ← C54
- TURN-UT-03 ← C55
- TURN-UT-04 ← C56
- TURN-UT-05 ← C57
- TURN-UT-06 ← C58
- TURN-UT-07 ← C59
- TURN-UT-08 ← C60
- TURN-UT-09 ← C61
- TURN-UT-10 ← C62
- TURN-UT-11 ← C63
- TURN-UT-12 ← C64
- TURN-UT-13 ← C84
- TURN-YLD-01 ← C77, C92
- TURN-YLD-02 ← C89
- TURN-YLD-03 ← C88
- TURN-YLD-04 ← C94
- TURN-YLD-05 ← C91
- TURN-USER-01 ← C106
- TURN-USER-02 ← C107
- TURN-USER-03 ← C105
- TURN-BIKE-01 ← C19, C25
- TURN-BIKE-02 ← C20, C23
- TURN-BIKE-03 ← C24
- TURN-BIKE-04 ← C116
- TURN-BIKE-06 ← C117
- TURN-RAB-01 ← C103
- TURN-RAB-03 ← C100

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| DOUBLE YELLOW BARRIER | BARRIER |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
