# Semantic match: ca_parking_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 57 covered, 3 partial, 4 missing |
| Extracted rules (103) | 55 match, 0 conflict, 0 duplicate, 37 out of scope, 11 extra |

## Partial gold rules (3)

- **PARK-EMER-01** (exception; conditions and exceptions): C82 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C82 (PARK-ROAD-01): WHEN needing to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers or use the turn signals if the vehicle has no emergency flashers.
- **PARK-EMER-07** (exception; conditions and exceptions): C88 adds exception "UNLESS it is necessary to get out"; gold lists only shoulder space, guardrail or safe area.
  - gold: WHEN the vehicle is stopped on a freeway because of an emergency or vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C88 (PARK-ROAD-07): WHEN stopped on a freeway to await help, the DRIVER MUST stay in the vehicle with the doors locked and the seat belt on until help arrives, UNLESS it is necessary to get out OR it is safer to stay away because of shoulder space, a guardrail or an available safe area away from freeway lanes.
- **PARK-EMER-12** (exception; conditions and exceptions): C86 excepts "blocking a train track" or freeway where safer to leave; gold excepts any stop "on a freeway".
  - gold: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
  - C86 (PARK-ROAD-05): WHEN stopped because of vehicle trouble, the DRIVER MUST call for emergency roadside assistance and stay in the vehicle until help arrives, UNLESS the vehicle is blocking a train track OR circumstances at a freeway stop make it safer to get out and stay away.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-09: WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (37)

- C2 (PARK-MAN-02): WHEN steering to park, the DRIVER MUST use hand-over-hand steering, starting at 8 and 4 o’clock, reaching across to grasp the opposite side, releasing the other hand, then reaching across the holding arm to grip the wheel and pull up. — hand positions on the steering wheel
- C3 (PARK-MAN-03): WHEN steering with one hand while turning in reverse to see behind the vehicle, the DRIVER MUST place the steering hand at 12 o’clock. — hand position on the steering wheel
- C14 (PARK-MAN-14): WHEN performing the straight-line backing exercise alongside the curb, the DRIVER MUST back straight for three vehicle lengths within three feet of the curb, stay aware of what is behind the vehicle, and use a smooth, safe speed with steering corrections as needed. — straight-line backing exercise is out of scope
- C44 (PARK-STOP-02): WHEN signaling a slowdown or stop AND the signal lights do not work or bright sunlight makes them hard to see, the DRIVER MUST extend the left arm out to the side with the forearm pointing downward. — hand-and-arm signal
- C46 (PARK-STOP-04): WHEN making a right or left turn that calls for a stop, the DRIVER MUST stop behind the LIMIT LINE without crossing it, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if neither is present. — stop required by traffic control at turns
- C47 (PARK-STOP-05): WHEN turning right in a dedicated lane that does not merge into another lane, the DRIVER MAY turn without stopping even if through traffic has a red light, while yielding to PEDESTRIANS in the CROSSWALK, UNLESS a light or sign on the right curb of the turn lane requires a stop. — turning and traffic-control rule, not parking
- C49 (PARK-STOP-07): WHEN stopping at a LIMIT LINE, the DRIVER MUST NOT cross over the LIMIT LINE. — stop at limit line required by traffic control
- C57 (PARK-CTRL-01): WHEN a stop is needed to yield at a line of solid white triangles pointing toward the approaching vehicle, the DRIVER MUST stop at the line of triangles. — yield stop required by road markings
- C58 (PARK-CTRL-02): WHEN facing a solid red light controlling the vehicle’s movement, the DRIVER MUST make a complete stop at the LIMIT LINE if present or before the CROSSWALK or INTERSECTION if there is no LIMIT LINE. — stop required by traffic signal
- C59 (PARK-CTRL-03): WHEN facing a red arrow controlling the intended turn, the DRIVER MUST stop and remain stopped until a green traffic signal light or green arrow appears. — stop required by traffic signal
- C60 (PARK-CTRL-04): WHEN facing a flashing red traffic light, the DRIVER MUST stop before proceeding when safe. — stop required by traffic signal
- C61 (PARK-CTRL-05): WHEN approaching a solid yellow traffic light, the DRIVER MUST stop, UNLESS the DRIVER cannot stop safely. — stop required by traffic signal
- C62 (PARK-CTRL-06): WHEN facing a flashing yellow traffic light, the DRIVER MAY proceed without stopping for the light after slowing down and while remaining alert. — traffic signal rule
- C63 (PARK-CTRL-07): WHEN facing a green light AND a vehicle, bicyclist or PEDESTRIAN is in the INTERSECTION, the DRIVER SHOULD stop for that road user. — right-of-way stop
- C64 (PARK-CTRL-08): WHEN the traffic light at an INTERSECTION is not working, the DRIVER MUST stop as at an all-way stop and then proceed cautiously when safe. — traffic signal rule
- C65 (PARK-CTRL-09): WHEN approaching a stop sign, the DRIVER MUST make a full stop at the LIMIT LINE or before entering the CROSSWALK, or before entering the INTERSECTION if neither exists, and check traffic in all directions before proceeding. — stop sign traffic control
- C66 (PARK-CTRL-10): WHEN approaching a red yield sign, the DRIVER MUST slow down and be ready to stop to let any vehicle, bicyclist or PEDESTRIAN pass before proceeding. — yield sign right of way
- C67 (PARK-CTRL-11): WHEN near a school AND children are in the CROSSWALK, the DRIVER MUST stop for the children. — right-of-way stop for children
- C68 (PARK-CTRL-12): WHEN about to enter an INTERSECTION, the DRIVER MUST look left, right and ahead for vehicles, bicyclists and PEDESTRIANS and be prepared to slow down and stop if necessary. — intersection right of way
- C69 (PARK-CTRL-13): WHEN a PEDESTRIAN is crossing the roadway with or without a CROSSWALK, the DRIVER MUST use caution, reduce speed or stop to allow the PEDESTRIAN to finish crossing safely. — pedestrian right of way
- C70 (PARK-CTRL-14): WHEN a LIMIT LINE precedes a marked or unmarked CROSSWALK AND a PEDESTRIAN is to cross, the DRIVER MUST stop at the LIMIT LINE and allow the PEDESTRIAN to cross. — pedestrian right of way
- C71 (PARK-CTRL-15): WHEN approaching a CROSSWALK equipped with flashing lights, the DRIVER MUST look for PEDESTRIANS and be prepared to stop whether or not the lights are flashing. — pedestrian right of way
- C72 (PARK-CTRL-16): WHEN animals or livestock are visible near the road, the DRIVER MUST slow down or stop, follow the directions of the person in charge of the animals, and proceed when safe. — right-of-way stop for animals
- C73 (PARK-CTRL-17): WHEN approaching highway equipment in a work zone, the DRIVER MUST prepare to slow down or stop and obey special signs or instructions from workers such as flaggers. — work zone traffic control
- C74 (PARK-CTRL-18): WHEN a school bus flashes yellow lights in preparation for a stop, the DRIVER MUST slow down and prepare to stop. — school bus signals
- C75 (PARK-CTRL-19): WHEN approaching from either direction a school bus flashing red lights at its top front and back, the DRIVER MUST stop and remain stopped until the children are safely across the street and the red lights stop flashing, UNLESS the bus is on the other side of a divided highway or of a multilane highway with two or more lanes in each direction. — school bus signals
- C76 (PARK-RAIL-01): WHEN a yellow and black circular railroad sign or an X-shaped sign indicates a railroad crossing ahead, the DRIVER MUST look, listen, slow down and prepare to stop, letting trains pass before proceeding. — railroad crossing stops are out of scope
- C77 (PARK-RAIL-02): WHEN approaching railroad tracks in a bus, school bus or vehicle marked with a diamond-shaped hazardous-materials placard, the DRIVER MUST stop before crossing the tracks. — railroad crossing stops are out of scope
- C78 (PARK-RAIL-03): WHEN red warning lights are flashing at a railroad crossing, the DRIVER MUST stop and wait without proceeding over the tracks until the lights stop flashing, even if the gate rises. — railroad crossing stops are out of scope
- C79 (PARK-RAIL-04): WHEN a crossing device or a person warns that a train is coming, the DRIVER MUST stop at least 15 feet from the nearest track. — railroad crossing stops are out of scope
- C80 (PARK-RAIL-05): WHEN at a railroad or train crossing, the DRIVER MUST stop, look in both directions and listen, and wait to cross if a train is coming or a horn or bell can be heard. — railroad crossing stops are out of scope
- C95 (PARK-ROAD-14): WHEN the vehicle is stalled or stopped blocking part of a train track AND a train is approaching AND the warning lights are flashing, the DRIVER MUST immediately exit, run diagonally away from the tracks toward the direction the train is coming from, then call 911. — leaving a vehicle stalled on the tracks
- C96 (PARK-ROAD-15): WHEN the vehicle is stalled or stopped blocking part of a train track AND no approaching train is visible AND the warning lights are not flashing, the DRIVER MUST exit, call the number on the crossing post or nearby metal control box, report the vehicle on the tracks with the crossing number if posted, then call 911. — leaving a vehicle stalled on the tracks
- C97 (PARK-ROAD-16): WHEN it is necessary to return or make a phone call while on the road, the DRIVER MUST pull safely off the road to make the call. — pulling off to use a phone
- C99 (PARK-INC-02): WHEN yielding to a law enforcement vehicle, fire engine, ambulance or other emergency vehicle using a siren and red lights, the DRIVER MUST drive to the right edge of the road and stop until the emergency vehicles have passed, first clearing the INTERSECTION if already in it and pulling right as soon as safe, UNLESS a law enforcement officer or firefighter directs otherwise. — pulling over for emergency vehicles
- C100 (PARK-INC-03): WHEN involved in a collision, the DRIVER MUST stop and do not leave the scene as a hit-and-run driver. — crash duties
- C101 (PARK-INC-04): WHEN stopped after a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic and then call 911. — crash duties

## Extra (no gold equivalent) (11)

- C1 (PARK-MAN-01): WHEN performing PARALLEL PARKING during a behind-the-wheel drive test, the DRIVER MUST NOT use automated parallel parking.
- C5 (PARK-MAN-05): WHEN entering the road from the curb or shoulder, the DRIVER SHOULD use the right lane.
- C27 (PARK-LOC-01): WHEN parking is permitted at a location in a BICYCLE LANE, the DRIVER MAY drive into the BICYCLE LANE to park.
- C43 (PARK-STOP-01): WHEN slowing down or stopping, the DRIVER MUST signal the slowdown or stop.
- C45 (PARK-STOP-03): WHEN a collision or hazard is visible ahead AND the DRIVER is slowing and stopping, the DRIVER MUST warn following drivers using emergency flashers, three or four light taps of the brake pedal, and a slowing or stopping hand signal.
- C48 (PARK-STOP-06): WHEN making a normal stop, the DRIVER MUST allow enough space and time, release the accelerator to slow the vehicle, and lightly press the brake until the vehicle stops completely.
- C50 (PARK-STOP-08): WHEN stopping behind a vehicle, the DRIVER MUST leave enough space to see its rear wheels.
- C55 (PARK-STOP-13): WHEN moving in front of a large vehicle, the DRIVER MUST NOT suddenly slow down or stop in front of it.
- C56 (PARK-STOP-14): WHEN driving on a slippery surface, the DRIVER SHOULD NOT make quick stops.
- C89 (PARK-ROAD-08): WHEN mud or snow needs to be wiped off the windshield, headlights or taillights during a storm, the DRIVER SHOULD stop as needed to wipe it off.
- C93 (PARK-ROAD-12): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue slowing and pull off the road where and when it is safe.

## Covered gold rules (57)

- PARK-GEN-02 ← C28
- PARK-GEN-03 ← C4
- PARK-GEN-04 ← C8
- PARK-GEN-05 ← C15
- PARK-GEN-06 ← C13
- PARK-GEN-07 ← C102
- PARK-GEN-08 ← C103
- PARK-PAR-01 ← C6
- PARK-PAR-02 ← C7
- PARK-PAR-03 ← C8
- PARK-PAR-04 ← C9
- PARK-PAR-05 ← C10
- PARK-PAR-06 ← C12
- PARK-PAR-07 ← C11
- PARK-HILL-01 ← C16
- PARK-HILL-02 ← C17
- PARK-HILL-03 ← C18, C20
- PARK-HILL-04 ← C19
- PARK-HILL-05 ← C20
- PARK-HILL-06 ← C19
- PARK-CURB-01 ← C21
- PARK-CURB-02 ← C22
- PARK-CURB-03 ← C23
- PARK-CURB-04 ← C24
- PARK-CURB-05 ← C25
- PARK-CURB-06 ← C26
- PARK-CURB-07 ← C25
- PARK-PROH-01 ← C29
- PARK-PROH-02 ← C30
- PARK-PROH-03 ← C31
- PARK-PROH-04 ← C32
- PARK-PROH-05 ← C33
- PARK-PROH-06 ← C34
- PARK-PROH-07 ← C35
- PARK-PROH-08 ← C36
- PARK-PROH-09 ← C37
- PARK-PROH-10 ← C38
- PARK-PROH-11 ← C39
- PARK-PROH-12 ← C40
- PARK-PROH-13 ← C41
- PARK-PROH-14 ← C42
- PARK-NOSTP-01 ← C52
- PARK-NOSTP-02 ← C81
- PARK-NOSTP-03 ← C54
- PARK-NOSTP-04 ← C53
- PARK-NOSTP-05 ← C51
- PARK-EMER-02 ← C83
- PARK-EMER-03 ← C84
- PARK-EMER-04 ← C85
- PARK-EMER-05 ← C87
- PARK-EMER-06 ← C87
- PARK-EMER-08 ← C94
- PARK-EMER-10 ← C98
- PARK-EMER-11 ← C91
- PARK-EMER-13 ← C92
- PARK-EMER-14 ← C90
- PARK-EMER-15 ← C94

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| PEDESTRIAN | (no gold equivalent) |
| BICYCLE LANE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| DOUBLE PARK | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
