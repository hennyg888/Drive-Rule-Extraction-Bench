# Semantic match: ca_parking_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 6 covered, 6 partial, 52 missing |
| Extracted rules (33) | 11 match, 2 conflict, 0 duplicate, 0 out of scope, 20 extra |

## Partial gold rules (6)

- **PARK-GEN-02** (action; faithfulness): C26 says only "MUST NOT park" in the bus lane; gold says "MUST NOT stop, park, or leave the vehicle".
  - gold: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
  - C26 (PARK-MARK-11): WHEN a lane is marked or signed as a bus lane, the DRIVER MUST NOT park a VEHICLE in the bus lane.
- **PARK-HILL-01** (action; faithfulness): C30 allows "parking brake and/or placing the transmission in park"; gold requires both "set the parking brake and leave the vehicle in park".
  - gold: WHEN parking on a hill, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for a manual transmission.
  - C30 (PARK-HILL-01): WHEN the DRIVER parks a VEHICLE on a public HIGHWAY, the DRIVER MUST ensure that the VEHICLE is secure from movement by applying the parking brake and/or placing the transmission in park or in a gear that holds the VEHICLE.
- **PARK-CURB-05** (exception; conditions and exceptions): C16 has no exception; gold adds "UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only".
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.
  - C16 (PARK-MARK-01): WHEN a CURB is marked red, the DRIVER MUST NOT park or STOP or STAND a VEHICLE at the CURB.
- **PARK-CURB-06** (exception; conditions and exceptions): C19/C24 allow any vehicle "displays a valid disabled parking placard"; gold also requires "a disabled person or is driving a disabled person".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C19 (PARK-MARK-04): WHEN a CURB is marked blue, the DRIVER MAY ONLY park a VEHICLE at the CURB if the VEHICLE displays a valid disabled parking placard or license plate.
  - C24 (PARK-MARK-09): WHEN a parking space is marked for a disabled person, the DRIVER MAY ONLY park a VEHICLE in that space if the VEHICLE displays a valid disabled parking placard or license plate.
- **PARK-PROH-09** (condition; conditions and exceptions): C7 applies only "within 15 feet of a FIRE HYDRANT in a BUSINESS DISTRICT"; gold applies everywhere and to "fire station driveway".
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C7 (PARK-DIST-03): WHEN a VEHICLE is within 15 feet of a FIRE HYDRANT in a BUSINESS DISTRICT, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on a HIGHWAY.
- **PARK-PROH-10** (condition; conditions and exceptions): C6 uses "within 30 feet" of crosswalks at intersections; gold says "within 20 feet" or 15 feet with a curb extension.
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C6 (PARK-DIST-02): WHEN a VEHICLE is within 30 feet of either end of a CROSSWALK at an INTERSECTION OR within 20 feet of either end of a CROSSWALK at a private driveway or ALLEY, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on a HIGHWAY.

## Conflicting extracted rules (2)

- **C18 (PARK-MARK-03): WHEN a CURB is marked green, the DRIVER MAY ONLY stop or park a VEHICLE at the CURB to load or unload persons or merchandise.** (action; faithfulness): C18 says green curb "MAY ONLY stop or park ... to load or unload"; gold says "park only for a limited time".
  - gold PARK-CURB-02: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
- **C31 (PARK-HILL-02): WHEN the DRIVER parks a VEHICLE on a grade, the DRIVER MUST turn the wheels toward the CURB if the VEHICLE is on the right-hand side of the roadway and away from the CURB if the VEHICLE is on the left-hand side of a divided highway.** (action; scope): C31 says on a grade "turn the wheels toward the CURB"; gold uphill with curb says "turn the front wheels away from the curb".
  - gold PARK-HILL-04: WHEN parking headed uphill AND there is a curb, the DRIVER MUST turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches.

## Missing gold rules (52)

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
- PARK-HILL-02: WHEN parking on a sloping driveway, the DRIVER MUST turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear for a manual transmission), and set the parking brake.
- PARK-HILL-04: WHEN parking headed uphill AND there is a curb, the DRIVER MUST turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches.
- PARK-HILL-05: WHEN parking headed uphill or downhill AND there is no curb, the DRIVER MUST turn the wheels to the right so the vehicle will roll away from the center of the road if the brakes fail.
- PARK-HILL-06: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
- PARK-CURB-01: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
- PARK-CURB-02: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
- PARK-CURB-04: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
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

## Extra (no gold equivalent) (20)

- C1 (PARK-GEN-01): WHEN a VEHICLE is not in a LAWFUL PARKING PLACE, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on a HIGHWAY.
- C2 (PARK-GEN-02): WHEN the DRIVER leaves a PARKED VEHICLE standing unattended on a HIGHWAY, the DRIVER MUST leave the PARKED VEHICLE in a LAWFUL PARKING PLACE.
- C3 (PARK-GEN-03): WHEN the DRIVER parks a VEHICLE on a public HIGHWAY, the DRIVER MUST park the VEHICLE so that it does not obstruct traffic.
- C4 (PARK-SIDE-01): WHEN a VEHICLE is standing or parked on the side of a public HIGHWAY, the DRIVER MUST park the VEHICLE parallel to and as close as practicable to the CURB on the right-hand side of the roadway or as close to the right-hand edge of the roadway as possible.
- C5 (PARK-DIST-01): WHEN a VEHICLE is within 20 feet of the center of an INTERSECTION, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on a HIGHWAY or its right-of-way.
- C8 (PARK-DIST-04): WHEN a VEHICLE is within 20 feet of a RAILROAD CROSSING, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on a HIGHWAY.
- C10 (PARK-BIZ-01): WHEN a VEHICLE is in a BUSINESS DISTRICT AND a VEHICLE is on a SIDEWALK OR between a CURB and a SIDEWALK OR so close to a CURB that a VEHICLE of less than the maximum dimension permitted by law is not able to pass on the opposite side, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on the HIGHWAY.
- C11 (PARK-BIZ-02): WHEN a VEHICLE is in a BUSINESS DISTRICT AND a VEHICLE is opposite a private or public driveway, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on the HIGHWAY.
- C12 (PARK-BIZ-03): WHEN a VEHICLE is in a BUSINESS DISTRICT AND a VEHICLE is opposite a street or highway entrance, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on the HIGHWAY.
- C13 (PARK-BIZ-04): WHEN a VEHICLE is in a BUSINESS DISTRICT AND a VEHICLE is on a street or HIGHWAY between intersections where two or more vehicles are parked opposite each other, the DRIVER MUST NOT park the VEHICLE.
- C14 (PARK-BIZ-05): WHEN a VEHICLE is in a BUSINESS DISTRICT AND a VEHICLE is on a street or HIGHWAY between intersections where two or more vehicles are stopped opposite each other, the DRIVER MUST NOT STOP or STAND the VEHICLE.
- C15 (PARK-ALLE-01): WHEN a VEHICLE is on an ALLEY of less than 22 feet width, the DRIVER MUST NOT park or STOP or STAND the VEHICLE on the ALLEY.
- C21 (PARK-MARK-06): WHEN a sign posted to prohibit stopping is visible, the DRIVER MUST NOT park or STOP or STAND a VEHICLE at the sign.
- C22 (PARK-MARK-07): WHEN a sign posted to prohibit standing is visible, the DRIVER MUST NOT park or STAND a VEHICLE at the sign.
- C25 (PARK-MARK-10): WHEN a lane is marked as a bicycle lane, the DRIVER MUST NOT park a VEHICLE in the bicycle lane.
- C27 (PARK-MARK-12): WHEN a lane is marked or signed as a carpool lane AND the carpool lane is not open to all traffic, the DRIVER MUST NOT park a VEHICLE in the carpool lane.
- C28 (PARK-MARK-13): WHEN a parking meter is present and requires payment, the DRIVER MUST pay the amount required by the meter before parking at the meter.
- C29 (PARK-MARK-14): WHEN a marking on the roadway indicates that parking or stopping or standing is prohibited, the DRIVER MUST NOT park or STOP or STAND a VEHICLE at the marking.
- C32 (PARK-LEAVE-01): WHEN the DRIVER leaves a PARKED VEHICLE on a public HIGHWAY, the DRIVER MUST leave the PARKED VEHICLE with its front and rear turn signal indicators illuminated in the direction in which the VEHICLE is parked.
- C33 (PARK-LEAVE-02): WHEN the DRIVER parks a VEHICLE on a public HIGHWAY, the DRIVER MUST ensure that the VEHICLE is registered and displays current license plates.

## Covered gold rules (6)

- PARK-HILL-03 ← C31
- PARK-CURB-03 ← C17, C23
- PARK-CURB-07 ← C16
- PARK-PROH-01 ← C20
- PARK-PROH-02 ← C9
- PARK-NOSTP-03 ← C9

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| PARKED VEHICLE | (no gold equivalent) |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| LAWFUL PARKING PLACE | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| CURB | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| FIRE HYDRANT | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| ALLEY | (no gold equivalent) |
