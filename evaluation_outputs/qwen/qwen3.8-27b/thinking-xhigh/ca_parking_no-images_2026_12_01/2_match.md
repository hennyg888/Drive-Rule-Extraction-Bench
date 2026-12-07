# Semantic match: ca_parking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 41 covered, 6 partial, 17 missing |
| Extracted rules (54) | 51 match, 0 conflict, 0 duplicate, 1 out of scope, 2 extra |

## Partial gold rules (6)

- **PARK-CURB-06** (condition; conditions and exceptions): C32 covers only "a blue curb"; gold also includes "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C32 (PARK-CURB-07): WHEN parking at a blue curb, the DRIVER MAY ONLY park when a disabled person is in the vehicle OR when the DRIVER is driving a disabled person with a special placard OR special license plate.
- **PARK-CURB-07** (exception; conditions and exceptions): C31 applies "UNLESS the DRIVER is in a bus" to standing and parking; gold "MUST NOT stand or park" has no exception.
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stand or park.
  - C31 (PARK-CURB-06): WHEN at a red curb OR red zone, the DRIVER MUST NOT stop, stand, or park UNLESS the DRIVER is in a bus AND the red zone is marked for buses only.
- **PARK-EMER-01** (exception; conditions and exceptions): C1 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C1 (PARK-TRB-01): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers or use the turn signals when emergency flashers are not available.
- **PARK-EMER-12** (exception; conditions and exceptions): C5 says "stay in the vehicle until help arrives" with no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
  - C5 (PARK-TRB-05): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST call for emergency roadside assistance and stay in the vehicle until help arrives.
- **PARK-EMER-13** (strength; strength): C54 says "SHOULD ... activate the emergency flashers, and wait"; gold says "MUST activate the emergency flashers and wait".
  - gold: WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve.
  - C54 (PARK-WEA-02): WHEN the fog becomes too thick to drive safely, the DRIVER SHOULD pull off the road, activate the emergency flashers, and wait for conditions to improve.
- **PARK-EMER-15** (exception; conditions and exceptions): C50 has no exceptions; gold adds "UNLESS there is not enough space on the shoulder OR there is a guardrail" etc.
  - gold: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C50 (PARK-FRE-05): WHEN the vehicle stops working on a freeway AND the DRIVER has exited the vehicle, the DRIVER MUST return to the vehicle as soon as possible and get back in from the right side away from traffic.

## Conflicting extracted rules (0)


## Missing gold rules (17)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-GEN-02: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
- PARK-GEN-03: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
- PARK-GEN-04: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-GEN-06: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
- PARK-GEN-07: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
- PARK-GEN-08: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-01: WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-NOSTP-02: WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.
- PARK-NOSTP-03: WHEN stopping at a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.
- PARK-NOSTP-04: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT stop.
- PARK-NOSTP-05: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-10: WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (1)

- C49 (PARK-FRE-04): WHEN the vehicle stops working on a freeway, the DRIVER MUST dial 511 from a cell phone OR locate a call box for assistance. — calling for roadside assistance is out of scope per scope notes

## Extra (no gold equivalent) (2)

- C18 (PARK-PAR-13): WHEN parallel parking is complete AND before exiting the vehicle, the DRIVER MUST look carefully for passing vehicles, bicycles, and motorcycles.
- C19 (PARK-PAR-14): WHEN parallel parking is complete AND the DRIVER is exiting the vehicle, the DRIVER MUST exit only when safe.

## Covered gold rules (41)

- PARK-PAR-01 ← C6, C7
- PARK-PAR-02 ← C8, C9, C10, C11
- PARK-PAR-03 ← C12
- PARK-PAR-04 ← C13
- PARK-PAR-05 ← C14, C15
- PARK-PAR-06 ← C17
- PARK-PAR-07 ← C16
- PARK-HILL-01 ← C20
- PARK-HILL-02 ← C21, C20
- PARK-HILL-03 ← C22
- PARK-HILL-04 ← C23
- PARK-HILL-05 ← C25
- PARK-HILL-06 ← C24
- PARK-CURB-01 ← C26
- PARK-CURB-02 ← C27
- PARK-CURB-03 ← C28, C29
- PARK-CURB-04 ← C30
- PARK-CURB-05 ← C31
- PARK-PROH-01 ← C33
- PARK-PROH-02 ← C34
- PARK-PROH-03 ← C35
- PARK-PROH-04 ← C36
- PARK-PROH-05 ← C37
- PARK-PROH-06 ← C38
- PARK-PROH-07 ← C39
- PARK-PROH-08 ← C40
- PARK-PROH-09 ← C41
- PARK-PROH-10 ← C42
- PARK-PROH-11 ← C43
- PARK-PROH-12 ← C44
- PARK-PROH-13 ← C45
- PARK-EMER-02 ← C2
- PARK-EMER-03 ← C3
- PARK-EMER-04 ← C4
- PARK-EMER-05 ← C47
- PARK-EMER-06 ← C46
- PARK-EMER-07 ← C51, C46
- PARK-EMER-08 ← C48
- PARK-EMER-09 ← C52
- PARK-EMER-11 ← C54
- PARK-EMER-14 ← C53

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
