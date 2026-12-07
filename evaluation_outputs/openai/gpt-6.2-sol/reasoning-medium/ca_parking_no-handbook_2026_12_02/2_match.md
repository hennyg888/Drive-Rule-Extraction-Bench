# Semantic match: ca_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 13 covered, 22 partial, 29 missing |
| Extracted rules (52) | 34 match, 0 conflict, 0 duplicate, 0 out of scope, 18 extra |

## Partial gold rules (22)

- **PARK-GEN-02** (exception; conditions and exceptions): C28 adds "UNLESS the stop is necessary to avoid conflict... OR a peace officer... directs"; gold has no exception.
  - gold: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
  - C28 (PARK-ZONE-07): WHEN in a portion of a highway designated for the exclusive use of public transit buses, the DRIVER of a vehicle not authorized to use the area MUST NOT stop, stand, or PARK, UNLESS the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-GEN-04** (condition; conditions and exceptions): C39 checks blind spots only "when preparing to back into a parallel parking space"; gold also covers leaving a space and pulling out.
  - gold: WHEN the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows.
  - C39 (PARK-PROC-02): WHEN preparing to back into a parallel parking space, the DRIVER MUST signal, check the mirrors, and check the blind spots for vehicles, bicyclists, and pedestrians.
- **PARK-GEN-05** (condition; conditions and exceptions): C39 checks mirrors only for parallel parking; gold also requires it when "pulling up to or away from the curb".
  - gold: WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.
  - C39 (PARK-PROC-02): WHEN preparing to back into a parallel parking space, the DRIVER MUST signal, check the mirrors, and check the blind spots for vehicles, bicyclists, and pedestrians.
- **PARK-GEN-07** (condition; conditions and exceptions): C51 applies only when "conditions present a significant risk... or the engine is running"; gold forbids leaving the child unattended generally.
  - gold: WHEN leaving the vehicle AND a child six years old or younger is in it, the DRIVER MUST NOT leave the child unattended in the vehicle, UNLESS the child is left under the supervision of a person at least 12 years old.
  - C51 (PARK-EXIT-06): WHEN a child aged 6 years or younger is in a parked motor vehicle AND the conditions present a significant risk to the child's health or safety or the engine is running or the keys are in the ignition, the DRIVER who is a parent, legal guardian, or other person responsible for the child MUST NOT leave the child in the vehicle, UNLESS a person aged 12 years or older supervises the child.
- **PARK-PAR-01** (strength; strength): C38 says "SHOULD choose a space at least 3 feet longer"; gold says "MUST look for a space at least three feet longer".
  - gold: WHEN about to PARALLEL PARK, the DRIVER MUST look for a space at least three feet longer than the vehicle and, once a space is found, turn on the signal to show the plan to park.
  - C38 (PARK-PROC-01): WHEN choosing a space for parallel parking, the DRIVER SHOULD choose a space at least 3 feet longer than the vehicle.
  - C39 (PARK-PROC-02): WHEN preparing to back into a parallel parking space, the DRIVER MUST signal, check the mirrors, and check the blind spots for vehicles, bicyclists, and pedestrians.
- **PARK-PAR-06** (condition; conditions and exceptions): C46 applies "when leaving a motor vehicle unattended on a highway"; gold applies when "finished the steps to PARALLEL PARK".
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C46 (PARK-EXIT-01): WHEN leaving a motor vehicle unattended on a highway, the DRIVER MUST effectively set the brakes and stop the motor before leaving.
- **PARK-PAR-07** (strength; strength): C34 says "MUST place the right-hand wheels... within 18 inches"; gold says "SHOULD end with the vehicle... within 18 inches".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C34 (PARK-POS-01): WHEN stopping or parking along a curbed roadway, the DRIVER of a vehicle other than a motorcycle MUST place the right-hand wheels parallel to and within 18 inches of the right-hand curb, UNLESS lawfully stopping or parking at the left curb on a one-way roadway OR lawfully using an angled parking space OR another statutory exception applies.
- **PARK-HILL-06** (strength; strength): C42 says "MUST... let the vehicle roll back until a front wheel gently touches"; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C42 (PARK-HILL-02): WHEN parking facing uphill beside a curb, the DRIVER MUST turn the front wheels away from the curb and let the vehicle roll back until a front wheel gently touches the curb.
- **PARK-CURB-01** (exception; conditions and exceptions): C24 also allows stopping "for depositing mail in an adjacent mailbox"; gold allows only picking up or dropping off passengers.
  - gold: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
  - C24 (PARK-ZONE-03): WHEN using a white curb while its restriction is in effect, the DRIVER MAY ONLY stop for loading or unloading passengers or for depositing mail in an adjacent mailbox.
- **PARK-CURB-02** (exception; conditions and exceptions): C25 adds "UNLESS a valid DISABILITY CREDENTIAL is displayed"; gold has no exception to the time limit.
  - gold: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
  - C25 (PARK-ZONE-04): WHEN parking at a green curb while its restriction is in effect, the DRIVER MUST observe the time limit stated on the curb or on the adjacent sign, UNLESS a valid DISABILITY CREDENTIAL is displayed and the vehicle is being used by or for the person entitled to it.
- **PARK-PROH-01** (exception; conditions and exceptions): C22 adds "UNLESS a statutory exemption applies"; gold no-parking-sign rule has no exception.
  - gold: WHEN a no-parking sign is posted, the DRIVER MUST NOT park or leave the vehicle there.
  - C22 (PARK-ZONE-01): WHEN an official sign restricts stopping, standing, or parking at the location and time, the DRIVER MUST comply with the prohibition, time limit, payment requirement, or vehicle restriction shown on the sign, UNLESS a statutory exemption applies.
- **PARK-PROH-02** (exception; conditions and exceptions): C2 adds "UNLESS the stop is necessary to avoid conflict... OR a peace officer... directs"; gold has no exception.
  - gold: WHEN on a marked or unmarked CROSSWALK, the DRIVER MUST NOT park or leave the vehicle.
  - C2 (PARK-LOC-02): WHEN on a CROSSWALK, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-PROH-03** (exception; conditions and exceptions): C6/C7 add exceptions for authorized buses, electric carts, avoiding conflict or officer direction; gold has no exception.
  - gold: WHEN on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C6 (PARK-LOC-06): WHEN in front of a public or private driveway, the DRIVER MUST NOT stop, stand, or PARK, UNLESS a local ordinance authorizes the common-carrier bus, school bus, taxicab, or electric cart to stop there to load or unload passengers and it is doing so OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
  - C7 (PARK-LOC-07): WHEN any part of the vehicle would be on a sidewalk OR the body of the vehicle would extend over any part of a sidewalk, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the vehicle is an electric cart whose use there is lawfully authorized by local ordinance OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-PROH-04** (condition; conditions and exceptions): C13 limits the ramp to one "at or adjacent to a CROSSWALK"; gold covers any sidewalk ramp for disabled persons.
  - gold: WHEN within three feet of a sidewalk ramp for disabled persons, the DRIVER MUST NOT park or leave the vehicle.
  - C13 (PARK-LOC-13): WHEN within 3 feet of a sidewalk access ramp for persons with disabilities at or adjacent to a CROSSWALK, the DRIVER MUST NOT PARK.
- **PARK-PROH-05** (exception; conditions and exceptions): C12 adds "UNLESS the stop is necessary to avoid conflict... OR a peace officer... directs"; gold has no exception.
  - gold: WHEN in front of or on a curb that provides wheelchair access to a sidewalk, the DRIVER MUST NOT park or leave the vehicle.
  - C12 (PARK-LOC-12): WHEN in front of or on a portion of curb cut down, lowered, or constructed for wheelchair access to the sidewalk, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-PROH-08** (exception; conditions and exceptions): C10/C11 add utility-vehicle, conflict and officer exceptions and C10 lacks "UNLESS signs permit it" for tunnels.
  - gold: WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave the vehicle, UNLESS signs permit it.
  - C10 (PARK-LOC-10): WHEN in a tube or tunnel, the DRIVER MUST NOT stop, stand, or PARK, UNLESS a public utility vehicle must stop for the operation, maintenance, or repair of utility facilities OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
  - C11 (PARK-LOC-11): WHEN on a bridge, the DRIVER MUST NOT stop, stand, or PARK, UNLESS official signs permit parking at that location OR a public utility vehicle must stop for the operation, maintenance, or repair of utility facilities OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-PROH-09** (exception; conditions and exceptions): C14 adds "UNLESS a licensed driver is seated in the front seat" and other exceptions; gold has no exception.
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C5 (PARK-LOC-05): WHEN within 15 feet of a fire station driveway entrance, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the vehicle is owned or operated by a fire department and is clearly marked as a fire department vehicle OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
  - C14 (PARK-LOC-14): WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT stop, stand, or PARK, UNLESS a licensed driver is seated in the front seat and can immediately move the vehicle if needed OR a lawful local reduction in the clearance allows the vehicle at that location OR the vehicle is owned or operated by a fire department and is clearly marked as a fire department vehicle.
- **PARK-PROH-10** (exception; conditions and exceptions): C3 adds "UNLESS a lawful local ordinance and signs... allow the stop" and other exceptions; gold has none.
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C3 (PARK-LOC-03): WHEN within 20 feet of the vehicle approach side of a CROSSWALK without a CURB EXTENSION OR within 15 feet of the vehicle approach side of a CROSSWALK with a CURB EXTENSION, the DRIVER MUST NOT stop, stand, or PARK, UNLESS a lawful local ordinance and signs or markings allow the stop at that location OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-PROH-11** (exception; conditions and exceptions): C4 adds "UNLESS the stop is necessary to avoid conflict... OR a peace officer... directs"; gold has no exception.
  - gold: WHEN between a SAFETY ZONE and the curb, the DRIVER MUST NOT park or leave the vehicle.
  - C4 (PARK-LOC-04): WHEN between a SAFETY ZONE and the adjacent right-hand curb OR in the associated area indicated by signs or red curb paint, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-PROH-12** (exception; conditions and exceptions): C9 adds school-bus, conflict and officer exceptions; gold forbids double parking without exception.
  - gold: WHEN next to a vehicle already parked at the curb, the DRIVER MUST NOT double park or leave the vehicle double parked.
  - C9 (PARK-LOC-09): WHEN on the roadway side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT stop, stand, or PARK, UNLESS a school bus is loading or unloading pupils in a business or residence district with a speed limit of 25 miles per hour or less OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- **PARK-PROH-13** (condition; conditions and exceptions): C20 covers only "on a freeway"; gold also forbids parking "on the wrong side of the street".
  - gold: WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle, UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.
  - C20 (PARK-ROAD-03): WHEN on a freeway where owners of abutting land have no right or easement of access, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the stop is necessary to avoid injury or damage OR law, a peace officer, or an official traffic control device requires the stop OR the stop is for freeway maintenance or construction or the performance of official duties by a public agency employee OR vehicle disablement makes a temporary stop unavoidable OR the stop is to remove a disabled vehicle OR stopping, standing, or parking is specifically permitted there OR the stop is necessary to report a crash or other incident to an authorized person.
- **PARK-NOSTP-03** (exception; conditions and exceptions): C2 adds "UNLESS the stop is necessary to avoid conflict... OR a peace officer... directs"; gold has no exception.
  - gold: WHEN stopping at a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.
  - C2 (PARK-LOC-02): WHEN on a CROSSWALK, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.

## Conflicting extracted rules (0)


## Missing gold rules (29)

- PARK-GEN-01: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
- PARK-GEN-03: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
- PARK-GEN-08: WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.
- PARK-PAR-02: WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.
- PARK-PAR-04: WHEN backing into a space to PARALLEL PARK, the DRIVER MUST turn the steering wheel to back into the space at about a 45-degree angle.
- PARK-PAR-05: WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.
- PARK-CURB-04: WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle.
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

## Extra (no gold equivalent) (18)

- C1 (PARK-LOC-01): WHEN within an intersection, the DRIVER MUST NOT stop, stand, or PARK, UNLESS parking next to a curb where allowed by local ordinance OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- C8 (PARK-LOC-08): WHEN alongside or opposite a street or highway excavation or obstruction AND stopping, standing, or parking would obstruct traffic, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- C15 (PARK-LOC-15): WHEN on railroad or rail transit tracks OR within 7.5 feet of the nearest rail, the DRIVER MUST NOT PARK or leave the vehicle standing.
- C16 (PARK-LOC-16): WHEN in a FIRE LANE, the DRIVER MUST NOT stop, stand, or PARK.
- C17 (PARK-LOC-17): WHEN on a separated bikeway or other public or private bicycle path or trail AND the vehicle would impede or block the normal and reasonable movement of a bicyclist, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the vehicle's placement is necessary for safe operation or otherwise in compliance with law.
- C18 (PARK-ROAD-01): WHEN on a highway in an unincorporated area AND it is practicable to stop, stand, or PARK off the roadway, the DRIVER MUST NOT stop, stand, or PARK on the roadway, UNLESS the vehicle is disabled in a manner and to an extent that makes it impossible to avoid temporarily leaving it on the roadway.
- C19 (PARK-ROAD-02): WHEN stopping, standing, or parking on a highway in an unincorporated area, the DRIVER MUST leave an unobstructed width opposite the vehicle for the free passage of other vehicles and leave the stopped vehicle clearly visible from 200 feet in each direction, UNLESS the vehicle is disabled in a manner and to an extent that makes it impossible to avoid temporarily leaving it on the roadway.
- C27 (PARK-ZONE-06): WHEN alongside a curb space officially marked for loading or unloading passengers of local common-carrier buses, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the authorized bus is loading or unloading passengers OR a school bus is loading or unloading passengers under an applicable agreement with the transit system OR the stop is necessary to avoid conflict with other traffic OR a peace officer or official traffic control device directs the stop.
- C29 (PARK-ZONE-08): WHEN in a parking space lawfully designated for electric vehicle charging, the DRIVER MUST NOT PARK or leave the vehicle standing, UNLESS the vehicle is connected for electric charging purposes.
- C31 (PARK-ACC-02): WHEN the vehicle would obstruct, block, or otherwise bar access to a stall or space designated for persons with disabilities or disabled veterans, the DRIVER MUST NOT PARK or leave the vehicle standing.
- C33 (PARK-ACC-04): WHEN the vehicle properly displays a DISABILITY CREDENTIAL AND the vehicle is being used by or to transport the person entitled to it, the DRIVER MAY PARK without paying at an on-street parking meter, beyond the ordinary posted time limit in a time-limited parking zone, or on a street where preferential parking privileges are given to residents or merchants, UNLESS the zone is reserved for a special type of vehicle or activity OR stopping, standing, or parking is prohibited.
- C35 (PARK-POS-02): WHEN lawfully stopping or parallel parking at the left curb of a one-way roadway, the DRIVER of a vehicle other than a motorcycle MUST place the left-hand wheels parallel to and within 18 inches of the left-hand curb.
- C36 (PARK-POS-03): WHEN parking at the right-hand curb, the DRIVER of a motorcycle MUST position the motorcycle with at least one wheel or fender touching the curb.
- C37 (PARK-POS-04): WHEN parallel parking on a level street without a curb, the DRIVER MUST PARK parallel to the street.
- C40 (PARK-PROC-03): WHEN backing a vehicle on a highway to enter or leave a parking space, the DRIVER MUST NOT begin or continue backing, UNLESS the movement can be made with reasonable safety.
- C48 (PARK-EXIT-03): WHEN a parked vehicle door is open on the side available to moving traffic, the DRIVER MUST NOT leave the door open longer than necessary to load or unload passengers.
- C50 (PARK-EXIT-05): WHEN starting a vehicle that is stopped, standing, or parked on a highway, the DRIVER MUST NOT move away from the stopped, standing, or parked position, UNLESS the movement can be made with reasonable safety.
- C52 (PARK-EXIT-07): WHEN leaving a vehicle on a highway OR leaving it on other public or private property without the consent of the owner or person in lawful possession or control, the DRIVER MUST NOT abandon the vehicle.

## Covered gold rules (13)

- PARK-GEN-06 ← C47, C49
- PARK-PAR-03 ← C39
- PARK-HILL-01 ← C45
- PARK-HILL-02 ← C44, C45
- PARK-HILL-03 ← C41, C43
- PARK-HILL-04 ← C42
- PARK-HILL-05 ← C43
- PARK-CURB-03 ← C26
- PARK-CURB-05 ← C23
- PARK-CURB-06 ← C30
- PARK-CURB-07 ← C23
- PARK-PROH-06 ← C32
- PARK-EMER-06 ← C21

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| CURB EXTENSION | (no gold equivalent) |
| DISABILITY CREDENTIAL | (no gold equivalent) |
| FIRE LANE | (no gold equivalent) |
