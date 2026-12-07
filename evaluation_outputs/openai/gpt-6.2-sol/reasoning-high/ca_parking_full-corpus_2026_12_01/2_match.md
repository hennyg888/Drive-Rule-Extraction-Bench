# Semantic match: ca_parking_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 55 covered, 6 partial, 3 missing |
| Extracted rules (113) | 60 match, 0 conflict, 0 duplicate, 42 out of scope, 11 extra |

## Partial gold rules (6)

- **PARK-GEN-01** (condition; conditions and exceptions): C35 applies only "WHEN entering a BIKE LANE for parking"; gold bans driving in any bicycle lane, with entering/leaving road and turning exceptions.
  - gold: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
  - C35 (PARK-LOC-01): WHEN entering a BIKE LANE for parking, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS parking is permitted there.
- **PARK-GEN-03** (strength; strength): C7 says "SHOULD signal"; gold says "MUST signal" when pulling next to or away from the curb.
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C7 (PARK-MAN-07): WHEN about to pull next to or away from the curb, the DRIVER SHOULD signal before moving even when no other vehicles are visible.
- **PARK-GEN-06** (condition; conditions and exceptions): C20 limits the door check to "after parking next to traffic"; gold applies whenever "the vehicle is parked".
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
  - C20 (PARK-MAN-20): WHEN about to open the door or get out after parking next to traffic, the DRIVER MUST check the relevant BLIND SPOT and look for passing vehicles, bicyclists, and motorcyclists before exiting when safe.
- **PARK-HILL-06** (strength; strength): C27 says "MUST ... so the wheel gently touches the curb"; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C27 (PARK-HILL-04): WHEN parking facing uphill beside a curb, the DRIVER MUST turn the front wheels away from the curb and let the vehicle roll back a few inches so the wheel gently touches the curb.
- **PARK-CURB-06** (condition; conditions and exceptions): C34 covers only "at a blue curb"; gold adds "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C34 (PARK-CURB-06): WHEN at a blue curb, the DRIVER MUST NOT park the vehicle, UNLESS the vehicle has a special disabled parking placard or license plate AND the driver is a person with a disability or is transporting a person with a disability.
- **PARK-EMER-01** (exception; conditions and exceptions): C53 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C53 (PARK-ROAD-01): WHEN a stop is needed because of vehicle trouble, the DRIVER MUST turn on the emergency flashers or use the turn signals if the vehicle has no emergency flashers.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-09: WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (42)

- C3 (PARK-MAN-03): WHEN steering while parking, the DRIVER MUST use hand-over-hand steering by starting at 8 and 4 o’clock, reaching across to grip the opposite side of the wheel, releasing the other hand, and reaching across the arm holding the wheel to grip it and pull up, UNLESS using one hand to see behind the vehicle while turning in reverse OR operating a control that requires taking one hand off the wheel. — hand positions on the steering wheel
- C4 (PARK-MAN-04): WHEN turning while backing up to park AND using one hand on the wheel to see behind the vehicle, the DRIVER MUST place that hand at the 12 o’clock position on the steering wheel. — hand position on the steering wheel
- C6 (PARK-MAN-06): WHEN slowing down or stopping with inoperative signal lights OR slowing down or stopping when bright sunlight makes the signal lights hard to see, the DRIVER MUST extend the left arm out and bend it downward at the elbow. — hand-and-arm signal
- C21 (PARK-MAN-21): WHEN pulling up to or away from the curb for a straight-line backing exercise, the DRIVER MUST check traffic and the relevant BLIND SPOT, signal before moving, and cancel the signal after the movement. — straight-line backing exercise, out of scope per notes
- C22 (PARK-MAN-22): WHEN performing the straight-line backing exercise along a curb, the DRIVER MUST back in a straight line for three vehicle lengths while remaining within three feet of the curb, watching behind the vehicle and steering as needed at a smooth, safe speed. — straight-line backing exercise, out of scope per notes
- C61 (PARK-ROAD-09): WHEN stopped by a law enforcement officer, the DRIVER MUST remain inside the vehicle, UNLESS the officer directs the driver to get out. — dealing with the officer during a stop
- C62 (PARK-ROAD-10): WHEN an emergency vehicle is using its siren and red lights, the DRIVER MUST drive to the right edge of the road and stop until the emergency vehicles have passed, UNLESS already in an intersection OR a law enforcement officer or firefighter directs otherwise. — pulling over for emergency vehicles
- C63 (PARK-ROAD-11): WHEN already in an intersection AND an emergency vehicle requiring the driver to yield is approaching, the DRIVER MUST continue through the intersection, drive to the right as soon as it is safe, and stop until the emergency vehicles have passed, UNLESS a law enforcement officer or firefighter directs otherwise. — pulling over for emergency vehicles
- C72 (PARK-ROAD-20): WHEN the driver must make or return a phone call, the DRIVER MUST pull safely off the road before making the call. — pulling off to use a phone
- C73 (PARK-ROAD-21): WHEN involved in a collision, the DRIVER MUST stop the vehicle and not leave the scene. — crash duties
- C74 (PARK-ROAD-22): WHEN involved in a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic before calling 911. — crash duties
- C75 (PARK-CTRL-01): WHEN approaching a YIELD LINE AND a stop is needed to yield, the DRIVER MUST stop at the YIELD LINE. — stop required by right of way
- C76 (PARK-CTRL-02): WHEN stopping before making a right or left turn at an intersection, the DRIVER MUST stop behind the LIMIT LINE, or before the CROSSWALK if there is no LIMIT LINE, or before the intersection if there is neither. — stop position required by traffic control
- C77 (PARK-CTRL-03): WHEN intending to turn right against a solid red signal AND no No Turn on Red sign prohibits it, the DRIVER MUST come to a complete stop at the LIMIT LINE or the applicable stopping point, yield to pedestrians, and turn only when it is safe. — stop required by signals
- C78 (PARK-CTRL-04): WHEN stopping at a LIMIT LINE, the DRIVER MUST NOT cross the LIMIT LINE while coming to a stop. — stop required by traffic control
- C81 (PARK-CTRL-07): WHEN a solid red traffic signal governs the driver’s movement, the DRIVER MUST come to a full stop. — stop required by signals
- C82 (PARK-CTRL-08): WHEN a red arrow governs the intended turn, the DRIVER MUST stop and remain stopped until a green traffic signal or green arrow permits the turn. — stop required by signals
- C83 (PARK-CTRL-09): WHEN a flashing red traffic signal governs the driver’s movement, the DRIVER MUST come to a full stop before proceeding. — stop required by signals
- C84 (PARK-CTRL-10): WHEN a solid yellow traffic signal governs the driver’s movement, the DRIVER MUST stop, UNLESS the driver cannot stop safely. — stop required by signals
- C85 (PARK-CTRL-11): WHEN a solid yellow arrow governs the intended turn, the DRIVER MUST stop, UNLESS the driver cannot stop safely OR is already in the intersection. — stop required by signals
- C86 (PARK-CTRL-12): WHEN a flashing yellow traffic signal governs the driver’s movement, the DRIVER MAY proceed without stopping while slowing down and remaining alert. — signal behaviour
- C87 (PARK-CTRL-13): WHEN the signal is green AND a vehicle, bicyclist, or pedestrian is still in the intersection, the DRIVER SHOULD stop for that road user. — stop required by right of way
- C88 (PARK-CTRL-14): WHEN the traffic light at an intersection is not working, the DRIVER MUST stop as if all approaches had stop signs. — stop required by signals
- C89 (PARK-CTRL-15): WHEN approaching a Stop sign, the DRIVER MUST make a full stop at the LIMIT LINE or before entering the CROSSWALK if there is no LIMIT LINE, or before the intersection if there is neither, and check traffic in all directions before proceeding. — stop required by traffic control
- C90 (PARK-CTRL-16): WHEN approaching a red Yield sign, the DRIVER MUST slow down and be prepared to stop as needed to let vehicles, bicyclists, and pedestrians pass before proceeding. — stop required by right of way
- C91 (PARK-CTRL-17): WHEN near a school AND children are in the CROSSWALK, the DRIVER MUST stop for the children. — stop required by right of way
- C93 (PARK-CTRL-19): WHEN a pedestrian is crossing the roadway with or without a CROSSWALK, the DRIVER MUST use caution, reduce speed, or stop to allow the pedestrian to finish crossing safely. — stop required by right of way
- C94 (PARK-CTRL-20): WHEN stopping to yield to pedestrians at a marked or unmarked CROSSWALK AND a LIMIT LINE precedes it, the DRIVER MUST stop at the LIMIT LINE and let the pedestrians cross. — stop required by right of way
- C95 (PARK-CTRL-21): WHEN approaching a CROSSWALK equipped with flashing warning lights, the DRIVER MUST look for pedestrians and be prepared to stop whether or not the lights are flashing. — stop required by right of way
- C97 (PARK-CTRL-23): WHEN animals or livestock are near the road, the DRIVER MUST slow down or stop, follow the directions of the person in charge of the animals, and proceed when it is safe. — stop required by right of way
- C98 (PARK-CTRL-24): WHEN approaching highway equipment in a work zone, the DRIVER MUST prepare to slow down or stop and obey any stopping instructions from signs or workers such as flaggers. — stop required by traffic control
- C99 (PARK-CTRL-25): WHEN a school safety patrol or crossing guard directs the driver to stop or remain stopped, the DRIVER MUST follow that direction. — stop required by traffic control
- C100 (PARK-CTRL-26): WHEN a school bus ahead is flashing yellow lights while preparing to stop, the DRIVER MUST slow down and prepare to stop. — stop required by right of way
- C101 (PARK-CTRL-27): WHEN approaching from either direction AND a school bus is flashing its red lights, the DRIVER MUST stop and remain stopped until the children have safely crossed and the red lights stop flashing, UNLESS the bus is on the other side of a divided highway OR the bus is on the other side of a multilane highway with at least two lanes in each direction. — stop required by right of way
- C102 (PARK-RAIL-01): WHEN a railroad crossing warning sign indicates a crossing ahead, the DRIVER MUST look, listen, slow down, and be prepared to stop and let any train pass. — railroad crossing stops
- C103 (PARK-RAIL-02): WHEN about to cross railroad tracks, the DRIVER of a bus, school bus, or vehicle displaying a hazardous-load placard MUST stop before crossing the tracks. — railroad crossing stops
- C104 (PARK-RAIL-03): WHEN red warning lights are flashing at a railroad crossing, the DRIVER MUST stop and wait until the red lights stop flashing even if the gate rises. — railroad crossing stops
- C105 (PARK-RAIL-04): WHEN a crossing device or a person warns that a train is coming, the DRIVER MUST stop at least 15 feet from the nearest track. — railroad crossing stops
- C106 (PARK-RAIL-05): WHEN a railroad crossing gate is lowering or lowered, the DRIVER MUST NOT go under or around the gate. — railroad crossing gates
- C107 (PARK-RAIL-06): WHEN at a railroad crossing, the DRIVER MUST stop, look in both directions, and listen before crossing, and wait if a train is approaching or a horn or bell is heard. — railroad crossing stops
- C110 (PARK-RAIL-09): WHEN the vehicle is stalled or stopped blocking any part of a track AND a train is approaching AND the warning lights are flashing, the DRIVER MUST exit immediately, run diagonally away from the tracks in the direction the train is coming from, and then call 911. — leaving a vehicle stalled on the tracks
- C111 (PARK-RAIL-10): WHEN the vehicle is stalled or stopped blocking any part of a track AND no approaching train is visible AND the warning lights are not flashing, the DRIVER MUST exit, call the number on the crossing post or nearby control box, report the vehicle on the tracks and give the crossing number if posted, and then call 911. — leaving a vehicle stalled on the tracks

## Extra (no gold equivalent) (11)

- C1 (PARK-MAN-01): WHEN performing a parallel parking maneuver, the DRIVER taking a behind-the-wheel drive test MUST NOT use an automated parallel parking system.
- C2 (PARK-MAN-02): WHEN parking during the test, the DRIVER taking a behind-the-wheel drive test MAY use a backup camera or blind spot monitor in addition to actual visual checks of the mirrors and each relevant BLIND SPOT.
- C5 (PARK-MAN-05): WHEN slowing down or stopping the vehicle, the DRIVER MUST signal with the vehicle’s signal lights or a hand-and-arm signal.
- C8 (PARK-MAN-08): WHEN the parking or curb maneuver is complete and the signal is no longer needed, the DRIVER MUST turn off the signal.
- C9 (PARK-MAN-09): WHEN entering the road from a curb or shoulder, the DRIVER MUST use the right lane.
- C10 (PARK-MAN-10): WHEN entering traffic from a full stop, the DRIVER MUST signal, yield to traffic already in the lanes, and leave enough space to get up to the speed of traffic.
- C11 (PARK-MAN-11): WHEN making a controlled stop, the DRIVER MUST allow enough space and time, release the accelerator, and press the brake lightly until the vehicle comes to a full stop.
- C12 (PARK-MAN-12): WHEN stopping behind another vehicle, the DRIVER MUST leave enough space to see its rear wheels.
- C36 (PARK-LOC-02): WHEN about to enter a BIKE LANE for permitted parking, the DRIVER MUST check the relevant BLIND SPOT before entering and merge only when it is safe.
- C64 (PARK-ROAD-12): WHEN mud or snow accumulates on the windshield, headlights, or taillights while driving, the DRIVER SHOULD stop as needed to clear it off.
- C68 (PARK-ROAD-16): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue slowing and pull off the road where and when it is safe.

## Covered gold rules (55)

- PARK-GEN-02 ← C37
- PARK-GEN-04 ← C15
- PARK-GEN-05 ← C23
- PARK-GEN-07 ← C112
- PARK-GEN-08 ← C113
- PARK-PAR-01 ← C13
- PARK-PAR-02 ← C14
- PARK-PAR-03 ← C15
- PARK-PAR-04 ← C16
- PARK-PAR-05 ← C17, C18
- PARK-PAR-06 ← C19
- PARK-PAR-07 ← C18
- PARK-HILL-01 ← C24
- PARK-HILL-02 ← C25
- PARK-HILL-03 ← C26, C28
- PARK-HILL-04 ← C27
- PARK-HILL-05 ← C28
- PARK-CURB-01 ← C29
- PARK-CURB-02 ← C30
- PARK-CURB-03 ← C31
- PARK-CURB-04 ← C32
- PARK-CURB-05 ← C33
- PARK-CURB-07 ← C33
- PARK-PROH-01 ← C38
- PARK-PROH-02 ← C39
- PARK-PROH-03 ← C40
- PARK-PROH-04 ← C41
- PARK-PROH-05 ← C42
- PARK-PROH-06 ← C43
- PARK-PROH-07 ← C44
- PARK-PROH-08 ← C45
- PARK-PROH-09 ← C46
- PARK-PROH-10 ← C47
- PARK-PROH-11 ← C48
- PARK-PROH-12 ← C49
- PARK-PROH-13 ← C50, C51
- PARK-PROH-14 ← C52
- PARK-NOSTP-01 ← C80
- PARK-NOSTP-02 ← C108, C109
- PARK-NOSTP-03 ← C96
- PARK-NOSTP-04 ← C92
- PARK-NOSTP-05 ← C79
- PARK-EMER-02 ← C54
- PARK-EMER-03 ← C54
- PARK-EMER-04 ← C55
- PARK-EMER-05 ← C69
- PARK-EMER-06 ← C57
- PARK-EMER-07 ← C58, C71
- PARK-EMER-08 ← C70
- PARK-EMER-10 ← C59, C60
- PARK-EMER-11 ← C66
- PARK-EMER-12 ← C56
- PARK-EMER-13 ← C67
- PARK-EMER-14 ← C65
- PARK-EMER-15 ← C70

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BLIND SPOT | (no gold equivalent) |
| PARALLEL PARK | PARALLEL PARK |
| LIMIT LINE | (no gold equivalent) |
| YIELD LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| DOUBLE PARK | (no gold equivalent) |
| BIKE LANE | (no gold equivalent) |
