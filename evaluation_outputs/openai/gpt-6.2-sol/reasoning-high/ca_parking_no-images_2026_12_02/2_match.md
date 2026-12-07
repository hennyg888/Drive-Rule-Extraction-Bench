# Semantic match: ca_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 56 covered, 4 partial, 4 missing |
| Extracted rules (83) | 63 match, 0 conflict, 0 duplicate, 15 out of scope, 5 extra |

## Partial gold rules (4)

- **PARK-GEN-01** (condition; conditions and exceptions): C35 applies only "for the purpose of parking"; gold bans any bike-lane driving except parking, entering/leaving road, or turning within 200 feet.
  - gold: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
  - C35 (PARK-LOC-01): WHEN driving into or along a BICYCLE LANE for the purpose of parking, the DRIVER MUST NOT drive in the BICYCLE LANE, UNLESS parking is permitted there.
- **PARK-GEN-03** (strength; strength): C6 says "SHOULD signal" for curb moves; gold says "MUST signal".
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C6 (PARK-PROC-06): WHEN preparing to pull next to the curb or away from it, the DRIVER SHOULD signal before moving toward or away from the curb, even when no other vehicles are visible.
- **PARK-CURB-06** (condition; conditions and exceptions): C34 covers only "a blue-painted curb"; gold adds "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C34 (PARK-CURB-06): WHEN at a blue-painted curb, the DRIVER MUST NOT park the vehicle, UNLESS the driver is a person with a disability or is transporting a person with a disability AND the vehicle has a disabled-parking placard or license plate.
- **PARK-EMER-01** (exception; conditions and exceptions): C57 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C57 (PARK-PULL-01): WHEN a stop is needed because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or use the turn signals if the vehicle has no emergency flashers.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-09: WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (15)

- C2 (PARK-PROC-02): WHEN steering to park, the DRIVER MUST use hand-over-hand steering by starting with the hands at 8 and 4 o’clock, reaching across to grasp the opposite side of the wheel, releasing the other hand, and bringing that hand across the arm still holding the wheel to grip and pull up. — hand positions on the steering wheel
- C3 (PARK-PROC-03): WHEN steering with one hand while turning and backing up to see behind the vehicle during a parking maneuver, the DRIVER MUST place the steering hand at the 12 o’clock position on the wheel. — hand position on the steering wheel
- C5 (PARK-PROC-05): WHEN slowing down or stopping to park with signal lights that are not functioning or are hard to see in bright sunlight, the DRIVER MUST use a hand-and-arm signal. — hand-and-arm signals are human-only
- C20 (PARK-BACK-01): WHEN pulling up to the curb for the straight-line backing procedure, the DRIVER MUST observe traffic, check the appropriate blind spots, activate the turn signal before pulling up, and cancel it once the curb movement is complete. — straight-line backing exercise is out of scope
- C21 (PARK-BACK-02): WHEN about to begin straight-line backing next to the curb, the DRIVER MUST look in the rearview mirror and over the shoulder for approaching vehicles and pedestrians. — straight-line backing exercise is out of scope
- C22 (PARK-BACK-03): WHEN performing the straight-line backing procedure next to the curb, the DRIVER MUST back in a straight line for three vehicle lengths while staying within 3 feet of the curb, stay aware of what is behind the vehicle, and back at a smooth, safe speed while adjusting the steering as needed. — straight-line backing exercise is out of scope
- C23 (PARK-BACK-04): WHEN pulling away from the curb after the straight-line backing procedure, the DRIVER MUST observe traffic, check the appropriate blind spots, signal before pulling away, and cancel the signal once the movement is complete. — straight-line backing exercise is out of scope
- C66 (PARK-PULL-10): WHEN the vehicle is stopped in a law enforcement stop, the DRIVER MUST remain inside the vehicle, UNLESS the officer directs the driver to get out. — dealing with the officer during a stop is out of scope
- C67 (PARK-PULL-11): WHEN an emergency vehicle using a siren and red lights is approaching, the DRIVER MUST drive to the right edge of the road and stop until the emergency vehicles have passed, UNLESS the driver is already in an intersection. — pulling over for emergency vehicles is out of scope
- C68 (PARK-PULL-12): WHEN already in an intersection on seeing an emergency vehicle using a siren and red lights, the DRIVER MUST continue through the intersection, drive to the right as soon as it is safe, and stop until the emergency vehicles have passed. — pulling over for emergency vehicles is out of scope
- C77 (PARK-PULL-21): WHEN the vehicle has stalled or stopped while blocking part of a train track AND a train is approaching AND warning lights are flashing, the DRIVER MUST exit immediately, run diagonally away from the tracks in the direction the train is coming from, and then call 911. — leaving a vehicle stalled on tracks is out of scope
- C78 (PARK-PULL-22): WHEN the vehicle has stalled or stopped while blocking part of a train track AND no approaching train is visible AND the warning lights are not flashing, the DRIVER MUST exit the vehicle, call the number on the crossing posts or control box to report the vehicle on the tracks, provide the crossing number if posted, and then call 911. — leaving a vehicle stalled on tracks is out of scope
- C79 (PARK-PULL-23): WHEN a call must be made or returned during a trip, the DRIVER MUST pull safely off the road before making or returning the call. — pulling off to use a phone is out of scope
- C80 (PARK-PULL-24): WHEN involved in a collision, the DRIVER MUST stop and not leave the scene. — crash duties are out of scope
- C81 (PARK-PULL-25): WHEN involved in a collision AND nobody is hurt, the DRIVER MUST move the vehicle out of traffic and then call 911. — crash duties are out of scope

## Extra (no gold equivalent) (5)

- C1 (PARK-PROC-01): WHEN performing PARALLEL PARKING during a behind-the-wheel drive test, the DRIVER MUST NOT use automated parallel parking.
- C4 (PARK-PROC-04): WHEN slowing down or stopping to park, the DRIVER MUST signal with the vehicle’s signal lights or a hand-and-arm signal, UNLESS the signal lights are not functioning OR bright sunlight makes them hard to see.
- C7 (PARK-PROC-07): WHEN the signal for a parking or curb maneuver is no longer needed, the DRIVER MUST turn off the signal.
- C8 (PARK-PROC-08): WHEN entering the road from a curb or shoulder, the DRIVER SHOULD use the right lane.
- C72 (PARK-PULL-16): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue slowing down and pull off the road where and when it is safe.

## Covered gold rules (56)

- PARK-GEN-02 ← C36
- PARK-GEN-04 ← C18
- PARK-GEN-05 ← C19
- PARK-GEN-06 ← C17, C18
- PARK-GEN-07 ← C82
- PARK-GEN-08 ← C83
- PARK-PAR-01 ← C9, C10
- PARK-PAR-02 ← C11
- PARK-PAR-03 ← C12
- PARK-PAR-04 ← C13
- PARK-PAR-05 ← C14
- PARK-PAR-06 ← C16
- PARK-PAR-07 ← C15
- PARK-HILL-01 ← C24
- PARK-HILL-02 ← C25
- PARK-HILL-03 ← C26, C28
- PARK-HILL-04 ← C27
- PARK-HILL-05 ← C28
- PARK-HILL-06 ← C27
- PARK-CURB-01 ← C29
- PARK-CURB-02 ← C30
- PARK-CURB-03 ← C31
- PARK-CURB-04 ← C32
- PARK-CURB-05 ← C33
- PARK-CURB-07 ← C33
- PARK-PROH-01 ← C37
- PARK-PROH-02 ← C38
- PARK-PROH-03 ← C39
- PARK-PROH-04 ← C40
- PARK-PROH-05 ← C41
- PARK-PROH-06 ← C42
- PARK-PROH-07 ← C43
- PARK-PROH-08 ← C44
- PARK-PROH-09 ← C45
- PARK-PROH-10 ← C46
- PARK-PROH-11 ← C47
- PARK-PROH-12 ← C48
- PARK-PROH-13 ← C49, C50
- PARK-NOSTP-01 ← C52
- PARK-NOSTP-02 ← C55, C56
- PARK-NOSTP-03 ← C54
- PARK-NOSTP-04 ← C53
- PARK-NOSTP-05 ← C51
- PARK-EMER-02 ← C58
- PARK-EMER-03 ← C59
- PARK-EMER-04 ← C60
- PARK-EMER-05 ← C73
- PARK-EMER-06 ← C62
- PARK-EMER-07 ← C63, C76
- PARK-EMER-08 ← C74
- PARK-EMER-10 ← C64, C65
- PARK-EMER-11 ← C70
- PARK-EMER-12 ← C61
- PARK-EMER-13 ← C71
- PARK-EMER-14 ← C69
- PARK-EMER-15 ← C75

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| BICYCLE LANE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
