# Semantic match: ca_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 27 covered, 12 partial, 25 missing |
| Extracted rules (65) | 39 match, 0 conflict, 0 duplicate, 0 out of scope, 26 extra |

## Partial gold rules (12)

- **PARK-GEN-03** (condition; conditions and exceptions): C52 adds "AND another vehicle may be affected"; gold requires signalling whenever pulling next to or away from the curb.
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C52 (PARK-MAN-07): WHEN moving right or left on a ROADWAY to enter or leave a parking position AND another vehicle may be affected, the DRIVER MUST give the appropriate signal before moving right or left.
- **PARK-GEN-04** (condition; conditions and exceptions): C49 checks over the shoulder only "about to reverse into a parallel parking space"; gold also covers leaving a space and pulling out from the curb.
  - gold: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
  - C49 (PARK-MAN-04): WHEN about to reverse into a parallel parking space, the DRIVER MUST check the mirrors and look over the shoulder for approaching vehicles and pedestrians.
- **PARK-GEN-06** (action; faithfulness): C60 only says "look for passing vehicles, bicyclists, and motorcyclists"; gold also requires checking blind spots "over the right and left shoulders".
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
  - C60 (PARK-LEAV-02): WHEN about to exit a parked vehicle, the DRIVER MUST look for passing vehicles, bicyclists, and motorcyclists and wait until it is safe to exit.
- **PARK-PAR-02** (action; faithfulness): C48 says pull alongside with "about 2 feet" and stop; it omits gold's "keep the signal on".
  - gold: WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.
  - C48 (PARK-MAN-03): WHEN setting up to reverse into a parallel space behind another vehicle, the DRIVER MUST pull alongside that vehicle with about 2 feet of side clearance and stop with the rear bumpers aligned.
- **PARK-PAR-06** (condition; conditions and exceptions): C59 applies "about to leave the motor vehicle standing unattended on a HIGHWAY"; gold applies after finishing parallel parking.
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C59 (PARK-LEAV-01): WHEN about to leave the motor vehicle standing unattended on a HIGHWAY, the DRIVER in charge or control of a motor vehicle MUST effectively set the brakes and stop the motor before leaving it unattended.
- **PARK-PAR-07** (strength; strength): C41 says "MUST position ... within 18 inches of the right-hand curb"; gold says "SHOULD end ... within 18 inches".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C41 (PARK-POS-01): WHEN voluntarily stopping or parking on a ROADWAY with adjacent curbs, the DRIVER of a vehicle other than a motorcycle MUST position the right-hand wheels parallel to and within 18 inches of the right-hand curb, UNLESS lawful left-side parking or another officially authorized parking arrangement applies OR commercial passenger or merchandise loading or unloading requires a different position.
  - C50 (PARK-MAN-05): WHEN reversing into a parallel parking space behind another vehicle AND the maneuver can be made safely, the DRIVER MUST steer into the space at a 45-degree angle and then steer away from the curb as the rear wheel comes within 18 inches of it to finish parallel to the curb.
- **PARK-HILL-06** (strength; strength): C55 says "MUST ... roll back slowly until a front wheel gently touches the curb"; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C55 (PARK-HILL-03): WHEN parking headed uphill next to a curb, the DRIVER MUST turn the front wheels away from the curb and let the vehicle roll back slowly until a front wheel gently touches the curb.
- **PARK-CURB-01** (exception; conditions and exceptions): C28 also allows stopping for "depositing mail in an adjacent mailbox"; gold allows stopping only "to pick up or drop off passengers".
  - gold: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
  - C28 (PARK-MARK-03): WHEN alongside an official white curb during its effective hours AND actually picking up or dropping off passengers or depositing mail in an adjacent mailbox, the DRIVER MAY ONLY make a voluntary stop at the white curb.
- **PARK-CURB-02** (exception; conditions and exceptions): C29 adds "UNLESS a valid ACCESSIBLE PARKING CREDENTIAL is displayed"; gold has no exception to the green-curb time limit.
  - gold: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
  - C29 (PARK-MARK-04): WHEN parked alongside an official green curb during its effective hours, the DRIVER MUST NOT remain parked beyond the applicable time limit shown by the sign or curb marking, UNLESS a valid ACCESSIBLE PARKING CREDENTIAL is displayed and used by or for the eligible person.
- **PARK-PROH-04** (exception; conditions and exceptions): C14 adds "UNLESS the vehicle is parked within a designated parking space"; gold has no exception.
  - gold: WHEN within three feet of a sidewalk ramp for disabled persons, the DRIVER MUST NOT park or leave the vehicle.
  - C14 (PARK-LOC-14): WHEN within 3 feet of a sidewalk access ramp for persons with disabilities at or next to a CROSSWALK, the DRIVER MUST NOT PARK or leave the vehicle standing, UNLESS the vehicle is parked within a designated parking space.
- **PARK-PROH-09** (exception; conditions and exceptions): C17 adds "UNLESS a licensed driver is seated in the front seat"; gold forbids parking within 15 feet of a hydrant without exception.
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C5 (PARK-LOC-05): WHEN within 15 feet of a fire station driveway entrance, the DRIVER MUST NOT stop, PARK, or leave the vehicle standing, UNLESS necessary to avoid conflict with other traffic OR directed by a peace officer or TRAFFIC CONTROL DEVICE OR the vehicle is owned or operated by a fire department and clearly marked as a fire department vehicle.
  - C17 (PARK-LOC-17): WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT stop, PARK, or leave the vehicle standing, UNLESS a licensed driver is seated in the front seat and can move the vehicle immediately if needed OR a local ordinance or resolution reduces the clearance and the vehicle is outside the applicable clearance OR the vehicle is owned or operated by a fire department and clearly marked as a fire department vehicle.
- **PARK-EMER-07** (action; faithfulness): C25 says stay "with the doors locked"; gold also requires "the seat belt on until help arrives".
  - gold: WHEN the vehicle is stopped on a freeway because of an emergency or vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C25 (PARK-RD-06): WHEN stopped off the pavement on a freeway in an emergency AND it is safe to remain inside, the DRIVER MUST stay in the vehicle with the doors locked until help arrives.

## Conflicting extracted rules (0)


## Missing gold rules (25)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-GEN-05: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
- PARK-GEN-07: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
- PARK-GEN-08: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
- PARK-CURB-04: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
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

## Extra (no gold equivalent) (26)

- C1 (PARK-LOC-01): WHEN within an INTERSECTION, the DRIVER MUST NOT stop, PARK, or leave the vehicle standing, UNLESS necessary to avoid conflict with other traffic OR directed by a peace officer or TRAFFIC CONTROL DEVICE OR the vehicle is adjacent to a curb where a local ordinance permits the stop or parking.
- C8 (PARK-LOC-08): WHEN alongside or opposite a street excavation or obstruction AND the stop or parking would obstruct traffic, the DRIVER MUST NOT stop, PARK, or leave the vehicle standing, UNLESS necessary to avoid conflict with other traffic OR directed by a peace officer or TRAFFIC CONTROL DEVICE.
- C10 (PARK-LOC-10): WHEN alongside a curb space authorized for local common-carrier bus passenger loading or unloading AND an official sign or red curb marking indicates that space, the DRIVER MUST NOT stop, PARK, or leave the vehicle standing, UNLESS necessary to avoid conflict with other traffic OR directed by a peace officer or TRAFFIC CONTROL DEVICE OR the vehicle is authorized to use the space for that stop.
- C16 (PARK-LOC-16): WHEN in a fire lane designated by a fire department or fire district and indicated by an official sign or fire-lane marking, the DRIVER MUST NOT stop, PARK, or leave the vehicle standing, UNLESS necessary to avoid conflict with other traffic OR directed by a peace officer or TRAFFIC CONTROL DEVICE OR the vehicle is operated by a fire department or fire district or is a clearly marked police vehicle.
- C18 (PARK-LOC-18): WHEN on a railroad track OR within 7½ feet of the nearest rail of a railroad track, the DRIVER MUST NOT PARK or leave the vehicle standing, UNLESS necessary to avoid conflict with other traffic OR directed by a peace officer or TRAFFIC CONTROL DEVICE.
- C19 (PARK-LOC-19): WHEN on a bikeway, bicycle path, or bicycle trail AND stopping or parking the vehicle would impede or block the normal and reasonable movement of a bicyclist, the DRIVER MUST NOT stop or PARK the vehicle, UNLESS parking in that on-road bicycle lane is permitted by the agency with jurisdiction OR a statutory exception for utility vehicles applies.
- C20 (PARK-RD-01): WHEN stopping or leaving a vehicle on a HIGHWAY in an unincorporated area AND it is practicable to put the vehicle off the ROADWAY, the DRIVER MUST NOT stop, PARK, or leave the vehicle standing on the ROADWAY.
- C21 (PARK-RD-02): WHEN making a roadside stop or parking on a HIGHWAY in an unincorporated area, the DRIVER MUST leave an unobstructed width opposite the vehicle for the free passage of other vehicles and leave the vehicle clearly visible from 200 feet in each direction along the HIGHWAY, UNLESS the vehicle is disabled on the ROADWAY to such an extent that stopping and temporarily leaving it there are unavoidable.
- C24 (PARK-RD-05): WHEN choosing a position for an emergency roadside stop on a freeway, the DRIVER SHOULD position the vehicle so it is visible from at least 200 feet in each direction.
- C31 (PARK-MARK-06): WHEN parked in a space or zone with an applicable official time limit, the DRIVER MUST NOT remain parked beyond that time limit, UNLESS an applicable displayed permit or ACCESSIBLE PARKING CREDENTIAL lawfully exempts the vehicle from that limit.
- C32 (PARK-MARK-07): WHEN parking in a space subject to a lawfully imposed parking meter or parking payment requirement, the DRIVER MUST pay the required fee for the parking period as directed by the applicable signs or payment instructions, UNLESS an applicable exemption excuses payment.
- C34 (PARK-MARK-09): WHEN an off-street stall or space is lawfully designated and posted for electric vehicle charging, the DRIVER MUST NOT PARK or leave the vehicle standing in the space, UNLESS the vehicle is connected for electric charging.
- C37 (PARK-ACC-03): WHEN positioning a vehicle or object near an ACCESSIBLE SPACE, the PERSON MUST NOT obstruct, block, or otherwise bar access to the space, UNLESS the obstruction consists of an eligible vehicle lawfully occupying the space.
- C38 (PARK-ACC-04): WHEN parking at a metered space AND the vehicle displays a valid ACCESSIBLE PARKING CREDENTIAL and is being used by or to transport the eligible person, the DRIVER MAY PARK without paying the meter fee, UNLESS parking is prohibited there at that time OR the space is reserved for a special type of vehicle for which the vehicle does not qualify.
- C39 (PARK-ACC-05): WHEN parking in a green-curb or locally posted time-limit zone AND the vehicle displays a valid ACCESSIBLE PARKING CREDENTIAL and is being used by or to transport the eligible person, the DRIVER MAY remain parked beyond the ordinary zone time limit, UNLESS the vehicle would remain parked for more than 72 hours OR stopping, standing, or parking is prohibited there at that time OR the zone is reserved for a special type of vehicle for which the vehicle does not qualify.
- C40 (PARK-ACC-06): WHEN parking where a local ordinance gives preferential parking privileges to residents or merchants AND the vehicle displays a valid ACCESSIBLE PARKING CREDENTIAL and is being used by or to transport the eligible person, the DRIVER MAY PARK without the residential or merchant permit, UNLESS another applicable restriction prohibits the parking.
- C43 (PARK-POS-03): WHEN stopping or parking is otherwise permitted on the left side of a one-way ROADWAY with an adjacent curb, the DRIVER of a vehicle other than a motorcycle MAY stop or PARK with the left-hand wheels parallel to and within 18 inches of the left-hand curb.
- C44 (PARK-POS-04): WHEN parking at an adjacent curb on the right side of a ROADWAY OR lawfully parking at an adjacent curb on the left side of a one-way ROADWAY, the DRIVER of a motorcycle MUST PARK with at least one wheel or fender touching the curb, UNLESS an officially authorized parking arrangement provides otherwise.
- C45 (PARK-POS-05): WHEN official signs or markings indicate authorized angle parking AND parking is otherwise permitted there, the DRIVER MAY PARK at the indicated angle and in the indicated orientation.
- C51 (PARK-MAN-06): WHEN about to move a stopped, standing, or parked vehicle on a HIGHWAY OR about to back a vehicle on a HIGHWAY to enter or leave a parking position, the DRIVER MUST NOT begin the movement before it can be made with reasonable safety.
- C58 (PARK-HILL-06): WHEN leaving a motor vehicle unattended on a grade covered by a local wheel-blocking ordinance, the DRIVER MUST block the wheels in the manner required by that ordinance.
- C61 (PARK-LEAV-03): WHEN about to open a vehicle door on the side available to moving traffic, the PERSON MUST NOT open the door before doing so is reasonably safe and will not interfere with moving traffic.
- C62 (PARK-LEAV-04): WHEN a vehicle door is open on the side available to moving traffic, the PERSON MUST NOT leave the door open for longer than necessary to load or unload passengers.
- C63 (PARK-LEAV-05): WHEN a vehicle is on a HIGHWAY, the PERSON MUST NOT abandon the vehicle.
- C64 (PARK-LEAV-06): WHEN a vehicle is on public or private property other than a HIGHWAY, the PERSON MUST NOT abandon the vehicle, UNLESS the owner or person in lawful possession or control of the property expressly or impliedly permits it.
- C65 (PARK-LEAV-07): WHEN a local ordinance limits how long a vehicle may be left continuously parked on that HIGHWAY, the DRIVER MUST NOT leave the vehicle parked in violation of the applicable local limit.

## Covered gold rules (27)

- PARK-GEN-02 ← C15
- PARK-PAR-01 ← C46, C47
- PARK-PAR-03 ← C49
- PARK-PAR-04 ← C50
- PARK-PAR-05 ← C50
- PARK-HILL-01 ← C53
- PARK-HILL-02 ← C57, C53
- PARK-HILL-03 ← C54, C56
- PARK-HILL-04 ← C55
- PARK-HILL-05 ← C56
- PARK-CURB-03 ← C27
- PARK-CURB-05 ← C26
- PARK-CURB-06 ← C35
- PARK-CURB-07 ← C26
- PARK-PROH-01 ← C30
- PARK-PROH-02 ← C2
- PARK-PROH-03 ← C6, C7
- PARK-PROH-05 ← C13
- PARK-PROH-06 ← C36
- PARK-PROH-07 ← C33
- PARK-PROH-08 ← C11, C12
- PARK-PROH-10 ← C3
- PARK-PROH-11 ← C4
- PARK-PROH-12 ← C9
- PARK-PROH-13 ← C22, C41, C42
- PARK-NOSTP-03 ← C2
- PARK-EMER-06 ← C23

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| PARK | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| CURB EXTENSION | (no gold equivalent) |
| ACCESSIBLE PARKING CREDENTIAL | (no gold equivalent) |
| ACCESSIBLE SPACE | (no gold equivalent) |
| ACCESS AISLE | (no gold equivalent) |
