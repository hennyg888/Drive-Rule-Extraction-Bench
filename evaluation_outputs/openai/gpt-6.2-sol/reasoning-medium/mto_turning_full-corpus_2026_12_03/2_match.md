# Semantic match: mto_turning_full-corpus_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 70 covered, 17 partial, 11 missing |
| Extracted rules (100) | 68 match, 0 conflict, 0 duplicate, 21 out of scope, 11 extra |

## Partial gold rules (17)

- **TURN-GEN-10** (actor; scope): C86 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.
  - C86 (TURN-TEST-03): WHEN approaching a turn, the DRIVER taking the Level Two road test MUST reduce speed steadily and, when following another vehicle, keep at least a two- to three-second gap while slowing.
- **TURN-GEN-11** (actor; scope): C89 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.
  - C89 (TURN-TEST-06): WHEN a stop is needed before completing a turn, the DRIVER taking the Level Two road test MUST stop completely without rolling forward or backward, then move forward to check the way or start the turn only when traffic conditions allow.
- **TURN-GEN-12** (actor; scope): C90 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN stopped past the STOP LINE while waiting to turn, the DRIVER MUST NOT back up.
  - C90 (TURN-TEST-07): WHEN stopped for a turn after passing the STOP LINE, the DRIVER taking the Level Two road test MUST NOT back up.
- **TURN-GEN-13** (actor; scope): C91 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
  - C91 (TURN-TEST-08): WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER taking the Level Two road test MUST leave enough space to pull out and pass without backing up.
- **TURN-GEN-15** (actor; scope): C94 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear, the DRIVER MUST keep checking traffic all around.
  - C94 (TURN-TEST-11): WHEN waiting for or about to make a turn at an intersection, the DRIVER taking the Level Two road test MUST keep checking surrounding traffic while stopped, look left, ahead and right just before entering, try to make eye contact with nearby drivers or pedestrians if right-of-way is in doubt, and check the relevant BLIND SPOT if another vehicle could overtake during the turn.
- **TURN-GEN-16** (actor; scope): "look left, ahead and right" is in C94, limited to "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN just before entering an intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths or trails, to check that the way is clear.
  - C94 (TURN-TEST-11): WHEN waiting for or about to make a turn at an intersection, the DRIVER taking the Level Two road test MUST keep checking surrounding traffic while stopped, look left, ahead and right just before entering, try to make eye contact with nearby drivers or pedestrians if right-of-way is in doubt, and check the relevant BLIND SPOT if another vehicle could overtake during the turn.
  - C10 (TURN-YLD-01): WHEN approaching or making a turn at an intersection, the DRIVER MUST scan the roadway, sidewalks and paths for pedestrians and cyclists, including at signal-controlled crossings.
- **TURN-GEN-19** (actor; scope): C97 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
  - C97 (TURN-TEST-14): WHEN it is safe to start the turn, the DRIVER taking the Level Two road test MUST move ahead within four to five seconds, turn at a steady speed slow enough to maintain full control without slowing other traffic, and increase speed as the turn is completed.
- **TURN-GEN-20** (actor; scope): C97 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN making a left or right turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed.
  - C97 (TURN-TEST-14): WHEN it is safe to start the turn, the DRIVER taking the Level Two road test MUST move ahead within four to five seconds, turn at a steady speed slow enough to maintain full control without slowing other traffic, and increase speed as the turn is completed.
- **TURN-GEN-21** (actor; scope): C98 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C98 (TURN-TEST-15): WHEN making a turn onto an intersecting road, the DRIVER taking the Level Two road test MUST turn into the corresponding destination lane without going over lane markings or curbs, UNLESS turning right and the destination right lane is unusable, in which case turn directly into the next available lane.
- **TURN-GEN-22** (actor; scope): C100 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.
  - C100 (TURN-TEST-17): WHEN returning to normal traffic speed after a turn, the DRIVER taking the Level Two road test MUST check the mirrors and accelerate smoothly to blend with traffic, accelerating moderately in light traffic or more quickly if needed in heavier traffic and shifting gears as speed increases in a manual-transmission vehicle.
- **TURN-GEN-23** (actor; scope): C100 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.
  - C100 (TURN-TEST-17): WHEN returning to normal traffic speed after a turn, the DRIVER taking the Level Two road test MUST check the mirrors and accelerate smoothly to blend with traffic, accelerating moderately in light traffic or more quickly if needed in heavier traffic and shifting gears as speed increases in a manual-transmission vehicle.
- **TURN-RT-04** (condition; conditions and exceptions): C11 applies only "preparing to turn right at an intersection" and to CYCLISTS; gold applies to any right turn and smaller vehicles.
  - gold: WHEN turning right, the DRIVER MUST check the mirrors and the right rear BLIND SPOT for CYCLISTS and other smaller vehicles, including CYCLISTS approaching from behind in a BIKE LANE, on a sidewalk or on a trail, so as not to cut them off.
  - C11 (TURN-YLD-02): WHEN preparing to turn right at an intersection, the DRIVER MUST signal and check the mirrors and right BLIND SPOT so as not to cut off a CYCLIST.
- **TURN-RT-07** (actor; scope): The blocked-lane exception is only in C98, for "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C19 (TURN-PATH-01): WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, using the right-hand lanes where marked and keeping as far right as possible on an unmarked approach, UNLESS signs or pavement markings direct a different path.
  - C98 (TURN-TEST-15): WHEN making a turn onto an intersecting road, the DRIVER taking the Level Two road test MUST turn into the corresponding destination lane without going over lane markings or curbs, UNLESS turning right and the destination right lane is unusable, in which case turn directly into the next available lane.
- **TURN-RT-11** (actor; scope): C92 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
  - C92 (TURN-TEST-09): WHEN waiting to turn right AND there is a risk of being pushed into pedestrians crossing the intersection, the DRIVER taking the Level Two road test MUST keep the front wheels straight.
- **TURN-RT-12** (actor; scope): C93 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
  - C93 (TURN-TEST-10): WHEN positioning for a right turn at a large intersection with curved sidewalks, the DRIVER taking the Level Two road test MUST angle the vehicle to follow the curb so another vehicle cannot fit between it and the curb.
- **TURN-RT-14** (actor; scope): C98 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
  - C98 (TURN-TEST-15): WHEN making a turn onto an intersecting road, the DRIVER taking the Level Two road test MUST turn into the corresponding destination lane without going over lane markings or curbs, UNLESS turning right and the destination right lane is unusable, in which case turn directly into the next available lane.
- **TURN-LT-14** (actor; scope): C99 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
  - C99 (TURN-TEST-16): WHEN completing a left turn onto a multi-lane road, the DRIVER taking the Level Two road test MUST return to normal traffic speed and move into the curb lane when it is safe.

## Conflicting extracted rules (0)


## Missing gold rules (11)

- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-07: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
- TURN-GEN-08: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
- TURN-GEN-09: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-GEN-25: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

## Duplicates (0)

None.

## Out of scope (21)

- C2 (TURN-GEN-02): WHEN preparing to turn left AND the turn signal is not working, the DRIVER MUST signal by extending the left arm straight out. — hand-and-arm signal
- C3 (TURN-GEN-03): WHEN preparing to turn right AND the turn signal is not working, the DRIVER MUST signal by extending the left arm outward and bending it upward at a right angle. — hand-and-arm signal
- C6 (TURN-GEN-06): WHEN making a sharp turn, the DRIVER MUST turn the wheel with one hand, cross the other hand over, grip the opposite side and continue turning. — hand position on the steering wheel
- C7 (TURN-GEN-07): WHEN steering through a turn, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of the hand. — hand technique on the steering wheel
- C8 (TURN-GEN-08): WHEN completing a turn, the DRIVER MUST gradually increase speed and let the steering wheel slip or gently feed it through the hands to return it to the straight-ahead position. — hand technique for returning the steering wheel
- C9 (TURN-GEN-09): WHEN approaching an intersection on a main road AND traffic blocks the intersection, the DRIVER MUST stop before entering and wait for the traffic ahead to move on, UNLESS turning left or right. — turning exception to blocked-intersection rule is out of scope
- C64 (TURN-SHAR-02): WHEN watching for a CYCLIST's signals, the DRIVER MUST watch for an extended right arm as a possible right-turn signal. — recognising cyclists' hand signals is out of scope
- C68 (TURN-SHAR-06): WHEN preparing to turn left, the DRIVER of a snowmobile MUST extend the left arm straight out and point in the turn direction well before turning so others can see the signal. — snowmobile hand signal
- C69 (TURN-SHAR-07): WHEN preparing to turn right, the DRIVER of a snowmobile MUST raise the left arm to shoulder height with the elbow bent and forearm up well before turning so others can see the signal. — snowmobile hand signal
- C71 (TURN-RNDA-02): WHEN approaching the yield line of a ROUNDABOUT to turn, the DRIVER MUST slow down, stay in the selected lane and watch for pedestrians. — entering a roundabout is out of scope
- C72 (TURN-RNDA-03): WHEN entering a ROUNDABOUT to turn, the DRIVER MUST check circulating and waiting traffic including cyclists, pay special attention to traffic from the left, yield to circulating traffic and adjust speed or stop at the yield sign as necessary until an adequate gap is available. — entering a roundabout is out of scope
- C73 (TURN-RNDA-04): WHEN entering a ROUNDABOUT to turn, the DRIVER MUST NOT enter directly beside a vehicle already circulating. — entering a roundabout is out of scope
- C74 (TURN-RNDA-05): WHEN circulating in a ROUNDABOUT to reach a turn exit, the DRIVER MUST keep to the right of the central island, travel counter-clockwise and stay in the selected lane. — circulating in a roundabout is out of scope
- C75 (TURN-RNDA-06): WHEN circulating in a ROUNDABOUT to reach a turn exit, the DRIVER MUST NOT stop, UNLESS stopping is necessary to avoid a collision. — circulating in a roundabout is out of scope
- C76 (TURN-RNDA-07): WHEN in the inside lane of a ROUNDABOUT AND the intended exit has been missed, the DRIVER MUST continue around the ROUNDABOUT until reaching that exit again. — circulating in a roundabout is out of scope
- C80 (TURN-RNDA-11): WHEN already in a ROUNDABOUT AND an emergency vehicle approaches, the DRIVER MUST leave at the intended exit and proceed beyond the traffic island before pulling over. — pulling over for emergency vehicle in a roundabout is out of scope
- C81 (TURN-RNDA-12): WHEN approaching a ROUNDABOUT to turn AND an emergency vehicle approaches before entry, the DRIVER MUST pull over to the right if possible and wait until the emergency vehicle has passed before entering. — pulling over for emergency vehicle at a roundabout is out of scope
- C87 (TURN-TEST-04): WHEN slowing on the approach to a turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MAY downshift into a lower gear. — manual gear shifting
- C88 (TURN-TEST-05): WHEN slowing on the approach to a turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MUST NOT coast with a foot on the clutch pedal. — manual clutch use
- C95 (TURN-TEST-12): WHEN making a turn, the DRIVER taking the Level Two road test MUST use both hands on the steering wheel throughout the turn, UNLESS a disability prevents use of both hands. — hand position on the steering wheel
- C96 (TURN-TEST-13): WHEN making a turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after starting to move and before the vehicle is well into the turn, or the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting

## Extra (no gold equivalent) (11)

- C34 (TURN-CTRL-02): WHEN approaching a turn at an intersection AND facing a yield sign, the DRIVER MUST slow down or stop if necessary, yield to traffic in the intersection or close to it on the intersecting road, and turn only when the way is clear.
- C35 (TURN-CTRL-03): WHEN preparing to turn at an intersection without signs or signals AND another vehicle from a different road arrives first or arrives at the same time from the right, the DRIVER MUST yield to the other vehicle before turning.
- C36 (TURN-CTRL-04): WHEN preparing to turn at an all-way stop AND another vehicle stops first or stops at the same time on the right, the DRIVER MUST yield to the other vehicle before turning.
- C42 (TURN-CTRL-10): WHEN turning onto a one-way road, the DRIVER MUST NOT enter against the direction indicated by the one-way sign.
- C44 (TURN-CTRL-12): WHEN approaching an intersection to turn AND the governing circular light turns yellow, the DRIVER MUST stop if able to do so safely and otherwise proceed with caution.
- C51 (TURN-CTRL-19): WHEN preparing to turn AND a transit priority signal displays a white vertical bar for a public transit vehicle, the DRIVER MUST yield to the public transit vehicle.
- C55 (TURN-CTRL-23): WHEN approaching a turn at an intersection AND facing a flashing red traffic light or a flashing red beacon above the intersection or stop sign, the DRIVER MUST come to a complete stop and turn only when it is safe.
- C56 (TURN-CTRL-24): WHEN approaching an intersection to turn AND facing a flashing yellow light or beacon above the intersection, the DRIVER SHOULD drive with caution on the approach and through the turn.
- C57 (TURN-CTRL-25): WHEN approaching an intersection to turn AND the traffic lights are not operating because of a power loss, the DRIVER MUST treat the intersection as an all-way stop, yield to vehicles already in it and to vehicles entering from the right, and proceed cautiously.
- C79 (TURN-RNDA-10): WHEN alongside a large vehicle approaching or turning within a ROUNDABOUT, the DRIVER MUST allow extra room for the large vehicle to swing wide.
- C85 (TURN-TEST-02): WHEN approaching a turn at an intersection, the DRIVER taking the Level Two road test MUST signal before slowing for the turn, UNLESS vehicles are waiting to enter from intervening side roads or driveways, in which case signal after passing those entrances.

## Covered gold rules (70)

- TURN-GEN-01 ← C4
- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C4
- TURN-GEN-05 ← C5
- TURN-GEN-06 ← C5
- TURN-GEN-14 ← C33
- TURN-GEN-17 ← C4, C94
- TURN-GEN-24 ← C67
- TURN-GEN-26 ← C17
- TURN-RT-01 ← C19
- TURN-RT-02 ← C19, C84
- TURN-RT-03 ← C20
- TURN-RT-05 ← C18
- TURN-RT-06 ← C16
- TURN-RT-08 ← C13
- TURN-RT-09 ← C37
- TURN-RT-10 ← C37
- TURN-RT-13 ← C65
- TURN-LT-01 ← C21
- TURN-LT-02 ← C21, C22, C84
- TURN-LT-03 ← C15
- TURN-LT-04 ← C12
- TURN-LT-05 ← C23
- TURN-LT-06 ← C24
- TURN-LT-07 ← C25
- TURN-LT-08 ← C25
- TURN-LT-09 ← C14
- TURN-LT-10 ← C26
- TURN-LT-11 ← C27
- TURN-LT-12 ← C28
- TURN-LT-13 ← C29
- TURN-LT-15 ← C38
- TURN-LT-16 ← C38
- TURN-LT-17 ← C66
- TURN-LT-18 ← C63
- TURN-LTL-01 ← C30
- TURN-LTL-02 ← C31
- TURN-LTL-03 ← C31
- TURN-LTL-04 ← C31
- TURN-LTL-05 ← C32
- TURN-SIG-01 ← C43
- TURN-SIG-02 ← C43
- TURN-SIG-03 ← C45
- TURN-SIG-04 ← C46
- TURN-SIG-05 ← C47
- TURN-SIG-06 ← C48
- TURN-SIG-07 ← C49
- TURN-SIG-08 ← C50
- TURN-SIG-09 ← C52
- TURN-SIG-10 ← C53
- TURN-SIG-11 ← C54
- TURN-SIG-12 ← C48
- TURN-SIGN-01 ← C39
- TURN-SIGN-02 ← C39
- TURN-SIGN-03 ← C40
- TURN-SIGN-04 ← C41
- TURN-RBT-01 ← C70
- TURN-RBT-02 ← C70
- TURN-RBT-03 ← C77
- TURN-RBT-04 ← C77, C78
- TURN-USER-01 ← C10
- TURN-UT-01 ← C58
- TURN-UT-02 ← C59
- TURN-UT-03 ← C59
- TURN-UT-04 ← C61
- TURN-UT-05 ← C60
- TURN-UT-06 ← C62
- TURN-UT-07 ← C62
- TURN-TOW-01 ← C82
- TURN-TOW-02 ← C83

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| BIKE LANE | BIKE LANE |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
