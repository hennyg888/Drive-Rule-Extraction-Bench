# Semantic match: ca_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 54 covered, 3 partial, 7 missing |
| Extracted rules (89) | 52 match, 0 conflict, 0 duplicate, 32 out of scope, 5 extra |

## Partial gold rules (3)

- **PARK-CURB-06** (condition; conditions and exceptions): C28 covers only "at a blue curb"; gold adds "OR a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C28 (PARK-CURB-06): WHEN at a blue curb, the DRIVER MAY ONLY park with a special placard or special license plate for a disabled person who is driving or being transported.
- **PARK-EMER-01** (exception; conditions and exceptions): C75 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C75 (PARK-EMER-01): WHEN needing to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers or use turn signals if the vehicle has no emergency flashers.
- **PARK-EMER-13** (strength; strength): C82 puts "activate emergency flashers and wait" under SHOULD; gold says "MUST activate the emergency flashers".
  - gold: WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve.
  - C82 (PARK-EMER-08): WHEN fog becomes too thick to drive safely, the DRIVER SHOULD consider pulling off the road and, if doing so, activate emergency flashers and wait for conditions to improve.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-08: WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic.
- PARK-EMER-09: WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.
- PARK-EMER-15: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (32)

- C3 (PARK-MAN-03): WHEN parking using forward steering, the DRIVER MUST use hand-over-hand steering, starting at 8 and 4 o’clock, reaching across to grasp the opposite side, releasing the other hand, then reaching across the holding arm to grip and pull up. — hand positions on the steering wheel
- C5 (PARK-MAN-05): WHEN stopping at a LIMIT LINE, the DRIVER MUST NOT cross over the line. — stop position required by traffic control
- C15 (PARK-MAN-15): WHEN performing the straight-line backing exercise at the curb, the DRIVER MUST back straight for three vehicle lengths within three feet of the curb, watch behind, maintain a smooth, safe speed and adjust steering as needed. — straight-line backing exercise is out of scope
- C44 (PARK-STOP-01): WHEN making a stop for a right turn, a left turn or a stop sign at an INTERSECTION, the DRIVER MUST stop fully behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if neither is present. — stop required by traffic control at intersections
- C45 (PARK-STOP-02): WHEN turning right in a dedicated right turn lane that does not merge into another lane, the DRIVER MAY turn without stopping even if through traffic has a red light, while yielding to pedestrians in the CROSSWALK, UNLESS a light or sign on the right curb of the turn lane requires stopping. — turning at red lights is traffic control
- C48 (PARK-STOP-05): WHEN facing a solid red traffic light controlling the intended movement, the DRIVER MUST come to a complete stop before proceeding on any permitted turn. — stop required by traffic signal
- C49 (PARK-STOP-06): WHEN facing a red arrow controlling the intended turn, the DRIVER MUST stop and remain stopped until a green light or green arrow appears. — stop required by traffic signal
- C50 (PARK-STOP-07): WHEN facing a flashing red traffic light, the DRIVER MUST stop before proceeding when safe. — stop required by traffic signal
- C51 (PARK-STOP-08): WHEN approaching a solid yellow traffic light, the DRIVER MUST stop if it is safe to do so, otherwise cross the INTERSECTION cautiously. — stop required by traffic signal
- C52 (PARK-STOP-09): WHEN facing a flashing yellow traffic light, the DRIVER MAY proceed without stopping after slowing down and checking for danger. — traffic signal behaviour
- C53 (PARK-STOP-10): WHEN facing a green light with a vehicle, bicyclist or pedestrian still in the INTERSECTION, the DRIVER SHOULD stop for that road user. — right-of-way stop
- C54 (PARK-STOP-11): WHEN a traffic light at an INTERSECTION is not working, the DRIVER MUST stop as at an all-way stop and then proceed cautiously when safe. — stop required by traffic control
- C55 (PARK-STOP-12): WHEN approaching a stop sign, the DRIVER MUST come to a full stop and check traffic in all directions before proceeding. — stop sign is traffic control
- C56 (PARK-STOP-13): WHEN approaching a red yield sign, the DRIVER MUST slow down and be ready to stop to let vehicles, bicyclists or pedestrians pass, using the line of solid white triangles as the yielding or stopping position if present. — yield sign is traffic control
- C57 (PARK-STOP-14): WHEN near a school indicated by a five-sided sign, the DRIVER MUST drive slowly and stop for children in the CROSSWALK. — school zone right of way
- C59 (PARK-STOP-16): WHEN a pedestrian is crossing the roadway with or without a CROSSWALK, the DRIVER MUST use caution, reduce speed or stop to let the pedestrian safely finish crossing. — pedestrian right of way
- C60 (PARK-STOP-17): WHEN a pedestrian is using a CROSSWALK AND a LIMIT LINE precedes the CROSSWALK, the DRIVER MUST stop at the LIMIT LINE and allow the pedestrian to cross. — pedestrian right of way
- C61 (PARK-STOP-18): WHEN approaching a CROSSWALK equipped with flashing lights, the DRIVER MUST look for pedestrians and be prepared to stop whether or not the lights are flashing. — pedestrian right of way
- C63 (PARK-STOP-20): WHEN moving in front of a large vehicle, the DRIVER MUST NOT suddenly slow down or stop in front of it. — driving near large vehicles, not parking
- C64 (PARK-STOP-21): WHEN an EMERGENCY VEHICLE using a siren and red lights needs the right-of-way, the DRIVER MUST drive to the right edge of the road and stop until the emergency vehicles have passed, clearing the INTERSECTION first if already in it and moving right as soon as safe. — pulling over for emergency vehicles is out of scope
- C65 (PARK-STOP-22): WHEN animals or livestock are near the road, the DRIVER MUST slow down or stop, follow directions from the person in charge of the animals and proceed when safe. — stopping for animals is right of way
- C66 (PARK-STOP-23): WHEN approaching highway equipment in a work zone, the DRIVER MUST prepare to slow down or stop and obey special signs or instructions from workers such as flaggers. — work zone traffic control
- C67 (PARK-STOP-24): WHEN approaching railroad tracks in a vehicle marked with a diamond-shaped hazardous-load placard, the DRIVER MUST stop before crossing the tracks. — railroad crossing stops are out of scope
- C68 (PARK-STOP-25): WHEN a school bus flashes yellow lights in preparation to stop, the DRIVER MUST slow down and prepare to stop. — school bus right of way
- C69 (PARK-STOP-26): WHEN approaching from either direction a school bus flashing red lights, the DRIVER MUST stop and remain stopped until children are safely across the street and the lights stop flashing, UNLESS the bus is on the other side of a divided highway or a multilane highway with at least two lanes in each direction. — school bus right of way
- C70 (PARK-STOP-27): WHEN red warning lights flash at a railroad crossing, the DRIVER MUST stop and wait until the lights stop flashing even if the gate rises. — railroad crossing stops are out of scope
- C71 (PARK-STOP-28): WHEN a crossing device or a person warns of an approaching train, the DRIVER MUST stop at least 15 feet from the nearest track. — railroad crossing stops are out of scope
- C72 (PARK-STOP-29): WHEN at a railroad crossing, the DRIVER MUST stop, look both ways and listen, letting any train pass before crossing when safe. — railroad crossing stops are out of scope
- C74 (PARK-STOP-31): WHEN about to cross train tracks, the DRIVER of a bus or school bus MUST stop before crossing. — railroad crossing stops are out of scope
- C81 (PARK-EMER-07): WHEN stopped by law enforcement, the DRIVER MUST remain inside the vehicle, UNLESS the officer directs the driver to exit. — dealing with the officer during a stop
- C86 (PARK-EMER-12): WHEN involved in a collision, the DRIVER MUST stop and remain at the scene. — crash duties are out of scope
- C87 (PARK-EMER-13): WHEN stopped after a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic and then call 911. — crash duties are out of scope

## Extra (no gold equivalent) (5)

- C1 (PARK-MAN-01): WHEN slowing down OR stopping, the DRIVER MUST signal the maneuver.
- C4 (PARK-MAN-04): WHEN making a normal stop, the DRIVER MUST leave enough space and time, release the accelerator to slow down, and press the brake lightly until fully stopped.
- C6 (PARK-MAN-06): WHEN stopping behind another vehicle, the DRIVER MUST leave enough space to see that vehicle’s rear wheels.
- C29 (PARK-LOC-01): WHEN parking is permitted in a BICYCLE LANE, the DRIVER MAY drive in the BICYCLE LANE to park after checking blind spots.
- C84 (PARK-EMER-10): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue slowing down and pull off the road where and when safe.

## Covered gold rules (54)

- PARK-GEN-02 ← C30
- PARK-GEN-03 ← C2
- PARK-GEN-04 ← C16
- PARK-GEN-05 ← C17
- PARK-GEN-06 ← C14, C16
- PARK-GEN-07 ← C88
- PARK-GEN-08 ← C89
- PARK-PAR-01 ← C7
- PARK-PAR-02 ← C8
- PARK-PAR-03 ← C9
- PARK-PAR-04 ← C10
- PARK-PAR-05 ← C11
- PARK-PAR-06 ← C13
- PARK-PAR-07 ← C12
- PARK-HILL-01 ← C18
- PARK-HILL-02 ← C19
- PARK-HILL-03 ← C20, C22
- PARK-HILL-04 ← C21
- PARK-HILL-05 ← C22
- PARK-HILL-06 ← C21
- PARK-CURB-01 ← C23
- PARK-CURB-02 ← C24
- PARK-CURB-03 ← C25
- PARK-CURB-04 ← C26
- PARK-CURB-05 ← C27
- PARK-CURB-07 ← C27
- PARK-PROH-01 ← C31
- PARK-PROH-02 ← C32
- PARK-PROH-03 ← C33
- PARK-PROH-04 ← C34
- PARK-PROH-05 ← C35
- PARK-PROH-06 ← C36
- PARK-PROH-07 ← C37
- PARK-PROH-08 ← C38
- PARK-PROH-09 ← C39
- PARK-PROH-10 ← C40
- PARK-PROH-11 ← C41
- PARK-PROH-12 ← C42
- PARK-PROH-13 ← C43
- PARK-NOSTP-01 ← C47
- PARK-NOSTP-02 ← C73
- PARK-NOSTP-03 ← C62
- PARK-NOSTP-04 ← C58
- PARK-NOSTP-05 ← C46
- PARK-EMER-02 ← C76
- PARK-EMER-03 ← C76
- PARK-EMER-04 ← C77
- PARK-EMER-05 ← C85
- PARK-EMER-06 ← C79
- PARK-EMER-07 ← C79, C85
- PARK-EMER-10 ← C80
- PARK-EMER-11 ← C82
- PARK-EMER-12 ← C78
- PARK-EMER-14 ← C83

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| SAFETY ZONE | SAFETY ZONE |
| BICYCLE LANE | (no gold equivalent) |
| EMERGENCY VEHICLE | (no gold equivalent) |
