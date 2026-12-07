# Semantic match: ca_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 55 covered, 5 partial, 4 missing |
| Extracted rules (87) | 60 match, 0 conflict, 0 duplicate, 16 out of scope, 11 extra |

## Partial gold rules (5)

- **PARK-GEN-03** (strength; strength): C5 says "SHOULD signal before moving"; gold says "MUST signal" when pulling next to or away from the curb.
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C5 (PARK-MAN-05): WHEN preparing to pull next to the curb OR preparing to pull away from the curb, the DRIVER SHOULD signal before moving, even when no other vehicles are visible.
- **PARK-PAR-06** (condition; conditions and exceptions): C22 applies "WHEN finished parking the vehicle" generally; gold applies when "finished the steps to PARALLEL PARK".
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C22 (PARK-PARA-07): WHEN finished parking the vehicle, the DRIVER MUST turn off the vehicle and set the parking brake.
- **PARK-HILL-06** (strength; strength): C30 says "MUST ... so the wheel gently touches the curb"; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C30 (PARK-HILL-04): WHEN parking facing uphill with a curb, the DRIVER MUST turn the front wheels left away from the curb and let the vehicle roll back a few inches so the wheel gently touches the curb.
- **PARK-CURB-06** (condition; conditions and exceptions): C37 covers only "at a blue curb"; gold adds "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C37 (PARK-CURB-06): WHEN at a blue curb, the DRIVER MUST NOT park, UNLESS the vehicle has a special placard or special license plate AND the DRIVER is a person with a disability or is transporting a person with a disability.
- **PARK-EMER-01** (exception; conditions and exceptions): C60 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C60 (PARK-STOP-01): WHEN needing to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers or use the turn signals if the vehicle does not have emergency flashers.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (16)

- C1 (PARK-MAN-01): WHEN parking, the DRIVER MUST steer hand over hand, starting with hands at 8 and 4 o’clock, reaching across to grasp the opposite side, releasing the other hand, then reaching across the arm still holding the wheel to grip the wheel and pull up. — hand positions on the steering wheel
- C2 (PARK-MAN-02): WHEN steering with one hand while turning and backing up to see behind the vehicle, the DRIVER MUST place that hand at 12 o’clock on the steering wheel. — hand position on the steering wheel
- C4 (PARK-MAN-04): WHEN signaling to slow down or stop with signal lights that do not function OR signaling to slow down or stop when bright sunlight makes the signal lights hard to see, the DRIVER MUST use a hand-and-arm signal. — hand-and-arm signals
- C24 (PARK-BACK-01): WHEN pulling up to the curb for the straight-line backing maneuver OR pulling away from the curb after that maneuver, the DRIVER MUST observe traffic, check each relevant BLIND SPOT, signal before moving and cancel the signal when finished. — straight-line backing exercise is out of scope per scope notes
- C25 (PARK-BACK-02): WHEN about to begin the straight-line backing maneuver at the curb, the DRIVER MUST look in the rearview mirror and over the shoulder for approaching vehicles and pedestrians. — straight-line backing exercise is out of scope per scope notes
- C26 (PARK-BACK-03): WHEN performing the handbook’s straight-line backing maneuver at the curb, the DRIVER MUST back in a straight line for 3 vehicle lengths within 3 feet of the curb, stay aware of what is behind the vehicle, and use a smooth, safe speed while adjusting the steering as needed. — straight-line backing exercise is out of scope per scope notes
- C68 (PARK-STOP-09): WHEN stopped by law enforcement, the DRIVER MUST remain inside the vehicle, UNLESS the officer directs the DRIVER to get out. — dealing with the officer during a stop is out of scope
- C69 (PARK-STOP-10): WHEN an officer directs the DRIVER to exit or stay inside the vehicle during a traffic stop, the DRIVER MUST follow that direction. — dealing with the officer during a stop is out of scope
- C70 (PARK-STOP-11): WHEN an emergency vehicle is using a siren and red lights, the DRIVER MUST yield by driving to the right edge of the road and stopping until the emergency vehicles have passed, UNLESS the DRIVER is in an intersection, in which case the DRIVER must continue through, move right as soon as it is safe and stop until the emergency vehicles have passed. — pulling over for emergency vehicles is out of scope
- C74 (PARK-STOP-15): WHEN following the patrol vehicle during a TRAFFIC BREAK, the DRIVER SHOULD activate the emergency flashers, gradually reduce speed to the officer’s speed, and keep a safe distance. — traffic break is out of scope
- C75 (PARK-STOP-16): WHEN slowing or stopping during a TRAFFIC BREAK, the DRIVER SHOULD NOT brake suddenly, UNLESS sudden braking is necessary to avoid a collision. — traffic break is out of scope
- C81 (PARK-STOP-22): WHEN driving and needing to make or return a cell phone call, the DRIVER of adult age MUST pull safely off the road before making or returning the call. — pulling off to use a phone is out of scope
- C82 (PARK-STOP-23): WHEN involved in a collision, the DRIVER MUST stop and not leave the scene. — crash duties are out of scope
- C83 (PARK-STOP-24): WHEN involved in a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic and then call 911. — crash duties are out of scope
- C86 (PARK-RAIL-01): WHEN the vehicle is stopped or stalled while blocking part of a train track AND a train is approaching AND warning lights are flashing, the DRIVER MUST exit immediately, run diagonally away from the tracks in the direction the train is coming from, and then call 911. — leaving a vehicle stalled on the tracks is out of scope
- C87 (PARK-RAIL-02): WHEN the vehicle is stopped or stalled while blocking part of a train track AND no approaching train is visible AND warning lights are not flashing, the DRIVER MUST exit, call the number on the crossing posts or nearby metal control box, give the crossing number if posted, report that a vehicle is on the tracks, and then call 911. — leaving a vehicle stalled on the tracks is out of scope

## Extra (no gold equivalent) (11)

- C3 (PARK-MAN-03): WHEN slowing down OR stopping, the DRIVER MUST signal.
- C6 (PARK-MAN-06): WHEN the signal is no longer needed, the DRIVER MUST turn it off.
- C7 (PARK-MAN-07): WHEN entering the road from a curb OR entering the road from a shoulder, the DRIVER SHOULD use the right lane.
- C8 (PARK-MAN-08): WHEN preparing to enter a bicycle lane to park where permitted OR preparing to enter a bicycle lane to enter or leave the road, the DRIVER MUST check each relevant BLIND SPOT before entering the bicycle lane.
- C9 (PARK-MAN-09): WHEN braking to make a routine full stop, the DRIVER MUST release the accelerator, let the vehicle slow, and press the brake lightly until fully stopped, allowing enough space and time.
- C10 (PARK-MAN-10): WHEN stopping at a LIMIT LINE, the DRIVER MUST NOT cross the LIMIT LINE while stopping.
- C11 (PARK-MAN-11): WHEN stopping behind another vehicle, the DRIVER MUST leave enough space to see its rear wheels.
- C12 (PARK-MAN-12): WHEN entering traffic from a full stop, the DRIVER MUST signal and leave a gap large enough to reach the speed of traffic, using half a block (about 150 feet) on city streets or a full block (about 300 feet) on a highway.
- C13 (PARK-MAN-13): WHEN entering traffic from a stopped or parked position, the DRIVER MUST proceed with caution and yield to traffic already occupying the lanes.
- C38 (PARK-LOC-01): WHEN parking is permitted AND driving in the bicycle lane is part of parking, the DRIVER MAY drive in the bicycle lane to park.
- C76 (PARK-STOP-17): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue to slow and pull off the road where and when it is safe.

## Covered gold rules (55)

- PARK-GEN-02 ← C39
- PARK-GEN-04 ← C14
- PARK-GEN-05 ← C15
- PARK-GEN-06 ← C14, C23
- PARK-GEN-07 ← C84
- PARK-GEN-08 ← C85
- PARK-PAR-01 ← C16
- PARK-PAR-02 ← C17
- PARK-PAR-03 ← C18
- PARK-PAR-04 ← C19
- PARK-PAR-05 ← C20
- PARK-PAR-07 ← C21
- PARK-HILL-01 ← C27
- PARK-HILL-02 ← C28, C27
- PARK-HILL-03 ← C29, C31
- PARK-HILL-04 ← C30
- PARK-HILL-05 ← C31
- PARK-CURB-01 ← C32
- PARK-CURB-02 ← C33
- PARK-CURB-03 ← C34
- PARK-CURB-04 ← C35
- PARK-CURB-05 ← C36
- PARK-CURB-07 ← C36
- PARK-PROH-01 ← C41
- PARK-PROH-02 ← C42
- PARK-PROH-03 ← C43
- PARK-PROH-04 ← C44
- PARK-PROH-05 ← C45
- PARK-PROH-06 ← C46
- PARK-PROH-07 ← C47
- PARK-PROH-08 ← C48
- PARK-PROH-09 ← C49
- PARK-PROH-10 ← C50
- PARK-PROH-11 ← C51
- PARK-PROH-12 ← C52
- PARK-PROH-13 ← C53
- PARK-NOSTP-01 ← C55
- PARK-NOSTP-02 ← C58, C59
- PARK-NOSTP-03 ← C57
- PARK-NOSTP-04 ← C56
- PARK-NOSTP-05 ← C40
- PARK-EMER-02 ← C61
- PARK-EMER-03 ← C62
- PARK-EMER-04 ← C63
- PARK-EMER-05 ← C77
- PARK-EMER-06 ← C54
- PARK-EMER-07 ← C65, C79
- PARK-EMER-08 ← C78
- PARK-EMER-09 ← C80
- PARK-EMER-10 ← C66, C67
- PARK-EMER-11 ← C72
- PARK-EMER-12 ← C64
- PARK-EMER-13 ← C73
- PARK-EMER-14 ← C71
- PARK-EMER-15 ← C78

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| LIMIT LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| HOV LANE | (no gold equivalent) |
| TRAFFIC BREAK | (no gold equivalent) |
