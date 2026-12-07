# Semantic match: ca_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 21 covered, 17 partial, 26 missing |
| Extracted rules (66) | 38 match, 0 conflict, 1 duplicate, 0 out of scope, 27 extra |

## Partial gold rules (17)

- **PARK-GEN-02** (exception; conditions and exceptions): C34 adds "UNLESS operating a vehicle authorized to stop there for transit service"; gold has no exception.
  - gold: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
  - C34 (PARK-RES-06): WHEN in a portion of a HIGHWAY designated for the exclusive use of public transit buses, the DRIVER MUST NOT STOP, UNLESS operating a vehicle authorized to stop there for transit service.
- **PARK-GEN-04** (condition; conditions and exceptions): C46 applies only "about to reverse into a parallel parking space"; gold also covers leaving a parking space and pulling out from the curb.
  - gold: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
  - C46 (PARK-MAN-03): WHEN about to reverse into a parallel parking space, the DRIVER MUST check the mirrors and look over the shoulder for approaching traffic and other road users before backing.
- **PARK-GEN-07** (condition; conditions and exceptions): C65 applies only when "significant risk... engine is running... keys in the ignition"; gold applies whenever leaving a child six or younger.
  - gold: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
  - C65 (PARK-LEAV-06): WHEN conditions present a significant risk to the child's health or safety OR the engine is running OR the keys are in the ignition, the DRIVER responsible for a child aged 6 or younger MUST NOT leave the child in the motor vehicle without supervision by a person aged at least 12.
- **PARK-GEN-08** (condition; scope): C66 covers animals; children only via C65's "child aged 6 or younger" with supervision exception; gold says "children or animals" in a hot vehicle.
  - gold: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
  - C65 (PARK-LEAV-06): WHEN conditions present a significant risk to the child's health or safety OR the engine is running OR the keys are in the ignition, the DRIVER responsible for a child aged 6 or younger MUST NOT leave the child in the motor vehicle without supervision by a person aged at least 12.
  - C66 (PARK-LEAV-07): WHEN heat, cold, inadequate ventilation, lack of food or water, or other circumstances in an unattended motor vehicle could reasonably be expected to cause an animal suffering, disability, or death, the DRIVER MUST NOT leave or confine an animal in the unattended vehicle.
- **PARK-PAR-02** (action; faithfulness): C45 says pull alongside "about 2 feet" and stop aligned but omits gold's "keep the signal on".
  - gold: WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.
  - C45 (PARK-MAN-02): WHEN preparing to back into a parallel parking space behind a parked vehicle, the DRIVER MUST pull alongside that vehicle with about 2 feet of separation and stop with the rear bumpers aligned.
- **PARK-PAR-05** (condition; conditions and exceptions): C47 says "then steer away from the curb" without gold's trigger "rear wheel is within 18 inches of the curb".
  - gold: WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.
  - C47 (PARK-MAN-04): WHEN backing into a parallel space from beside the vehicle in front, the DRIVER MUST back slowly toward the curb at about a 45-degree angle, then steer away from the curb to bring the front into the space and straighten the vehicle parallel to the curb.
- **PARK-PAR-07** (strength; strength): C39 says "MUST... parallel to and within 18 inches"; gold says "SHOULD end with the vehicle parallel... within 18 inches".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C39 (PARK-POS-01): WHEN stopping or parking along a curb on a two-way ROADWAY, the DRIVER of a vehicle other than a motorcycle MUST face in the direction of traffic with the right-hand wheels parallel to and within 18 inches of the right-hand curb, UNLESS angle parking or another parking position is specifically authorized there.
- **PARK-HILL-06** (strength; strength): C51 says "MUST... until the curb-side front wheel gently touches"; gold says "SHOULD let the front wheel gently touch the curb".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C51 (PARK-HILL-03): WHEN parking facing uphill beside a curb, the DRIVER MUST turn the front wheels away from the curb and let the vehicle roll back a few inches until the curb-side front wheel gently touches the curb.
- **PARK-CURB-01** (condition; conditions and exceptions): C23 limits to "during the hours the restriction applies" and adds mail; gold applies at any white curb.
  - gold: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
  - C23 (PARK-CURB-05): WHEN at a white curb during the hours the restriction applies, the DRIVER MAY ONLY stop for as long as necessary to pick up or drop off passengers or to deposit mail in an adjacent mailbox.
- **PARK-CURB-02** (exception; conditions and exceptions): C24 adds "UNLESS a DISABLED PARKING CREDENTIAL is lawfully displayed"; gold has no exception.
  - gold: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
  - C24 (PARK-CURB-06): WHEN parking at a green curb or other time-limited parking space while the restriction is in effect, the DRIVER MUST NOT remain longer than the time indicated on the curb or sign, UNLESS a DISABLED PARKING CREDENTIAL is lawfully displayed and the time-limit exemption applies.
- **PARK-CURB-03** (condition; conditions and exceptions): C25 limits to "during the hours the restriction applies"; gold applies at any yellow curb.
  - gold: WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted.
  - C25 (PARK-CURB-07): WHEN at a yellow curb during the hours the restriction applies, the DRIVER MAY ONLY stop to load or unload passengers or freight as authorized there and for no longer than the permitted time.
- **PARK-PROH-02** (exception; conditions and exceptions): C2 adds "UNLESS the CROSSWALK is unmarked AND... bus or taxicab"; gold has no exception.
  - gold: WHEN on a marked or unmarked CROSSWALK, the DRIVER MUST NOT park or leave the vehicle.
  - C2 (PARK-LOC-02): WHEN on a CROSSWALK, the DRIVER MUST NOT STOP, UNLESS the CROSSWALK is unmarked AND the vehicle is a common-carrier bus or taxicab stopping to load or unload passengers as authorized by city ordinance.
- **PARK-PROH-03** (exception; conditions and exceptions): C4/C5 add exceptions for "electric cart" and buses/taxis or "driveway parking permit"; gold has none.
  - gold: WHEN on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C4 (PARK-LOC-04): WHEN the vehicle would occupy any portion of a sidewalk OR the body of the vehicle would extend over any portion of a sidewalk, the DRIVER MUST NOT STOP, UNLESS the vehicle is an electric cart authorized there by local ordinance.
  - C5 (PARK-LOC-05): WHEN in front of a public or private driveway, the DRIVER MUST NOT STOP, UNLESS a common-carrier bus, schoolbus, or taxicab is loading or unloading passengers as authorized by local ordinance OR a local driveway parking permit authorizes the vehicle to park at that private driveway.
- **PARK-PROH-08** (exception; conditions and exceptions): C12 lacks gold's "UNLESS signs permit it" for tunnels and adds maintenance exceptions; gold has only the signs exception.
  - gold: WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave the vehicle, UNLESS signs permit it.
  - C12 (PARK-LOC-12): WHEN in a highway tube or tunnel, the DRIVER MUST NOT STOP, UNLESS the vehicle is being used by the authority in charge to repair, maintain, or inspect the facility.
  - C13 (PARK-LOC-13): WHEN on a bridge, the DRIVER MUST NOT STOP, UNLESS parking is authorized there by the authority having jurisdiction OR a common-carrier bus is loading or unloading passengers at a signed SAFETY ZONE OR the vehicle is being used by the authority in charge to repair, maintain, or inspect the bridge.
- **PARK-PROH-09** (exception; conditions and exceptions): C16 adds "UNLESS a licensed driver is seated in the front seat" and others; gold has no exception.
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C16 (PARK-FIRE-01): WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT STOP, UNLESS a licensed driver is seated in the front seat and can immediately move the vehicle if necessary OR a locally adopted shorter clearance permits the stop OR the vehicle is owned or operated by a fire department and clearly marked as a fire department vehicle.
  - C17 (PARK-FIRE-02): WHEN within 15 feet of the driveway entrance to a fire station, the DRIVER MUST NOT STOP, UNLESS the vehicle is owned or operated by a fire department and clearly marked as a fire department vehicle.
- **PARK-PROH-10** (exception; conditions and exceptions): C3 adds exceptions for local distances, commercial loading, bicycles; gold has none.
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C3 (PARK-LOC-03): WHEN on the vehicle approach side within 20 feet of a CROSSWALK without a CURB EXTENSION OR on the vehicle approach side within 15 feet of a CROSSWALK with a CURB EXTENSION, the DRIVER MUST NOT STOP, UNLESS a different locally established distance indicated by paint or a sign allows the stop OR the vehicle is engaged in commercial loading or unloading specifically permitted there by local markings or signs OR the vehicle is a bicycle or motorized scooter for which the locality permits parking there.
- **PARK-PROH-12** (exception; conditions and exceptions): C10 adds "UNLESS driving a schoolbus stopped to load or unload pupils"; gold has no exception.
  - gold: WHEN next to a vehicle already parked at the curb, the DRIVER MUST NOT double park or leave the vehicle double parked.
  - C10 (PARK-LOC-10): WHEN on the ROADWAY side of a vehicle stopped, standing, or parked at the curb or edge of a HIGHWAY, the DRIVER MUST NOT STOP, UNLESS driving a schoolbus stopped to load or unload pupils in a business or residence district with a speed limit of 25 miles per hour or less.

## Conflicting extracted rules (0)


## Missing gold rules (26)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-GEN-03: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-PAR-06: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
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

## Duplicates (1)

- C7 (PARK-LOC-07): WHEN within 3 feet of a sidewalk access ramp designated by a sign or red paint, the DRIVER MUST NOT PARK. — narrower repeat of C8's 3-foot ramp prohibition

## Out of scope (0)

None.

## Extra (no gold equivalent) (27)

- C1 (PARK-LOC-01): WHEN within an INTERSECTION, the DRIVER MUST NOT STOP, UNLESS parking adjacent to the curb is permitted there by local ordinance.
- C11 (PARK-LOC-11): WHEN alongside or opposite a street excavation or obstruction AND stopping would obstruct traffic, the DRIVER MUST NOT STOP.
- C14 (PARK-LOC-14): WHEN on a railroad track OR within 7½ feet of the nearest rail, the DRIVER MUST NOT PARK or leave the vehicle standing.
- C15 (PARK-LOC-15): WHEN on a railroad track OR within 15 feet of a railroad track, the DRIVER MUST NOT PARK or leave the vehicle there.
- C18 (PARK-FIRE-03): WHEN in a FIRE LANE, the DRIVER MUST NOT STOP, UNLESS operating a fire department vehicle in the course of its duties.
- C19 (PARK-CURB-01): WHEN an official no-stopping sign applies at the location and time, the DRIVER MUST NOT STOP.
- C20 (PARK-CURB-02): WHEN an official no-standing sign applies at the location and time, the DRIVER MUST NOT STAND.
- C27 (PARK-CURB-09): WHEN parking in a metered space during its posted payment hours, the DRIVER MUST pay the applicable parking charge as indicated, UNLESS a DISABLED PARKING CREDENTIAL entitles the vehicle to free on-street metered parking OR another posted exemption applies.
- C28 (PARK-CURB-10): WHEN a sign restricts parking to vehicles with a specified permit at the current time, the DRIVER MUST NOT PARK without the required permit, UNLESS a DISABLED PARKING CREDENTIAL entitles the vehicle to use that residential or merchant preferential parking area OR an exception on the sign applies.
- C31 (PARK-RES-03): WHEN using a disability parking placard to claim a parking privilege, the DRIVER MUST display the placard from the rearview mirror or, if there is no rearview mirror, on the dashboard where it can be seen through the windshield.
- C32 (PARK-RES-04): WHEN lawfully displaying a DISABLED PARKING CREDENTIAL for its holder AND parking at a green curb or in another public on-street space with an ordinary parking time limit or meter, the DRIVER MAY PARK without regard to that time limit or on-street meter charge.
- C33 (PARK-RES-05): WHEN alongside curb space designated by a sign or red paint for a local common-carrier bus to load or unload passengers, the DRIVER MUST NOT STOP, UNLESS operating a bus authorized to use the zone.
- C35 (PARK-RES-07): WHEN a stall is designated and signed for electric vehicle charging, the DRIVER MUST NOT PARK or leave the vehicle standing in the stall, UNLESS the vehicle is connected for electric charging as required at that stall.
- C37 (PARK-RES-09): WHEN parking in a bicycle lane is otherwise permitted AND no sign prohibits parking AND the vehicle will not block a bicyclist, the DRIVER MAY PARK in the bicycle lane.
- C38 (PARK-RES-10): WHEN on a bicycle path or trail AND stopping would impede the normal and reasonable movement of a bicyclist, the DRIVER MUST NOT STOP, UNLESS a vehicle disability makes it impossible to avoid stopping and temporarily leaving it there OR a peace officer is operating a police bicycle or authorized emergency vehicle in the performance of duties.
- C40 (PARK-POS-02): WHEN stopping or parking along a curb where parking is permitted on a one-way ROADWAY, the DRIVER of a vehicle other than a motorcycle MUST face the authorized direction of travel with the wheels nearest the selected curb parallel to and within 18 inches of that curb, UNLESS angle parking or another parking position is specifically authorized there.
- C41 (PARK-POS-03): WHEN stopping or parking at a curb where the ordinary curb-parking rule applies, the DRIVER of a motorcycle MUST place at least one wheel or fender in contact with the right-hand curb or with the permitted left-hand curb on a one-way ROADWAY.
- C42 (PARK-POS-04): WHEN parking along a two-way ROADWAY without a curb or barrier at the edge, the DRIVER MUST park parallel on the right facing the direction of travel, UNLESS another arrangement is indicated.
- C43 (PARK-POS-05): WHEN parking where official signs or markings prescribe an angle or direction of parking, the DRIVER MUST position the vehicle as indicated by the signs or markings.
- C48 (PARK-MAN-05): WHEN starting a vehicle stopped, standing, or parked on a HIGHWAY OR backing a vehicle on a HIGHWAY, the DRIVER MUST NOT move the vehicle until the movement can be made with reasonable safety.
- C54 (PARK-ROAD-01): WHEN on a HIGHWAY in an unincorporated area AND it is practicable to stop outside the ROADWAY, the DRIVER MUST NOT STOP on the ROADWAY.
- C55 (PARK-ROAD-02): WHEN leaving a vehicle stopped on a HIGHWAY in an unincorporated area, the DRIVER MUST leave unobstructed width opposite the vehicle for other vehicles to pass freely and a clear view of the stopped vehicle from 200 feet in each direction along the HIGHWAY, UNLESS the vehicle is so disabled that stopping and temporarily leaving it on the ROADWAY is unavoidable.
- C58 (PARK-ROAD-05): WHEN stopped completely off the freeway pavement awaiting assistance AND it is safe to remain in the vehicle, the DRIVER MUST stay inside with the doors locked until help arrives.
- C59 (PARK-ROAD-06): WHEN choosing where to leave a vehicle during a necessary freeway stop, the DRIVER SHOULD place it where it is visible for at least 200 feet in each direction.
- C60 (PARK-LEAV-01): WHEN leaving a motor vehicle unattended on a HIGHWAY, the DRIVER MUST stop the engine and effectively set the parking brake, UNLESS a statutory exception for the vehicle and its operation applies.
- C63 (PARK-LEAV-04): WHEN a vehicle door is open on the side available to moving traffic, the OCCUPANT MUST NOT leave it open longer than necessary to load or unload passengers.
- C64 (PARK-LEAV-05): WHEN getting out of a parked vehicle AND able to exit on the curb side, the OCCUPANT MUST exit on the curb side.

## Covered gold rules (21)

- PARK-GEN-06 ← C61, C62
- PARK-PAR-01 ← C44
- PARK-PAR-03 ← C46
- PARK-PAR-04 ← C47
- PARK-HILL-01 ← C49
- PARK-HILL-02 ← C49, C53
- PARK-HILL-03 ← C50, C52
- PARK-HILL-04 ← C51
- PARK-HILL-05 ← C52
- PARK-CURB-04 ← C26
- PARK-CURB-05 ← C22
- PARK-CURB-06 ← C29
- PARK-CURB-07 ← C22
- PARK-PROH-01 ← C21
- PARK-PROH-04 ← C8
- PARK-PROH-05 ← C6
- PARK-PROH-06 ← C30
- PARK-PROH-07 ← C36
- PARK-PROH-11 ← C9
- PARK-PROH-13 ← C39, C56
- PARK-EMER-06 ← C57

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OCCUPANT | (no gold equivalent) |
| PARK | (no gold equivalent) |
| STAND | (no gold equivalent) |
| STOP | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| CURB EXTENSION | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| FIRE LANE | (no gold equivalent) |
| DISABLED PARKING CREDENTIAL | (no gold equivalent) |
| ACCESS AISLE | (no gold equivalent) |
