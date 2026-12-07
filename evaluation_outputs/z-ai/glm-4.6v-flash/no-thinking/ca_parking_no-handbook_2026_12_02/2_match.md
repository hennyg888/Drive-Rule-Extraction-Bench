# Semantic match: ca_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 0 covered, 3 partial, 61 missing |
| Extracted rules (15) | 4 match, 1 conflict, 0 duplicate, 0 out of scope, 10 extra |

## Partial gold rules (3)

- **PARK-CURB-06** (exception; conditions and exceptions): C10 bans everyone "in a DISABLED PARKING SPACE"; gold adds "UNLESS the DRIVER is a disabled person... special placard or special license plate".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C10 (PARK-PROHIB-10): WHEN in a DISABLED PARKING SPACE, the DRIVER MUST NOT stop, stand, or park.
  - C11 (PARK-PERMIT-11): WHEN using a DISABLED PARKING SPACE, the DRIVER MUST have a valid disability permit displayed.
- **PARK-PROH-09** (condition; conditions and exceptions): C3 says "within 20 feet of a FIRE HYDRANT"; gold says "within 15 feet of a fire hydrant or fire station driveway".
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C3 (PARK-PROHIB-03): WHEN within 20 feet of a FIRE HYDRANT, the DRIVER MUST NOT stop, stand, or park.
- **PARK-PROH-10** (condition; conditions and exceptions): C2 says "within 15 feet" always; gold says "within 20 feet" where no curb extension is present.
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C2 (PARK-PROHIB-02): WHEN within 15 feet of a CROSSED WALK, the DRIVER MUST NOT stop, stand, or park.

## Conflicting extracted rules (1)

- **C13 (PARK-ADVICE-13): WHEN parking on a hill, the DRIVER SHOULD turn wheels towards the curb.** (action; scope): C13 says turn wheels "towards the curb" on any hill; gold says uphill with curb "turn the front wheels away from the curb".
  - gold PARK-HILL-04: WHEN parking headed uphill AND there is a curb, the DRIVER MUST turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches.

## Missing gold rules (61)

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
- PARK-CURB-03: WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted.
- PARK-CURB-04: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
- PARK-CURB-05: WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.
- PARK-CURB-07: WHEN at a red painted curb, the DRIVER MUST NOT stand or park.
- PARK-PROH-01: WHEN a no-parking sign is posted, the DRIVER MUST NOT park or leave the vehicle there.
- PARK-PROH-02: WHEN on a marked or unmarked CROSSWALK, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-03: WHEN on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-04: WHEN within three feet of a sidewalk ramp for disabled persons, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-05: WHEN in front of or on a curb that provides wheelchair access to a sidewalk, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-06: WHEN in the crosshatched (diagonal lines) area next to a designated disabled parking space, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-07: WHEN at a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT park or leave the vehicle there, UNLESS the DRIVER is driving a zero-emission vehicle.
- PARK-PROH-08: WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave the vehicle, UNLESS signs permit it.
- PARK-PROH-11: WHEN between a SAFETY ZONE and the curb, the DRIVER MUST NOT park or leave the vehicle.
- PARK-PROH-12: WHEN next to a vehicle already parked at the curb, the DRIVER MUST NOT double park or leave the vehicle double parked.
- PARK-PROH-13: WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle, UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.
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

## Extra (no gold equivalent) (10)

- C1 (PARK-PROHIB-01): WHEN on the shoulder of a HIGHWAY, the DRIVER MUST NOT stop, stand, or park.
- C4 (PARK-PROHIB-04): WHEN within 50 feet of a RAILROAD CROSSING, the DRIVER MUST NOT stop, stand, or park.
- C5 (PARK-PROHIB-05): WHEN within 30 feet of a SCHOOL ZONE, the DRIVER MUST NOT stop, stand, or park.
- C6 (PARK-PROHIB-06): WHEN within 10 feet of a BUS STOP, the DRIVER MUST NOT stop, stand, or park.
- C7 (PARK-PROHIB-07): WHEN within 3 feet of a BICYCLE LANE, the DRIVER MUST NOT stop, stand, or park.
- C8 (PARK-PROHIB-08): WHEN in a FIRE LANE, the DRIVER MUST NOT stop, stand, or park.
- C9 (PARK-PROHIB-09): WHEN in a LOADING ZONE, the DRIVER MUST NOT stop, stand, or park.
- C12 (PARK-ADVICE-12): WHEN on a hill, the DRIVER SHOULD NOT park.
- C14 (PARK-ADVICE-14): WHEN parking on a hill, the DRIVER SHOULD engage the parking brake.
- C15 (PARK-ADVICE-15): WHEN parking on a hill, the DRIVER SHOULD place chocks under tires.

## Covered gold rules (0)

None.

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| STOPPING | (no gold equivalent) |
| STANDING | (no gold equivalent) |
| PARKING | (no gold equivalent) |
