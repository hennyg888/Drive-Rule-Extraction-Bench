# Semantic match: ca_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 57 covered, 4 partial, 3 missing |
| Extracted rules (127) | 61 match, 0 conflict, 0 duplicate, 51 out of scope, 15 extra |

## Partial gold rules (4)

- **PARK-GEN-01** (exception; conditions and exceptions): C31 only limits driving to "the purpose of parking"; gold also excepts "entering or leaving the road" and "turning within 200 feet".
  - gold: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
  - C31 (PARK-ZONE-01): WHEN parking in a BICYCLE LANE is permitted, the DRIVER MAY ONLY drive in that lane for the purpose of parking.
- **PARK-GEN-06** (condition; conditions and exceptions): C22's check for "passing vehicles, bicycles" and "exit only when safe" applies only "after PARALLEL PARKING"; gold applies after any parking.
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
  - C13 (PARK-MAN-13): WHEN about to back up OR about to begin PARALLEL PARKING OR about to leave a parking space OR about to pull out from the curb OR about to open a vehicle door, the DRIVER MUST check each BLIND SPOT by looking over the right and left shoulders through the side windows, turning only the head and not the whole body or steering wheel.
  - C12 (PARK-MAN-12): WHEN about to open a vehicle door next to traffic, the DRIVER MUST check for motorcyclists.
  - C22 (PARK-PAR-08): WHEN about to exit after PARALLEL PARKING, the DRIVER MUST look carefully for passing vehicles, bicycles and motorcycles and exit only when safe.
- **PARK-CURB-06** (condition; conditions and exceptions): C39 restricts only "a blue curb"; gold also covers "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C39 (PARK-ZONE-09): WHEN the vehicle has a special disabled parking placard or special license plate AND the DRIVER is disabled or is driving a disabled person, the DRIVER MAY ONLY park at a blue curb.
- **PARK-EMER-01** (exception; conditions and exceptions): C96 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C96 (PARK-EMER-02): WHEN needing to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or use turn signals if the vehicle has no emergency flashers.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (51)

- C2 (PARK-MAN-02): WHEN steering to park, the DRIVER MUST use hand-over-hand steering, starting at 8 and 4 o’clock, reaching across to grasp the opposite side, releasing the other hand, then reaching across the arm still holding the wheel to grip and pull up. — hand positions on the steering wheel
- C3 (PARK-MAN-03): WHEN turning to see behind while backing up with one hand on the wheel, the DRIVER MUST place that hand at 12 o’clock on the steering wheel. — hand position on the steering wheel
- C5 (PARK-MAN-05): WHEN signaling slowing or stopping, the DRIVER MAY use vehicle signal lights or a hand-and-arm signal, UNLESS the signal lights are not functioning OR bright sunlight makes them hard to see. — about hand-and-arm signals
- C6 (PARK-MAN-06): WHEN signaling a stop with signal lights that are not functioning OR signaling a stop in bright sunlight that makes the signal lights hard to see, the DRIVER MUST use the hand-and-arm signal for slowing or stopping. — hand-and-arm signal
- C23 (PARK-BACK-01): WHEN setting up to back in a straight line along a curb, the DRIVER MUST observe traffic and check each appropriate BLIND SPOT, then look in the rearview mirror and over the shoulder for approaching vehicles and pedestrians before backing. — straight-line backing exercise is out of scope
- C24 (PARK-BACK-02): WHEN performing the straight-line backing maneuver along a curb, the DRIVER MUST back straight for three vehicle lengths within three feet of the curb, stay aware of what is behind, use a smooth, safe speed and adjust the wheel when needed. — straight-line backing exercise is out of scope
- C25 (PARK-BACK-03): WHEN pulling away from the curb after straight-line backing, the DRIVER MUST observe traffic, check each appropriate BLIND SPOT and signal the departure. — straight-line backing exercise is out of scope
- C54 (PARK-CTRL-01): WHEN a stop is needed at a YIELD LINE, the DRIVER MUST use the YIELD LINE as the stopping location. — stop required by traffic control markings
- C55 (PARK-CTRL-02): WHEN making a stop for a right or left turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE if present, otherwise before entering the CROSSWALK, or before entering the INTERSECTION if neither is present. — stop required by traffic control at intersections
- C56 (PARK-CTRL-03): WHEN a solid red traffic light controls the intended movement, the DRIVER MUST come to a complete stop. — stop required by traffic signals
- C57 (PARK-CTRL-04): WHEN facing a solid red light AND completely stopped at the LIMIT LINE or applicable stopping position AND pedestrians have been yielded to AND it is safe to turn, the DRIVER MAY turn right, UNLESS a No Turn on Red sign is posted. — turning on red is traffic control
- C58 (PARK-CTRL-05): WHEN a red arrow controls the intended turn, the DRIVER MUST stop without turning and remain stopped until a green traffic light or green arrow appears. — stop required by traffic signals
- C59 (PARK-CTRL-06): WHEN turning from a DEDICATED RIGHT TURN LANE AND pedestrians in the CROSSWALK have been yielded to, the DRIVER MAY turn without stopping even if the signal for vehicles going straight is red, UNLESS a traffic light or sign on the right curb of the turn lane requires a stop. — turning at signals is traffic control
- C62 (PARK-CTRL-09): WHEN facing a flashing red traffic light, the DRIVER MUST stop before proceeding and proceed only when safe. — stop required by traffic signals
- C63 (PARK-CTRL-10): WHEN facing a solid yellow traffic light, the DRIVER MUST stop if able to do so safely, otherwise cross the INTERSECTION cautiously. — stop required by traffic signals
- C64 (PARK-CTRL-11): WHEN a yellow arrow is displayed AND stopping safely is not possible or the vehicle is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn. — traffic signal behaviour
- C65 (PARK-CTRL-12): WHEN facing a flashing yellow traffic light, the DRIVER MAY proceed without stopping after slowing down and while remaining alert. — traffic signal behaviour
- C66 (PARK-CTRL-13): WHEN facing a solid green light AND a vehicle, CYCLIST or PEDESTRIAN is in the INTERSECTION, the DRIVER SHOULD stop for that road user. — right-of-way stop at signals
- C67 (PARK-CTRL-14): WHEN the traffic light at an INTERSECTION is not working, the DRIVER MUST stop as at stop signs in all directions and then proceed cautiously when safe. — stop required by traffic signals
- C68 (PARK-CTRL-15): WHEN approaching a stop sign, the DRIVER MUST make a full stop at the LIMIT LINE if present, otherwise before entering the CROSSWALK, or before entering the INTERSECTION if neither is present, and check traffic in all directions before proceeding. — stop required by stop signs
- C69 (PARK-CTRL-16): WHEN approaching a red yield sign, the DRIVER MUST slow down and be ready to stop to let any vehicle, CYCLIST or PEDESTRIAN pass before proceeding. — yield sign is traffic control
- C70 (PARK-CTRL-17): WHEN about to enter an INTERSECTION, the DRIVER MUST look left, right and ahead for vehicles, bicyclists and pedestrians and be prepared to slow down and stop if necessary. — intersection right of way
- C71 (PARK-CTRL-18): WHEN approaching an INTERSECTION with stop signs on all four corners, the DRIVER MUST stop first and then give right-of-way to the first arrival or, for simultaneous arrivals, to the vehicle, PEDESTRIAN or CYCLIST on the right. — right of way at four-way stops
- C73 (PARK-USER-01): WHEN approaching a five-sided school sign, the DRIVER MUST drive slowly and stop for children in the CROSSWALK. — right-of-way stop for children
- C74 (PARK-USER-02): WHEN a PEDESTRIAN is crossing a roadway with or without a CROSSWALK, the DRIVER MUST use caution, reduce speed or stop to allow the PEDESTRIAN enough time to finish crossing safely. — pedestrian right of way
- C75 (PARK-USER-03): WHEN a LIMIT LINE precedes a CROSSWALK AND a PEDESTRIAN is to cross, the DRIVER MUST stop at the LIMIT LINE and allow the PEDESTRIAN to cross. — pedestrian right of way
- C76 (PARK-USER-04): WHEN approaching a CROSSWALK equipped with flashing lights, the DRIVER MUST look for pedestrians and be prepared to stop whether or not the lights are flashing. — pedestrian right of way
- C79 (PARK-USER-07): WHEN yielding to a law enforcement vehicle, fire engine, ambulance or other emergency vehicle using a siren and red lights, the DRIVER MUST drive to the right edge of the road, stop and remain stopped until the emergency vehicles have passed, UNLESS the vehicle must first continue through an INTERSECTION before pulling right to stop. — pulling over for emergency vehicles
- C80 (PARK-USER-08): WHEN already in an INTERSECTION when an emergency vehicle is seen requiring right-of-way, the DRIVER MUST continue through the INTERSECTION, drive to the right as soon as it is safe and stop. — pulling over for emergency vehicles
- C81 (PARK-USER-09): WHEN a law enforcement officer or firefighter directs a stop, the DRIVER MUST obey the direction even if it conflicts with existing traffic signs, signals or laws. — stop required by traffic control
- C82 (PARK-USER-10): WHEN animals or livestock are near the road, the DRIVER MUST slow down or stop, follow the directions of the person in charge of the animals and proceed when safe. — right-of-way stop for animals
- C83 (PARK-USER-11): WHEN choosing to use a CROSSWALK, the CYCLIST MAY use it by stopping and crossing as a PEDESTRIAN. — cyclist behaviour, not parking
- C84 (PARK-USER-12): WHEN driving through a work zone, the DRIVER MUST expect sudden slowing or stopping and prepare to slow down or stop for highway equipment. — work zone traffic control
- C85 (PARK-USER-13): WHEN a special sign or worker such as a flagger directs a stop in a work zone, the DRIVER MUST obey the stop instruction. — stop required by traffic control
- C86 (PARK-USER-14): WHEN a school safety patrol or crossing guard directs a stop, the DRIVER MUST obey the direction. — stop required by traffic control
- C87 (PARK-USER-15): WHEN a school bus flashes yellow warning lights in preparation to stop, the DRIVER MUST slow down and prepare to stop. — right-of-way stop for school buses
- C88 (PARK-USER-16): WHEN approaching from either direction a school bus flashing red lights, the DRIVER MUST stop and remain stopped until the children are safely across the street and the red lights stop flashing, UNLESS the bus is on the other side of a divided highway or a multilane highway with two or more lanes in each direction. — right-of-way stop for school buses
- C89 (PARK-RAIL-01): WHEN a yellow and black circular sign or an X-shaped sign indicates a railroad crossing ahead, the DRIVER MUST look, listen, slow down, prepare to stop and let any trains pass before proceeding. — railroad crossing stops are out of scope
- C90 (PARK-RAIL-02): WHEN about to cross railroad tracks, the DRIVER of a bus, school bus or vehicle marked with a hazardous materials placard MUST stop before crossing the tracks. — railroad crossing stops are out of scope
- C91 (PARK-RAIL-03): WHEN red warning lights flash at a railroad crossing, the DRIVER MUST stop and wait without proceeding over the tracks until the lights stop flashing, even if the gate rises. — railroad crossing stops are out of scope
- C92 (PARK-RAIL-04): WHEN a crossing device or person warns that a train is coming, the DRIVER MUST stop at least 15 feet from the nearest track. — railroad crossing stops are out of scope
- C93 (PARK-RAIL-05): WHEN at a railroad crossing, the DRIVER MUST stop, look in both directions and listen, refrain from crossing if a train is seen approaching or a horn or bell is heard, and cross only when safe. — railroad crossing stops are out of scope
- C107 (PARK-EMER-13): WHEN the vehicle stalls or stops blocking part of a train track AND a train is approaching AND warning lights are flashing, the DRIVER MUST exit immediately, run diagonally away from the tracks in the direction the train is coming from and then call 911. — leaving a vehicle stalled on the tracks
- C108 (PARK-EMER-14): WHEN the vehicle is stopped blocking a train track AND no approaching train is seen AND warning lights are not flashing, the DRIVER MUST exit, call the number on the crossing post or nearby metal control box, give the crossing number if posted, report the vehicle on the tracks and then call 911. — leaving a vehicle stalled on the tracks
- C109 (PARK-EMER-15): WHEN involved in a collision, the DRIVER MUST stop without leaving the scene. — crash duties
- C110 (PARK-EMER-16): WHEN involved in a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic and then call 911. — crash duties
- C112 (PARK-LAW-02): WHEN stopped by law enforcement, the DRIVER MUST remain inside the vehicle, UNLESS the officer directs the DRIVER to get out. — dealing with the officer during a stop
- C113 (PARK-LAW-03): WHEN law enforcement is performing its duties, the DRIVER MUST NOT use a motor vehicle to flee or attempt to evade law enforcement. — evading law enforcement, not parking
- C118 (PARK-COND-05): WHEN placing boards, branches or similar materials under tires in deep mud or snow, the DRIVER MUST keep the vehicle stopped while placing the materials. — task outside the vehicle
- C123 (PARK-COND-10): WHEN slowing in response to a TRAFFIC BREAK, the DRIVER MUST NOT brake suddenly, UNLESS necessary to avoid a collision. — the traffic break is out of scope
- C124 (PARK-COND-11): WHEN needing to make or return a phone call while driving, the DRIVER MUST pull safely off the road before making the call. — pulling off to use a phone is out of scope

## Extra (no gold equivalent) (15)

- C1 (PARK-MAN-01): WHEN taking the behind-the-wheel drive test, the DRIVER MUST NOT use automated parallel parking.
- C4 (PARK-MAN-04): WHEN slowing down OR stopping, the DRIVER MUST signal even if no other vehicles are visible.
- C8 (PARK-MAN-08): WHEN entering the road from a curb or shoulder, the DRIVER SHOULD use the right lane.
- C9 (PARK-MAN-09): WHEN braking to a stop, the DRIVER MUST allow enough space and time, release the accelerator to let the vehicle slow, then lightly press the brake until the vehicle stops completely.
- C10 (PARK-MAN-10): WHEN stopping at a LIMIT LINE, the DRIVER MUST NOT cross over the line.
- C11 (PARK-MAN-11): WHEN stopping behind a vehicle, the DRIVER MUST leave enough space to see its rear wheels.
- C32 (PARK-ZONE-02): WHEN about to enter a BICYCLE LANE to park where permitted, the DRIVER MUST check each BLIND SPOT before entering.
- C78 (PARK-USER-06): WHEN moving in front of a large vehicle, the DRIVER MUST NOT suddenly slow down or stop in front of it.
- C95 (PARK-EMER-01): WHEN a collision or hazard is visible ahead, the DRIVER MUST warn drivers behind using emergency flashers, three or four light taps on the brake pedal and a hand signal when slowing and stopping.
- C102 (PARK-EMER-08): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue slowing down and pull off the road where and when safe.
- C114 (PARK-COND-01): WHEN driving at night, the DRIVER MUST keep the vehicle able to stop within the distance lit by its headlights.
- C115 (PARK-COND-02): WHEN driving on a slippery surface, the DRIVER SHOULD NOT make quick stops.
- C116 (PARK-COND-03): WHEN the brake pedal has sunk to the floor AND the DRIVER is pumping the brakes in a vehicle without an antilock braking system, the DRIVER MUST shift into a lower or neutral gear to slow the vehicle and then try the emergency brake to stop.
- C117 (PARK-COND-04): WHEN mud or snow needs to be wiped off the windshield, headlights or taillights, the DRIVER SHOULD stop as needed to wipe it off.
- C120 (PARK-COND-07): WHEN driving in heavy fog or smoke, the DRIVER MUST keep the vehicle able to stop within the space visible ahead.

## Covered gold rules (57)

- PARK-GEN-02 ← C33
- PARK-GEN-03 ← C7
- PARK-GEN-04 ← C13
- PARK-GEN-05 ← C14
- PARK-GEN-07 ← C125, C126
- PARK-GEN-08 ← C127
- PARK-PAR-01 ← C15
- PARK-PAR-02 ← C16
- PARK-PAR-03 ← C17
- PARK-PAR-04 ← C18
- PARK-PAR-05 ← C19
- PARK-PAR-06 ← C21
- PARK-PAR-07 ← C20
- PARK-HILL-01 ← C26
- PARK-HILL-02 ← C27
- PARK-HILL-03 ← C28, C30
- PARK-HILL-04 ← C29
- PARK-HILL-05 ← C30
- PARK-HILL-06 ← C29
- PARK-CURB-01 ← C34
- PARK-CURB-02 ← C35
- PARK-CURB-03 ← C36
- PARK-CURB-04 ← C37
- PARK-CURB-05 ← C38
- PARK-CURB-07 ← C38
- PARK-PROH-01 ← C40
- PARK-PROH-02 ← C41
- PARK-PROH-03 ← C42
- PARK-PROH-04 ← C43
- PARK-PROH-05 ← C44
- PARK-PROH-06 ← C45
- PARK-PROH-07 ← C46
- PARK-PROH-08 ← C47
- PARK-PROH-09 ← C48
- PARK-PROH-10 ← C49
- PARK-PROH-11 ← C50
- PARK-PROH-12 ← C51
- PARK-PROH-13 ← C52, C53
- PARK-NOSTP-01 ← C61
- PARK-NOSTP-02 ← C94
- PARK-NOSTP-03 ← C77
- PARK-NOSTP-04 ← C72
- PARK-NOSTP-05 ← C60
- PARK-EMER-02 ← C97
- PARK-EMER-03 ← C98
- PARK-EMER-04 ← C99
- PARK-EMER-05 ← C103
- PARK-EMER-06 ← C101
- PARK-EMER-07 ← C101, C105
- PARK-EMER-08 ← C104
- PARK-EMER-09 ← C106
- PARK-EMER-10 ← C111
- PARK-EMER-11 ← C121
- PARK-EMER-12 ← C100
- PARK-EMER-13 ← C122
- PARK-EMER-14 ← C119
- PARK-EMER-15 ← C104

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | (no gold equivalent) |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| YIELD LINE | (no gold equivalent) |
| PEDESTRIAN | (no gold equivalent) |
| BICYCLE LANE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| DEDICATED RIGHT TURN LANE | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
| TRAFFIC BREAK | (no gold equivalent) |
