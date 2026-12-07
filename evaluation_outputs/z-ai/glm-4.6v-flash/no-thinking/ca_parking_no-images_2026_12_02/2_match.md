# Semantic match: ca_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 15 covered, 3 partial, 46 missing |
| Extracted rules (24) | 16 match, 0 conflict, 1 duplicate, 1 out of scope, 6 extra |

## Partial gold rules (3)

- **PARK-CURB-04** (condition; faithfulness): C20 only implies staying via "UNLESS ... noncommercial and the driver does not stay"; gold states "MUST usually stay with the vehicle".
  - gold: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
  - C20 (PARK-ALLOWED-01): WHEN in a yellow zone, the DRIVER MUST load and unload passengers and freight UNLESS the time posted is exceeded or the vehicle is noncommercial and the driver does not stay with the vehicle.
- **PARK-CURB-06** (exception; conditions and exceptions): C17 excepts only "driving a disabled person"; gold also excepts when "the DRIVER is a disabled person".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C17 (PARK-ILLEGAL-17): WHEN in a space designated for disabled parking, the DRIVER MUST NOT stop or park UNLESS driving a disabled person with a special placard or special license plate.
- **PARK-PROH-10** (condition; conditions and exceptions): C10 bans "within 20 feet" of any crosswalk; gold limits 20 feet to "where no curb extension is present".
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C10 (PARK-ILLEGAL-10): WHEN within 20 feet of an unmarked or marked crosswalk, or within 15 feet of a crosswalk where a curb extension is present, the DRIVER MUST NOT stop or park.

## Conflicting extracted rules (0)


## Missing gold rules (46)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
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
- PARK-PAR-06: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
- PARK-PAR-07: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
- PARK-HILL-01: WHEN parking on a hill, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for a manual transmission.
- PARK-HILL-02: WHEN parking on a sloping driveway, the DRIVER MUST turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear for a manual transmission), and set the parking brake.
- PARK-HILL-03: WHEN parking headed downhill, the DRIVER MUST turn the front wheels into the curb or right toward the side of the road.
- PARK-HILL-04: WHEN parking headed uphill AND there is a curb, the DRIVER MUST turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches.
- PARK-HILL-05: WHEN parking headed uphill or downhill AND there is no curb, the DRIVER MUST turn the wheels to the right so the vehicle will roll away from the center of the road if the brakes fail.
- PARK-HILL-06: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
- PARK-CURB-01: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
- PARK-CURB-02: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
- PARK-CURB-05: WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.
- PARK-CURB-07: WHEN at a red painted curb, the DRIVER MUST NOT stand or park.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-01: WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-NOSTP-02: WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.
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

## Duplicates (1)

- C23 (PARK-ALLOWED-04): WHEN driving a disabled person with a special placard or special license plate, the DRIVER MAY stop or park. — repeats C17's exception for driving a disabled person with placard

## Out of scope (1)

- C21 (PARK-ALLOWED-02): WHEN interfering with a funeral procession, the DRIVER MUST not interfere. — about funeral processions, not parking or stopping a vehicle

## Extra (no gold equivalent) (6)

- C14 (PARK-ILLEGAL-14): WHEN stopped, parked, or left standing on a freeway for more than four hours, the DRIVER MUST NOT stop or park.
- C15 (PARK-ILLEGAL-15): WHEN in a safety zone, the DRIVER MUST NOT stop or park.
- C18 (PARK-ILLEGAL-18): WHEN on a NEV route, the DRIVER MUST NOT stop or park UNLESS driving a NEV.
- C19 (PARK-ILLEGAL-19): WHEN in a lane marked with a diamond-shaped sign indicating a hazardous load, the DRIVER MUST NOT stop or park.
- C22 (PARK-ALLOWED-03): WHEN crossing a median in a bus-only lane, the DRIVER MAY cross.
- C24 (PARK-ALLOWED-05): WHEN driving a NEV, the DRIVER MAY stop or park.

## Covered gold rules (15)

- PARK-GEN-02 ← C16
- PARK-CURB-03 ← C20
- PARK-PROH-01 ← C1
- PARK-PROH-02 ← C2
- PARK-PROH-03 ← C3
- PARK-PROH-04 ← C4
- PARK-PROH-05 ← C5
- PARK-PROH-06 ← C6
- PARK-PROH-07 ← C7
- PARK-PROH-08 ← C8
- PARK-PROH-09 ← C9
- PARK-PROH-11 ← C11
- PARK-PROH-12 ← C12
- PARK-PROH-13 ← C13
- PARK-NOSTP-03 ← C2

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| NO ZONE | (no gold equivalent) |
| SLOW-MOVING VEHICLE | (no gold equivalent) |
