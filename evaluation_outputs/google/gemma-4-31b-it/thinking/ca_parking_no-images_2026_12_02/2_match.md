# Semantic match: ca_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 28 covered, 10 partial, 26 missing |
| Extracted rules (44) | 38 match, 0 conflict, 0 duplicate, 5 out of scope, 1 extra |

## Partial gold rules (10)

- **PARK-GEN-03** (condition; conditions and exceptions): C11 only applies "pulling up to the curb to back up in a straight line"; gold covers any pull "next to the curb or away from the curb".
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C11 (PARK-PROC-11): WHEN pulling up to the curb to back up in a straight line, the DRIVER MUST activate the turn signal.
- **PARK-PAR-02** (action; faithfulness): C3 omits gold's "keep the signal on" while stopping alongside the vehicle in front.
  - gold: WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.
  - C3 (PARK-PROC-03): WHEN pulling up alongside the vehicle in front of the parking space, the DRIVER MUST leave about two feet between the vehicle and the vehicle next to it AND stop once the rear bumper is aligned with the front of the parking space.
- **PARK-PAR-05** (action; faithfulness): C6 only says "begin turning the steering wheel away from the curb"; gold adds "straighten out, pulling forward and backward if needed".
  - gold: WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.
  - C6 (PARK-PROC-06): WHEN the rear wheel is within 18 inches of the curb during parallel parking, the DRIVER MUST begin turning the steering wheel away from the curb.
- **PARK-PAR-07** (strength; strength): C7 says "MUST ensure the vehicle is parallel"; gold says "SHOULD end with the vehicle parallel".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C7 (PARK-PROC-07): WHEN completing a parallel park, the DRIVER MUST ensure the vehicle is parallel and within 18 inches of the curb.
- **PARK-HILL-06** (strength; strength): C17 says "MUST ... until the wheel gently touches the curb"; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C17 (PARK-HILL-04): WHEN parking headed uphill, the DRIVER MUST turn the front wheels away from the curb (left-towards the center of the road) and let the vehicle roll back a few inches until the wheel gently touches the curb.
- **PARK-CURB-02** (strength; strength): C20 says "MAY PARK for a limited time"; gold says "MUST park only for a limited time" keeping posted limits.
  - gold: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
  - C20 (PARK-CURB-02): WHEN the curb is painted green, the DRIVER MAY PARK for a limited time.
- **PARK-CURB-03** (strength; strength): C21 says "MAY load and unload"; gold says "MUST use the curb only to load and unload".
  - gold: WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted.
  - C21 (PARK-CURB-03): WHEN the curb is painted yellow, the DRIVER MAY load and unload passengers and freight.
  - C22 (PARK-CURB-04): WHEN the curb is painted yellow, the DRIVER MUST NOT STOP longer than the time posted.
- **PARK-CURB-06** (condition; conditions and exceptions): C25 covers only "curb is painted blue"; gold adds "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C25 (PARK-CURB-07): WHEN the curb is painted blue, the DRIVER MAY ONLY PARK if the driver is a disabled person or is driving a disabled person with a special placard or special license plate.
- **PARK-CURB-07** (exception; conditions and exceptions): C24 applies "UNLESS the vehicle is a bus" to standing and parking; gold "MUST NOT stand or park" has no exception.
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stand or park.
  - C24 (PARK-CURB-06): WHEN the curb is painted red, the DRIVER MUST NOT STOP, STAND, or PARK, UNLESS the vehicle is a bus and the red zone is marked for buses only.
- **PARK-PROH-10** (condition; conditions and exceptions): C35 bans "within 20 feet" of any crosswalk; gold limits 20 feet to "where no curb extension is present".
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C35 (PARK-ILLEGAL-10): WHEN within 20 feet of an unmarked or marked crosswalk OR within 15 feet of a crosswalk where a curb extension is present, the DRIVER MUST NOT PARK or leave the vehicle.

## Conflicting extracted rules (0)


## Missing gold rules (26)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-GEN-02: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
- PARK-GEN-04: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-GEN-06: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
- PARK-GEN-07: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
- PARK-GEN-08: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-02: WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.
- PARK-NOSTP-04: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT stop.
- PARK-NOSTP-05: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-01: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
- PARK-EMER-02: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST pull off the road away from all traffic if possible.
- PARK-EMER-03: WHEN the DRIVER needs to stop because of vehicle trouble AND the DRIVER cannot get completely off the road, the DRIVER MUST stop where people can see the DRIVER and the vehicle from behind.
- PARK-EMER-04: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST NOT stop just over a hill or just around a curve.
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

## Out of scope (5)

- C10 (PARK-PROC-10): WHEN preparing to back up in a straight line, the DRIVER MUST observe traffic AND check appropriate blind spots. — straight-line backing exercise, out of scope per scope notes
- C12 (PARK-PROC-12): WHEN before backing up in a straight line, the DRIVER MUST look in the rearview mirror and over the shoulder for approaching vehicles and pedestrians. — straight-line backing exercise, out of scope per scope notes
- C13 (PARK-PROC-13): WHEN backing up in a straight line, the DRIVER MUST back for three vehicle lengths while remaining within three feet of the curb. — straight-line backing exercise, out of scope per scope notes
- C42 (PARK-GEN-04): WHEN there is a limit line before a crosswalk, the DRIVER MUST STOP at the limit line and allow pedestrians to cross the street. — stopping at a limit line for pedestrians is a right-of-way stop, out of scope
- C44 (PARK-GEN-06): WHEN at a safety zone, the DRIVER MUST NOT drive through a safety zone. — about driving through a safety zone, not parking or stopping

## Extra (no gold equivalent) (1)

- C9 (PARK-PROC-09): WHEN exiting the vehicle after parallel parking, the DRIVER MUST look carefully for passing vehicles, bicycles, and motorcycles AND exit when safe.

## Covered gold rules (28)

- PARK-PAR-01 ← C1, C2
- PARK-PAR-03 ← C4
- PARK-PAR-04 ← C5
- PARK-PAR-06 ← C8
- PARK-HILL-01 ← C14
- PARK-HILL-02 ← C15
- PARK-HILL-03 ← C16
- PARK-HILL-04 ← C17
- PARK-HILL-05 ← C18
- PARK-CURB-01 ← C19
- PARK-CURB-04 ← C23
- PARK-CURB-05 ← C24
- PARK-PROH-01 ← C26
- PARK-PROH-02 ← C27
- PARK-PROH-03 ← C28
- PARK-PROH-04 ← C29
- PARK-PROH-05 ← C30
- PARK-PROH-06 ← C31
- PARK-PROH-07 ← C32
- PARK-PROH-08 ← C33
- PARK-PROH-09 ← C34
- PARK-PROH-11 ← C36
- PARK-PROH-12 ← C37
- PARK-PROH-13 ← C38
- PARK-NOSTP-01 ← C41
- PARK-NOSTP-03 ← C43
- PARK-EMER-05 ← C40
- PARK-EMER-06 ← C39

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| PARK | (no gold equivalent) |
| ZERO-EMISSION VEHICLE | (no gold equivalent) |
