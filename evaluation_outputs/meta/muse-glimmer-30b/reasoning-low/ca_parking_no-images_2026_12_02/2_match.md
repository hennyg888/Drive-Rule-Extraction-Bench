# Semantic match: ca_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_parking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 25 covered, 8 partial, 31 missing |
| Extracted rules (29) | 28 match, 0 conflict, 0 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (8)

- **PARK-GEN-04** (condition; conditions and exceptions): C3 applies only "WHEN parallel parking"; gold also covers "about to leave a parking space" and "pull out from the curb".
  - gold: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
  - C3 (PARK-PARALLEL-03): WHEN parallel parking, the DRIVER MUST check blind spots by looking in the rearview mirror and over the shoulder for approaching vehicles and pedestrians.
- **PARK-PAR-01** (action; faithfulness): C1 only says "find a space at least three feet longer"; gold adds "turn on the signal to show the plan to park".
  - gold: WHEN about to PARALLEL PARK, the DRIVER MUST look for a space at least three feet longer than the vehicle and, once a space is found, turn on the signal to show the plan to park.
  - C1 (PARK-PARALLEL-01): WHEN parallel parking, the DRIVER MUST find a space at least three feet longer than the vehicle.
- **PARK-PAR-02** (action; faithfulness): C2 omits gold's "keep the signal on" while pulling up alongside the vehicle in front.
  - gold: WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.
  - C2 (PARK-PARALLEL-02): WHEN parallel parking, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between vehicles and stop with the rear bumper aligned with the front of the space.
- **PARK-PAR-07** (strength; strength): C5 says "MUST ... straighten ... parallel and within 18 inches"; gold says "SHOULD end with the vehicle parallel".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C5 (PARK-PARALLEL-05): WHEN parallel parking, the DRIVER MUST begin turning the steering wheel away from the curb when the rear wheel is within 18 inches of the curb and straighten the vehicle so it is parallel and within 18 inches of the curb, turn off the vehicle, set the parking brake and exit only when safe.
- **PARK-HILL-03** (condition; conditions and exceptions): C7 limits to "headed downhill with a curb"; gold applies to any downhill parking, curb or side of road.
  - gold: WHEN parking headed downhill, the DRIVER MUST turn the front wheels into the curb or right toward the side of the road.
  - C7 (PARK-HILL-02): WHEN parking headed downhill with a curb, the DRIVER MUST turn the front wheels into the curb or right toward the side of the road.
- **PARK-HILL-06** (strength; strength): C8 says "MUST ... until the wheel gently touches the curb"; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C8 (PARK-HILL-03): WHEN parking headed uphill with a curb, the DRIVER MUST turn the front wheels away from the curb left toward the center of the road and let the vehicle roll back a few inches until the wheel gently touches the curb.
- **PARK-CURB-05** (exception; conditions and exceptions): C13 states "MUST NOT stop" with no exception; gold adds "UNLESS ... driving a bus AND the red zone is marked for buses".
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.
  - C13 (PARK-CURB-04): WHEN at a RED CURB, the DRIVER MUST NOT stop, stand or park.
- **PARK-CURB-06** (condition; conditions and exceptions): C14 covers only "at a BLUE CURB"; gold also covers "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C14 (PARK-CURB-05): WHEN at a BLUE CURB, the DRIVER MAY ONLY park for a disabled person or someone driving a disabled person with a special placard or special license plate.

## Conflicting extracted rules (0)


## Missing gold rules (31)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-GEN-02: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
- PARK-GEN-03: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-GEN-06: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
- PARK-GEN-07: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
- PARK-GEN-08: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
- PARK-HILL-02: WHEN parking on a sloping driveway, the DRIVER MUST turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear for a manual transmission), and set the parking brake.
- PARK-CURB-04: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-01: WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-NOSTP-02: WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.
- PARK-NOSTP-03: WHEN stopping at a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.
- PARK-NOSTP-04: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT stop.
- PARK-NOSTP-05: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-01: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
- PARK-EMER-02: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST pull off the road away from all traffic if possible.
- PARK-EMER-03: WHEN the DRIVER needs to stop because of vehicle trouble AND the DRIVER cannot get completely off the road, the DRIVER MUST stop where people can see the DRIVER and the vehicle from behind.
- PARK-EMER-04: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST NOT stop just over a hill or just around a curve.
- PARK-EMER-05: WHEN the vehicle stops working on a freeway, the DRIVER MUST safely pull over to the right shoulder.
- PARK-EMER-07: WHEN the vehicle is stopped on a freeway because of an emergency or vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
- PARK-EMER-08: WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic.
- PARK-EMER-09: WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.
- PARK-EMER-10: WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.
- PARK-EMER-11: WHEN fog becomes too thick to drive safely, the DRIVER SHOULD consider pulling off the road.
- PARK-EMER-12: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
- PARK-EMER-13: WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve.
- PARK-EMER-14: WHEN driving in high winds, the DRIVER SHOULD pull over and wait for the storm to pass when it is safer to do so.
- PARK-EMER-15: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (1)

- C29 (PARK-EV-01): WHEN , the LOCAL AUTHORITIES MAY reserve parking spaces on public streets for electric vehicle charging.

## Covered gold rules (25)

- PARK-PAR-03 ← C3
- PARK-PAR-04 ← C4
- PARK-PAR-05 ← C5
- PARK-PAR-06 ← C5
- PARK-HILL-01 ← C6
- PARK-HILL-04 ← C8
- PARK-HILL-05 ← C9
- PARK-CURB-01 ← C10
- PARK-CURB-02 ← C11
- PARK-CURB-03 ← C12
- PARK-CURB-07 ← C13
- PARK-PROH-01 ← C15
- PARK-PROH-02 ← C16
- PARK-PROH-03 ← C17
- PARK-PROH-04 ← C18
- PARK-PROH-05 ← C19
- PARK-PROH-06 ← C20
- PARK-PROH-07 ← C21
- PARK-PROH-08 ← C22
- PARK-PROH-09 ← C23
- PARK-PROH-10 ← C24
- PARK-PROH-11 ← C25
- PARK-PROH-12 ← C26
- PARK-PROH-13 ← C27
- PARK-EMER-06 ← C28

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| BLUE CURB | (no gold equivalent) |
