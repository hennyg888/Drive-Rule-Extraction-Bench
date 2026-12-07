# Semantic match: ca_parking_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_parking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 21 covered, 15 partial, 28 missing |
| Extracted rules (57) | 38 match, 0 conflict, 0 duplicate, 0 out of scope, 19 extra |

## Partial gold rules (15)

- **PARK-GEN-01** (exception; conditions and exceptions): C55 allows bike-lane driving only "entering or leaving that parking"; gold also excepts "entering or leaving the road" and "turning within 200 feet".
  - gold: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
  - C55 (PARK-PROC-03): WHEN parking is permitted next to a BIKE LANE AND the DRIVER is entering or leaving that parking, the DRIVER MAY ONLY drive in the BIKE LANE.
- **PARK-GEN-03** (condition; conditions and exceptions): C57 covers only "pulling away from the curb"; gold also requires signalling when "about to pull next to the curb".
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C57 (PARK-PROC-05): WHEN pulling away from the curb into traffic, the DRIVER MUST give the appropriate turn signal.
- **PARK-GEN-04** (condition; conditions and exceptions): C54 checks over the shoulder only "preparing to parallel PARK"; gold also requires it when leaving a space or pulling out from the curb.
  - gold: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
  - C54 (PARK-PROC-02): WHEN preparing to parallel PARK, the DRIVER MUST turn on the turn signal and check mirrors and over the shoulder for traffic before backing into the space.
- **PARK-GEN-06** (action; faithfulness): C52 says "check for approaching CYCLISTS and other traffic"; gold requires checking blind spots "over the right and left shoulders".
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
  - C50 (PARK-LEAVE-06): WHEN the vehicle is STOPPED or PARKED, the DRIVER MUST NOT open a door on the side open to moving traffic, UNLESS it is reasonably safe to do so AND it can be done without interfering with the movement of traffic.
  - C52 (PARK-LEAVE-08): WHEN about to open a door of a PARKED vehicle, the DRIVER MUST check for approaching CYCLISTS and other traffic.
- **PARK-GEN-07** (condition; conditions and exceptions): C47 adds "significant risk... OR engine running OR keys in ignition"; gold forbids leaving the child unattended in any case.
  - gold: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
  - C47 (PARK-LEAVE-03): WHEN a child 6 years old or younger is in the vehicle AND conditions present a significant risk to the child's health or safety OR the engine is running OR the keys are in the ignition, the DRIVER MUST NOT leave the child inside the vehicle, UNLESS the child is supervised by a person at least 12 years old.
- **PARK-GEN-08** (condition; scope): C47 covers only "child 6 years old or younger"; gold forbids leaving any "children or animals" in a hot vehicle.
  - gold: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
  - C47 (PARK-LEAVE-03): WHEN a child 6 years old or younger is in the vehicle AND conditions present a significant risk to the child's health or safety OR the engine is running OR the keys are in the ignition, the DRIVER MUST NOT leave the child inside the vehicle, UNLESS the child is supervised by a person at least 12 years old.
  - C48 (PARK-LEAVE-04): WHEN an animal is in the vehicle AND heat, cold, lack of ventilation, lack of food or water or other conditions would endanger the animal's health or well-being, the DRIVER MUST NOT leave or confine the animal in the UNATTENDED vehicle.
- **PARK-PAR-01** (strength; strength): C53 says "SHOULD find a space at least 3 feet longer"; gold says "MUST look for a space".
  - gold: WHEN about to PARALLEL PARK, the DRIVER MUST look for a space at least three feet longer than the vehicle and, once a space is found, turn on the signal to show the plan to park.
  - C53 (PARK-PROC-01): WHEN choosing a space to parallel PARK, the DRIVER SHOULD find a space at least 3 feet longer than the vehicle.
  - C54 (PARK-PROC-02): WHEN preparing to parallel PARK, the DRIVER MUST turn on the turn signal and check mirrors and over the shoulder for traffic before backing into the space.
- **PARK-PAR-06** (condition; conditions and exceptions): C45 requires stopping the engine only when "standing UNATTENDED on a HIGHWAY"; gold requires turning off the vehicle after parallel parking.
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C45 (PARK-LEAVE-01): WHEN leaving a motor vehicle standing UNATTENDED on a HIGHWAY, the DRIVER MUST first effectively set the brakes and stop the engine.
  - C46 (PARK-LEAVE-02): WHEN PARKING the vehicle, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for a manual transmission.
- **PARK-PAR-07** (strength; strength): C3 says "MUST PARK... within 18 inches of the right-hand curb"; gold says "SHOULD end with the vehicle parallel".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C3 (PARK-GEN-03): WHEN PARKING on a ROADWAY with an adjacent curb, the DRIVER MUST PARK with the right-hand wheels parallel to and within 18 inches of the right-hand curb, UNLESS signs or markings permit angle parking OR local ordinance permits PARKING on the left side of a one-way ROADWAY.
- **PARK-HILL-06** (strength; strength): C41 says "MUST... roll back slightly until... rests against the curb"; gold says wheel "SHOULD gently touch the curb".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C41 (PARK-HILL-02): WHEN PARKING headed uphill next to a curb, the DRIVER MUST turn the front wheels away from the curb, let the vehicle roll back slightly until the rear of a front wheel rests against the curb, and set the parking brake.
- **PARK-CURB-01** (exception; conditions and exceptions): C31 adds "or to deposit mail in an adjacent mailbox"; gold allows stopping only "to pick up or drop off passengers".
  - gold: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
  - C31 (PARK-CURB-04): WHEN at a WHITE CURB, the DRIVER MUST NOT STOP the vehicle longer than needed to pick up or drop off passengers or to deposit mail in an adjacent mailbox.
- **PARK-CURB-02** (exception; conditions and exceptions): C32 adds "UNLESS the vehicle displays a DISABLED PLACARD"; gold has no exception to the green-curb time limit.
  - gold: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
  - C32 (PARK-CURB-05): WHEN PARKED at a GREEN CURB, the DRIVER MUST NOT PARK longer than the time limit shown on the posted sign or painted on the curb, UNLESS the vehicle displays a DISABLED PLACARD.
  - C2 (PARK-GEN-02): WHEN a sign or curb marking limits the time a vehicle may be PARKED, the DRIVER MUST NOT PARK the vehicle longer than the posted time, UNLESS the vehicle displays a DISABLED PLACARD.
- **PARK-PROH-03** (exception; conditions and exceptions): C16 adds "OR local ordinance permits it" for driveways; gold forbids parking in front of a driveway without that exception.
  - gold: WHEN on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C16 (PARK-LOC-06): WHEN in front of a public or private driveway, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER OR an OFFICIAL TRAFFIC CONTROL DEVICE OR local ordinance permits it.
  - C17 (PARK-LOC-07): WHEN on any portion of a SIDEWALK OR where the body of the vehicle would extend over any portion of a SIDEWALK, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER OR an OFFICIAL TRAFFIC CONTROL DEVICE.
- **PARK-PROH-09** (exception; conditions and exceptions): C25 adds "UNLESS a licensed DRIVER is seated in the front seat"; gold has no such exception for fire hydrants.
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C15 (PARK-LOC-05): WHEN within 15 feet of the driveway entrance to a fire station OR on the opposite side of the street within 75 feet of that entrance where signs are posted, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS the vehicle is a clearly marked fire department vehicle OR necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER.
  - C25 (PARK-LOC-15): WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS a licensed DRIVER is seated in the front seat and can immediately move the vehicle OR the vehicle is a clearly marked fire department vehicle OR a local ordinance sets a different distance shown by signs or markings.
- **PARK-PROH-10** (exception; conditions and exceptions): C13 adds "UNLESS a local authority has marked or signed a different distance"; gold has no such exception.
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C13 (PARK-LOC-03): WHEN within 20 feet of the vehicle approach side of a marked or unmarked CROSSWALK OR within 15 feet of a CROSSWALK where a CURB EXTENSION is present, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS a local authority has marked or signed a different distance OR necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER.

## Conflicting extracted rules (0)


## Missing gold rules (28)

- PARK-GEN-02: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-PAR-02: WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.
- PARK-PAR-04: WHEN backing into a space to PARALLEL PARK, the DRIVER MUST turn the steering wheel to back into the space at about a 45-degree angle.
- PARK-PAR-05: WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.
- PARK-PROH-07: WHEN at a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT park or leave the vehicle there, UNLESS the DRIVER is driving a zero-emission vehicle.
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

## Extra (no gold equivalent) (19)

- C4 (PARK-GEN-04): WHEN PARKING on a one-way ROADWAY AND local ordinance permits left-side parking, the DRIVER MAY PARK with the left-hand wheels parallel to and within 18 inches of the left-hand curb.
- C5 (PARK-GEN-05): WHEN signs or pavement markings indicate angle parking, the DRIVER MAY ONLY PARK at an angle to the curb, within the marked space.
- C6 (PARK-GEN-06): WHEN outside a BUSINESS DISTRICT or RESIDENCE DISTRICT AND it is practicable to STOP, PARK or leave the vehicle off the ROADWAY, the DRIVER MUST NOT STOP, PARK or leave the vehicle standing on the ROADWAY, UNLESS the vehicle is so disabled that it is impossible to avoid stopping it on the ROADWAY.
- C7 (PARK-GEN-07): WHEN STOPPING, PARKING or leaving the vehicle standing on the ROADWAY outside a BUSINESS DISTRICT or RESIDENCE DISTRICT, the DRIVER MUST leave an unobstructed width of the ROADWAY opposite the vehicle for other vehicles to pass AND ensure a clear view of the vehicle from 200 feet in each direction, UNLESS the vehicle is so disabled that it is impossible to comply.
- C9 (PARK-GEN-09): WHEN leaving a vehicle on a HIGHWAY or on public or private property, the DRIVER MUST NOT abandon the vehicle.
- C10 (PARK-GEN-10): WHEN a local ordinance limits on-street parking to 72 hours, the DRIVER MUST NOT leave the vehicle PARKED on a HIGHWAY in the same location for 72 or more consecutive hours.
- C11 (PARK-LOC-01): WHEN within an INTERSECTION, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER OR an OFFICIAL TRAFFIC CONTROL DEVICE OR adjacent to a curb where local ordinance permits.
- C18 (PARK-LOC-08): WHEN alongside or opposite a street or HIGHWAY excavation or obstruction AND stopping would obstruct traffic, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER OR an OFFICIAL TRAFFIC CONTROL DEVICE.
- C20 (PARK-LOC-10): WHEN alongside curb space set aside for loading or unloading passengers of a common-carrier bus AND the space is indicated by a sign or red curb paint, the DRIVER MUST NOT STOP, STAND or PARK the vehicle, UNLESS the vehicle is such a bus OR necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER.
- C26 (PARK-LOC-16): WHEN on a railroad or rail transit track OR within 7½ feet of the nearest rail, the DRIVER MUST NOT PARK the vehicle.
- C27 (PARK-LOC-17): WHEN at a curb, ROADWAY edge or off-street parking location designated as a FIRE LANE by signs or red curb paint, the DRIVER MUST NOT STOP, PARK or leave the vehicle standing, UNLESS necessary to avoid conflict with other traffic OR in compliance with the directions of a PEACE OFFICER OR an OFFICIAL TRAFFIC CONTROL DEVICE.
- C36 (PARK-DIS-03): WHEN near a DISABLED PARKING SPACE or ACCESS AISLE, the DRIVER MUST NOT PARK the vehicle so that it obstructs, blocks or otherwise bars access to the space or ACCESS AISLE.
- C37 (PARK-DIS-04): WHEN the vehicle displays a DISABLED PLACARD AND is being used by or to transport the disabled person, the DRIVER MAY PARK without time limit in a time-limited zone or at a GREEN CURB, and at a parking meter without payment.
- C38 (PARK-DIS-05): WHEN the vehicle displays a DISABLED PLACARD AND stopping, standing or parking is prohibited to all vehicles OR the space is reserved for special types of vehicles OR parking is prohibited at that time for street cleaning or towing, the DRIVER MUST NOT PARK the vehicle there.
- C39 (PARK-DIS-06): WHEN at a parking space designated and signed for electric vehicle charging, the DRIVER MUST NOT STOP, STAND or PARK the vehicle in that space, UNLESS the vehicle is connected for electric charging.
- C44 (PARK-HILL-05): WHEN leaving the vehicle PARKED or standing UNATTENDED on a grade on a HIGHWAY, the DRIVER MUST block the wheels by turning them against the curb or by other means.
- C49 (PARK-LEAVE-05): WHEN leaving a PARKED vehicle, the DRIVER MUST NOT lock a person inside the vehicle in a way that prevents them from escaping without a key, combination or other special knowledge.
- C51 (PARK-LEAVE-07): WHEN a door on the side of the vehicle next to moving traffic is open, the DRIVER MUST NOT leave the door open longer than necessary to load or unload passengers.
- C56 (PARK-PROC-04): WHEN the vehicle is stopped, standing or PARKED on a HIGHWAY, the DRIVER MUST NOT start the vehicle moving, UNLESS the movement can be made with reasonable safety.

## Covered gold rules (21)

- PARK-PAR-03 ← C54
- PARK-HILL-01 ← C46
- PARK-HILL-02 ← C43, C46
- PARK-HILL-03 ← C40, C42
- PARK-HILL-04 ← C41
- PARK-HILL-05 ← C42
- PARK-CURB-03 ← C29
- PARK-CURB-04 ← C30
- PARK-CURB-05 ← C28
- PARK-CURB-06 ← C34, C33
- PARK-CURB-07 ← C28
- PARK-PROH-01 ← C1
- PARK-PROH-02 ← C12
- PARK-PROH-04 ← C24
- PARK-PROH-05 ← C23
- PARK-PROH-06 ← C35
- PARK-PROH-08 ← C21, C22
- PARK-PROH-11 ← C14
- PARK-PROH-12 ← C19
- PARK-PROH-13 ← C3, C8
- PARK-NOSTP-03 ← C12

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | (no gold equivalent) |
| STAND | (no gold equivalent) |
| STOP | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| CURB EXTENSION | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| PEACE OFFICER | (no gold equivalent) |
| OFFICIAL TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| BLUE CURB | (no gold equivalent) |
| DISABLED PLACARD | (no gold equivalent) |
| DISABLED PARKING SPACE | (no gold equivalent) |
| ACCESS AISLE | (no gold equivalent) |
| FIRE LANE | (no gold equivalent) |
| BIKE LANE | (no gold equivalent) |
| CYCLIST | (no gold equivalent) |
| UNATTENDED | (no gold equivalent) |
