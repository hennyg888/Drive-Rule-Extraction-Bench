# Semantic match: ca_parking_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 55 covered, 3 partial, 6 missing |
| Extracted rules (91) | 54 match, 0 conflict, 0 duplicate, 30 out of scope, 7 extra |

## Partial gold rules (3)

- **PARK-HILL-06** (strength; strength): C18 says "MUST ... until the wheel gently touches the curb"; gold says "SHOULD let the front wheel gently touch the curb".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C18 (PARK-HILL-04): WHEN parking facing uphill beside a curb, the DRIVER MUST turn the front wheels away from the curb toward the center of the road and let the vehicle roll back a few inches until the wheel gently touches the curb.
- **PARK-EMER-01** (exception; conditions and exceptions): C73 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C73 (PARK-EMER-01): WHEN needing to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers or use the turn signals if the vehicle has no emergency flashers.
- **PARK-EMER-12** (exception; conditions and exceptions): C76 excepts "UNLESS it is safer to get out"; gold excepts "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
  - C76 (PARK-EMER-04): WHEN stopped because of vehicle trouble, the DRIVER MUST call for roadside assistance and stay in the vehicle until help arrives, UNLESS it is safer to get out and stay away from the vehicle.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-08: WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic.
- PARK-EMER-09: WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.
- PARK-EMER-15: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (30)

- C2 (PARK-MAN-02): WHEN signaling a slowdown or stop with signal lights that are not functioning or are hard to see in bright sunlight, the DRIVER MUST extend the left arm out with the forearm pointing downward. — hand-and-arm signal
- C3 (PARK-MAN-03): WHEN parking, the DRIVER MUST use hand-over-hand steering, starting at 8 and 4 o’clock, grasping the opposite side, releasing the other hand, then reaching across the holding arm to grip and pull up. — hand positions on the steering wheel
- C42 (PARK-STOP-01): WHEN stopping for an intersection, the DRIVER MUST stop behind the LIMIT LINE without crossing it, or, if none, before entering the CROSSWALK, or, if neither exists, before entering the intersection. — stop position required by traffic control
- C47 (PARK-STOP-06): WHEN facing a solid red light controlling the intended movement, the DRIVER MUST come to a complete stop. — stop required by traffic signal
- C48 (PARK-STOP-07): WHEN turning right into a dedicated lane that does not merge into another lane, the DRIVER MAY turn without stopping even if through traffic faces red, while yielding to pedestrians in the CROSSWALK, UNLESS a light or sign on the right curb of the turn lane requires a stop. — turning at signals, right of way
- C49 (PARK-STOP-08): WHEN facing a red arrow for the intended turn, the DRIVER MUST stop and remain stopped until a green signal light or green arrow appears. — stop required by traffic signal
- C50 (PARK-STOP-09): WHEN facing a flashing red traffic light, the DRIVER MUST stop before proceeding when safe. — stop required by traffic signal
- C51 (PARK-STOP-10): WHEN approaching a solid yellow traffic light, the DRIVER MUST stop if able to do so safely and otherwise cross cautiously. — stop required by traffic signal
- C52 (PARK-STOP-11): WHEN facing a flashing yellow traffic light, the DRIVER MAY proceed without stopping after slowing down and staying alert. — traffic signal behaviour
- C53 (PARK-STOP-12): WHEN facing a green signal with a vehicle, bicyclist or pedestrian in the intersection, the DRIVER SHOULD stop for that road user. — right-of-way stop
- C54 (PARK-STOP-13): WHEN an intersection traffic light is not working, the DRIVER MUST stop as at an all-way stop before proceeding cautiously when safe. — stop required by traffic control
- C55 (PARK-STOP-14): WHEN approaching a stop sign, the DRIVER MUST make a full stop at the LIMIT LINE, or before the CROSSWALK if there is no line, or before the intersection if neither exists, and check traffic in all directions before proceeding. — stop sign, traffic control
- C56 (PARK-STOP-15): WHEN approaching a yield sign, the DRIVER MUST slow down and be ready to stop to let vehicles, bicyclists and pedestrians pass, using the line of solid white triangles as the stopping position if present. — yield sign, right of way
- C57 (PARK-STOP-16): WHEN near a school AND children are in the CROSSWALK, the DRIVER MUST stop for the children. — right-of-way stop for children
- C59 (PARK-STOP-18): WHEN a pedestrian is crossing the roadway with or without a CROSSWALK, the DRIVER MUST use caution, reduce speed or stop to allow the pedestrian enough time to finish crossing safely. — pedestrian right of way
- C60 (PARK-STOP-19): WHEN approaching a CROSSWALK equipped with flashing lights, the DRIVER MUST look for pedestrians and be prepared to stop whether or not the lights are flashing. — pedestrian right of way
- C63 (PARK-STOP-22): WHEN animals or livestock are near the road, the DRIVER MUST slow down or stop, follow directions from the person in charge of the animals and proceed when safe. — right-of-way stop for animals
- C64 (PARK-STOP-23): WHEN approaching highway equipment in a work zone, the DRIVER MUST prepare to slow down or stop and obey signs and workers’ instructions. — work zone traffic control
- C65 (PARK-STOP-24): WHEN a school bus flashes yellow lights in preparation for a stop, the DRIVER MUST slow down and prepare to stop. — school bus signals, right of way
- C66 (PARK-STOP-25): WHEN approaching from either direction a school bus flashing red lights, the DRIVER MUST stop and remain stopped until the children are safely across the street and the lights stop flashing, UNLESS the bus is on the other side of a divided highway or a multilane highway with at least two lanes in each direction. — school bus signals, right of way
- C67 (PARK-RAIL-01): WHEN approaching a railroad crossing indicated by a yellow and black circular sign or an X-shaped sign, the DRIVER MUST look, listen, slow down and prepare to stop to let trains pass. — railroad crossing stop
- C68 (PARK-RAIL-02): WHEN driving a bus, school bus or vehicle displaying a hazardous-load placard up to a railroad crossing, the DRIVER MUST stop before crossing the tracks. — railroad crossing stop
- C69 (PARK-RAIL-03): WHEN red warning lights are flashing at a railroad crossing, the DRIVER MUST stop and wait until the red lights stop flashing even if the gate rises. — railroad crossing signals
- C70 (PARK-RAIL-04): WHEN a crossing device or a person warns that a train is coming, the DRIVER MUST stop at least 15 feet from the nearest track. — railroad crossing stop
- C71 (PARK-RAIL-05): WHEN at a railroad crossing, the DRIVER MUST stop, look both ways and listen, and wait to cross if a train is coming or a horn or bell is heard. — railroad crossing stop
- C79 (PARK-EMER-07): WHEN an emergency vehicle is approaching using a siren and red lights, the DRIVER MUST YIELD by moving to the right edge of the road and stopping until the emergency vehicles have passed, clearing the intersection first if already in it. — pulling over for emergency vehicles
- C80 (PARK-EMER-08): WHEN a law enforcement officer or firefighter directs the driver to stop, the DRIVER MUST obey the direction even if it conflicts with existing signs, signals or laws. — obeying officer direction, traffic control
- C87 (PARK-EMER-15): WHEN needing to make or return a phone call, the DRIVER MUST pull safely off the road before calling. — pulling off to use a phone
- C88 (PARK-EMER-16): WHEN involved in a collision, the DRIVER MUST stop at the scene. — crash duties
- C89 (PARK-EMER-17): WHEN involved in a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic and then call 911. — crash duties

## Extra (no gold equivalent) (7)

- C1 (PARK-MAN-01): WHEN slowing down OR stopping, the DRIVER MUST signal the maneuver.
- C26 (PARK-LOC-01): WHEN parking where parking is permitted, the DRIVER MAY drive in a bicycle lane to park after checking each BLIND SPOT before entry.
- C43 (PARK-STOP-02): WHEN braking to a stop, the DRIVER MUST allow enough space and time, release the accelerator to slow down and lightly press the brake until fully stopped.
- C44 (PARK-STOP-03): WHEN stopping behind another vehicle, the DRIVER MUST leave enough space to see its rear wheels.
- C62 (PARK-STOP-21): WHEN moving in front of a large vehicle, the DRIVER MUST NOT suddenly slow down or stop.
- C81 (PARK-EMER-09): WHEN mud or snow needs to be wiped off the windshield, headlights or taillights during a storm, the DRIVER SHOULD stop as needed to clear it.
- C85 (PARK-EMER-13): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue slowing down and pull off the road where and when safe.

## Covered gold rules (55)

- PARK-GEN-02 ← C27
- PARK-GEN-03 ← C4
- PARK-GEN-04 ← C14, C7
- PARK-GEN-05 ← C13
- PARK-GEN-06 ← C12
- PARK-GEN-07 ← C90
- PARK-GEN-08 ← C91
- PARK-PAR-01 ← C5
- PARK-PAR-02 ← C6
- PARK-PAR-03 ← C7
- PARK-PAR-04 ← C8
- PARK-PAR-05 ← C9
- PARK-PAR-06 ← C11
- PARK-PAR-07 ← C10
- PARK-HILL-01 ← C15
- PARK-HILL-02 ← C16
- PARK-HILL-03 ← C17, C19
- PARK-HILL-04 ← C18
- PARK-HILL-05 ← C19
- PARK-CURB-01 ← C20
- PARK-CURB-02 ← C21
- PARK-CURB-03 ← C22
- PARK-CURB-04 ← C23
- PARK-CURB-05 ← C24
- PARK-CURB-06 ← C25
- PARK-CURB-07 ← C24
- PARK-PROH-01 ← C28
- PARK-PROH-02 ← C29
- PARK-PROH-03 ← C30
- PARK-PROH-04 ← C31
- PARK-PROH-05 ← C32
- PARK-PROH-06 ← C33
- PARK-PROH-07 ← C34
- PARK-PROH-08 ← C35
- PARK-PROH-09 ← C36
- PARK-PROH-10 ← C37
- PARK-PROH-11 ← C38
- PARK-PROH-12 ← C39
- PARK-PROH-13 ← C40
- PARK-PROH-14 ← C41
- PARK-NOSTP-01 ← C46
- PARK-NOSTP-02 ← C72
- PARK-NOSTP-03 ← C61
- PARK-NOSTP-04 ← C58
- PARK-NOSTP-05 ← C45
- PARK-EMER-02 ← C74
- PARK-EMER-03 ← C74
- PARK-EMER-04 ← C75
- PARK-EMER-05 ← C86
- PARK-EMER-06 ← C77
- PARK-EMER-07 ← C77, C86
- PARK-EMER-10 ← C78
- PARK-EMER-11 ← C83
- PARK-EMER-13 ← C84
- PARK-EMER-14 ← C82

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| YIELD | (no gold equivalent) |
