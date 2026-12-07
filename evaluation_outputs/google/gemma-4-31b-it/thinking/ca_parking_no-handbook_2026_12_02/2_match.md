# Semantic match: ca_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 5 covered, 11 partial, 48 missing |
| Extracted rules (19) | 17 match, 0 conflict, 0 duplicate, 0 out of scope, 2 extra |

## Partial gold rules (11)

- **PARK-PAR-06** (condition; conditions and exceptions): C2 applies "WHEN leaving a parked vehicle"; gold applies when "finished the steps to PARALLEL PARK".
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C2 (PARK-GEN-02): WHEN leaving a parked vehicle, the DRIVER MUST turn off the engine and set the parking brake.
- **PARK-HILL-04** (action; faithfulness): C17 only says "turn the wheels away from the CURB"; gold adds "let the vehicle roll back a few inches".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER MUST turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches.
  - C17 (PARK-HILL-02): WHEN parking uphill next to a CURB, the DRIVER MUST turn the wheels away from the CURB.
- **PARK-CURB-01** (condition; conditions and exceptions): C12 allows stopping for "passengers or mail"; gold allows only "long enough to pick up or drop off passengers".
  - gold: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
  - C12 (PARK-CURB-02): WHEN the CURB is painted white, the DRIVER MAY ONLY stop for loading or unloading passengers or mail.
- **PARK-CURB-02** (strength; strength): C14 says "MAY park for the time limit"; gold says "MUST park only for a limited time".
  - gold: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
  - C14 (PARK-CURB-04): WHEN the CURB is painted green, the DRIVER MAY park for the time limit posted on a sign.
- **PARK-CURB-03** (condition; faithfulness): C13 omits gold's "not stop longer than the time posted", giving it only as a note.
  - gold: WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted.
  - C13 (PARK-CURB-03): WHEN the CURB is painted yellow, the DRIVER MAY ONLY stop for loading or unloading passengers or freight.
- **PARK-CURB-05** (exception; conditions and exceptions): C11 has no exception; gold adds "UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only".
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.
  - C11 (PARK-CURB-01): WHEN the CURB is painted red, the DRIVER MUST NOT stop, stand, or park.
- **PARK-CURB-06** (condition; conditions and exceptions): C15 covers only "CURB is painted blue"; gold also covers spaces "marked with the disabled person parking sign" and license plates.
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C15 (PARK-CURB-05): WHEN the CURB is painted blue, the DRIVER MUST NOT park, UNLESS the vehicle is operated by a person with a disability placard.
- **PARK-PROH-03** (exception; conditions and exceptions): C3 adds "UNLESS a sign permits it" for sidewalks; gold has no exception for parking on a sidewalk.
  - gold: WHEN on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C3 (PARK-LOC-01): WHEN the vehicle would block a SIDEWALK, the DRIVER MUST NOT stop, stand, or park, UNLESS a sign permits it.
  - C4 (PARK-LOC-02): WHEN in front of a public or private driveway, the DRIVER MUST NOT stop, stand, or park.
- **PARK-PROH-09** (condition; conditions and exceptions): C5 covers only "15 feet of a FIRE HYDRANT"; gold adds "or fire station driveway".
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C5 (PARK-LOC-03): WHEN within 15 feet of a FIRE HYDRANT, the DRIVER MUST NOT park.
- **PARK-PROH-10** (condition; conditions and exceptions): C6 says "within 20 feet of a CROSSWALK at an intersection"; gold uses 15 feet "where a curb extension is present".
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C6 (PARK-LOC-04): WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT stop, stand, or park.
- **PARK-NOSTP-02** (action; faithfulness): C9 only forbids stopping "on a railroad track"; gold also forbids "begin crossing without enough room".
  - gold: WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.
  - C9 (PARK-LOC-07): WHEN on a railroad track, the DRIVER MUST NOT stop, stand, or park.

## Conflicting extracted rules (0)


## Missing gold rules (48)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-GEN-02: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
- PARK-GEN-03: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
- PARK-GEN-04: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-GEN-06: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
- PARK-GEN-07: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
- PARK-GEN-08: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
- PARK-PAR-01: WHEN about to PARALLEL PARK, the DRIVER MUST look for a space at least three feet longer than the vehicle and, once a space is found, turn on the signal to show the plan to park.
- PARK-PAR-02: WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.
- PARK-PAR-03: WHEN stopped alongside the vehicle in front of the space in which the DRIVER intends to PARALLEL PARK, the DRIVER MUST look in the rearview mirror and over the shoulder for approaching vehicles and pedestrians before backing.
- PARK-PAR-04: WHEN backing into a space to PARALLEL PARK, the DRIVER MUST turn the steering wheel to back into the space at about a 45-degree angle.
- PARK-PAR-05: WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.
- PARK-PAR-07: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
- PARK-HILL-01: WHEN parking on a hill, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for a manual transmission.
- PARK-HILL-02: WHEN parking on a sloping driveway, the DRIVER MUST turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear for a manual transmission), and set the parking brake.
- PARK-HILL-06: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
- PARK-CURB-04: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
- PARK-PROH-01: WHEN a no-parking sign is posted, the DRIVER MUST NOT park or leave the vehicle there.
- PARK-PROH-02: WHEN on a marked or unmarked CROSSWALK, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-04: WHEN within three feet of a sidewalk ramp for disabled persons, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-05: WHEN in front of or on a curb that provides wheelchair access to a sidewalk, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-06: WHEN in the crosshatched (diagonal lines) area next to a designated disabled parking space, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-07: WHEN at a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT park or leave the vehicle there, UNLESS the DRIVER is driving a zero-emission vehicle.
- PARK-PROH-11: WHEN between a SAFETY ZONE and the curb, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-13: WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle, UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-01: WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-NOSTP-03: WHEN stopping at a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.
- PARK-NOSTP-04: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT stop.
- PARK-NOSTP-05: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-01: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
- PARK-EMER-02: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST pull off the road away from all traffic if possible.
- PARK-EMER-03: WHEN the DRIVER needs to stop because of vehicle trouble AND the DRIVER cannot get completely off the road, the DRIVER MUST stop where people can see the DRIVER and the vehicle from behind.
- PARK-EMER-04: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST NOT stop just over a hill or just around a curve.
- PARK-EMER-05: WHEN the vehicle stops working on a freeway, the DRIVER MUST safely pull over to the right shoulder.
- PARK-EMER-06: WHEN the DRIVER needs to stop on a freeway, the DRIVER MUST park completely off the pavement.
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

## Extra (no gold equivalent) (2)

- C1 (PARK-GEN-01): WHEN parking a vehicle alongside a CURB, the DRIVER MUST park the vehicle parallel to the CURB.
- C7 (PARK-LOC-05): WHEN within 15 feet of a stop sign, the DRIVER MUST NOT stop, stand, or park.

## Covered gold rules (5)

- PARK-HILL-03 ← C16, C19
- PARK-HILL-05 ← C18, C19
- PARK-CURB-07 ← C11
- PARK-PROH-08 ← C10
- PARK-PROH-12 ← C8

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| PARK | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SIDEWALK | (no gold equivalent) |
| CURB | (no gold equivalent) |
