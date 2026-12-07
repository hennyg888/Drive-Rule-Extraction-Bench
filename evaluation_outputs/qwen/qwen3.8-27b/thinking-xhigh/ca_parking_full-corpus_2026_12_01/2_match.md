# Semantic match: ca_parking_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 41 covered, 12 partial, 11 missing |
| Extracted rules (55) | 50 match, 0 conflict, 0 duplicate, 5 out of scope, 0 extra |

## Partial gold rules (12)

- **PARK-GEN-03** (condition; conditions and exceptions): C26 signals only "before pulling up to the curb" when backing straight; gold requires signalling when pulling "next to the curb or away from the curb".
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C26 (PARK-PROC-10): WHEN the DRIVER is about to back up in a straight line to the curb, the DRIVER MUST activate the turn signal before pulling up to the curb and cancel the turn signal once completed.
- **PARK-GEN-06** (action; faithfulness): C24 only says "look carefully for passing vehicles"; gold also requires checking "blind spots by looking over the right and left shoulders".
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
  - C24 (PARK-PROC-08): WHEN the DRIVER is about to exit a parked vehicle, the DRIVER MUST look carefully for passing vehicles, bicycles, and motorcycles and exit only when safe.
- **PARK-PAR-06** (condition; conditions and exceptions): C23 applies "WHEN the vehicle is parked" generally; gold applies when the driver "has finished the steps to PARALLEL PARK".
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C23 (PARK-PROC-07): WHEN the vehicle is parked, the DRIVER MUST turn off the vehicle and set the parking brake.
- **PARK-PAR-07** (strength; strength): C22 makes ending "parallel and within 18 inches" a MUST; gold says SHOULD end within 18 inches.
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C22 (PARK-PROC-06): WHEN the DRIVER is backing into the space, the DRIVER MUST begin turning the steering wheel away from the curb when the rear wheel is within 18 inches of the curb so the vehicle ends parallel and within 18 inches of the curb.
- **PARK-HILL-06** (strength; strength): C33 says MUST roll back "until the wheel gently touches the curb"; gold says SHOULD let the wheel gently touch.
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C33 (PARK-HILL-04): WHEN the DRIVER parks on a hill headed uphill, the DRIVER MUST turn the front wheels away from the curb toward the center of the road and let the vehicle roll back a few inches until the wheel gently touches the curb.
- **PARK-CURB-06** (condition; conditions and exceptions): C41 covers only "a curb is painted blue"; gold also covers "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C41 (PARK-CURB-07): WHEN a curb is painted blue, the DRIVER MAY ONLY park if the DRIVER is a disabled person or is driving a disabled person with a special placard or special license plate.
- **PARK-CURB-07** (exception; conditions and exceptions): C40 extends "UNLESS the vehicle is a bus" to standing and parking; gold bans standing or parking at red curbs without exception.
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stand or park.
  - C40 (PARK-CURB-06): WHEN a curb is painted red, the DRIVER MUST NOT stop, stand, or park, UNLESS the vehicle is a bus AND the red zone is marked for buses only.
- **PARK-PROH-10** (condition; conditions and exceptions): C51 bans "within 20 feet of a marked or unmarked crosswalk" always; gold applies 20 feet only "where no curb extension is present".
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C51 (PARK-NOP-10): WHEN the location is within 20 feet of a marked or unmarked crosswalk, or within 15 feet of a crosswalk where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle there.
- **PARK-EMER-01** (exception; conditions and exceptions): C1 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C1 (PARK-STOP-01): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or use the turn signals if the vehicle does not have emergency flashers.
- **PARK-EMER-12** (exception; conditions and exceptions): C5 says "stay in the vehicle until help arrives" with no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
  - C5 (PARK-STOP-05): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST call for emergency roadside assistance and stay in the vehicle until help arrives.
- **PARK-EMER-13** (strength; strength): C7 says SHOULD "activate the emergency flashers, and wait"; gold says MUST activate flashers and wait.
  - gold: WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve.
  - C7 (PARK-STOP-07): WHEN the fog becomes too thick to drive safely, the DRIVER SHOULD pull off the road, activate the emergency flashers, and wait for conditions to improve.
- **PARK-EMER-15** (exception; conditions and exceptions): C9 says "get back into the vehicle from the right side" without gold's exceptions "not enough space on the shoulder OR a guardrail".
  - gold: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C9 (PARK-STOP-09): WHEN the DRIVER must get out of a disabled vehicle on the freeway, the DRIVER MUST exit on the right side, away from traffic, and get back into the vehicle from the right side.

## Conflicting extracted rules (0)


## Missing gold rules (11)

- PARK-GEN-04: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-GEN-07: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
- PARK-GEN-08: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-01: WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-NOSTP-02: WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.
- PARK-NOSTP-04: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT stop.
- PARK-NOSTP-05: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-10: WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.

## Duplicates (0)

None.

## Out of scope (5)

- C10 (PARK-STOP-10): WHEN the vehicle becomes disabled on the freeway, the DRIVER MUST dial 511 from a cell phone or locate a call box for assistance. — calling for assistance is a human task, out of scope per notes
- C25 (PARK-PROC-09): WHEN the DRIVER is about to back up in a straight line to the curb, the DRIVER MUST observe traffic and check the appropriate blind spots. — straight-line backing exercise is out of scope per notes
- C27 (PARK-PROC-11): WHEN the DRIVER is about to back up in a straight line, the DRIVER MUST check the blind spots by looking in the rearview mirror and over the shoulder for approaching vehicles and pedestrians. — straight-line backing exercise is out of scope per notes
- C28 (PARK-PROC-12): WHEN the DRIVER is backing up in a straight line, the DRIVER MUST back in a straight line for three vehicle lengths while remaining within three feet of the curb. — straight-line backing exercise is out of scope per notes
- C29 (PARK-PROC-13): WHEN the DRIVER is backing up in a straight line, the DRIVER MUST back at a smooth, safe speed and adjust the steering wheel when needed to keep the vehicle straight. — straight-line backing exercise is out of scope per notes

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (41)

- PARK-GEN-01 ← C15
- PARK-GEN-02 ← C16
- PARK-PAR-01 ← C17, C18
- PARK-PAR-02 ← C19, C18
- PARK-PAR-03 ← C20
- PARK-PAR-04 ← C21
- PARK-PAR-05 ← C22
- PARK-HILL-01 ← C30
- PARK-HILL-02 ← C31
- PARK-HILL-03 ← C32
- PARK-HILL-04 ← C33
- PARK-HILL-05 ← C34
- PARK-CURB-01 ← C35
- PARK-CURB-02 ← C36
- PARK-CURB-03 ← C37, C38
- PARK-CURB-04 ← C39
- PARK-CURB-05 ← C40
- PARK-PROH-01 ← C42
- PARK-PROH-02 ← C43
- PARK-PROH-03 ← C44
- PARK-PROH-04 ← C45
- PARK-PROH-05 ← C46
- PARK-PROH-06 ← C47
- PARK-PROH-07 ← C48
- PARK-PROH-08 ← C49
- PARK-PROH-09 ← C50
- PARK-PROH-11 ← C52
- PARK-PROH-12 ← C53
- PARK-PROH-13 ← C54
- PARK-NOSTP-03 ← C55
- PARK-EMER-02 ← C2
- PARK-EMER-03 ← C3
- PARK-EMER-04 ← C4
- PARK-EMER-05 ← C8
- PARK-EMER-06 ← C6
- PARK-EMER-07 ← C6, C11
- PARK-EMER-08 ← C9
- PARK-EMER-09 ← C12
- PARK-EMER-11 ← C7
- PARK-EMER-14 ← C14
- PARK-EMER-16 ← C13

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLE LANE | (no gold equivalent) |
| BUS LANE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
