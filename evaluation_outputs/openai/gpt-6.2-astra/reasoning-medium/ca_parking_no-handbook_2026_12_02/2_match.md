# Semantic match: ca_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 15 covered, 19 partial, 30 missing |
| Extracted rules (49) | 32 match, 0 conflict, 0 duplicate, 0 out of scope, 17 extra |

## Partial gold rules (19)

- **PARK-GEN-02** (condition; conditions and exceptions): C26 applies only where "signs or markings prohibit stopping"; gold bans stopping in any area "signed for public transit buses only".
  - gold: WHEN in an area or lane signed for public transit buses only, the DRIVER MUST NOT stop, park, or leave the vehicle there.
  - C26 (PARK-SIGN-09): WHEN a portion of the highway is designated for exclusive or preferential use AND signs or markings prohibit stopping there, the DRIVER MUST NOT STOP in the restricted portion during the restriction, UNLESS expressly authorized to do so.
- **PARK-PAR-06** (condition; conditions and exceptions): C45 requires stopping the engine only when "leaving the vehicle unattended on a highway"; gold requires turning off after any parallel parking.
  - gold: WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.
  - C45 (PARK-LEAV-01): WHEN leaving the vehicle unattended on a highway, the DRIVER of a motor vehicle MUST stop the engine and effectively set the brake and, on a grade, turn the front wheels to the curb or side of the highway, UNLESS a statutory exception applies to the operation.
  - C46 (PARK-LEAV-02): WHEN parking a motor vehicle, the DRIVER MUST set the parking brake and leave an automatic transmission in park or a manual transmission in gear.
- **PARK-PAR-07** (strength; strength): C32 says "MUST place ... within 18 inches of the right-hand curb"; gold says "SHOULD end ... within 18 inches".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C32 (PARK-POS-01): WHEN stopping or parking a vehicle along a curb on a two-way highway, the DRIVER MUST place the right-hand wheels parallel to and within 18 inches of the right-hand curb, UNLESS angle parking is authorized OR a statutory exception for the vehicle or operation applies.
- **PARK-HILL-01** (condition; conditions and exceptions): C46 applies "WHEN parking a motor vehicle" generally; gold limits the brake-and-park rule to "parking on a hill".
  - gold: WHEN parking on a hill, the DRIVER MUST set the parking brake and leave the vehicle in park, or in gear for a manual transmission.
  - C46 (PARK-LEAV-02): WHEN parking a motor vehicle, the DRIVER MUST set the parking brake and leave an automatic transmission in park or a manual transmission in gear.
- **PARK-HILL-06** (strength; strength): C42 says "MUST ... roll back ... until the front wheel gently touches the curb"; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C42 (PARK-HILL-02): WHEN parking facing uphill beside a curb, the DRIVER MUST turn the front wheels away from the curb and let the vehicle roll back a few inches until the front wheel gently touches the curb.
- **PARK-CURB-01** (exception; conditions and exceptions): C22 adds "or to deposit mail in an adjacent mailbox"; gold allows stopping only "to pick up or drop off passengers".
  - gold: WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers.
  - C22 (PARK-SIGN-05): WHEN the white curb restriction is in effect, the DRIVER MUST NOT STOP for longer than needed to pick up or drop off passengers or to deposit mail in an adjacent mailbox.
- **PARK-CURB-02** (exception; conditions and exceptions): C23 adds "UNLESS a DISABILITY CREDENTIAL ... permits longer parking"; gold has no exception to the green-curb time limit.
  - gold: WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb.
  - C23 (PARK-SIGN-06): WHEN parking at a green curb or another space with a posted parking time limit, the DRIVER MUST NOT PARK longer than the time shown on the curb or sign, UNLESS a DISABILITY CREDENTIAL or other applicable exemption permits longer parking.
- **PARK-PROH-02** (exception; conditions and exceptions): C2 adds "UNLESS driving a bus or taxicab at an unmarked CROSSWALK"; gold bans parking on any crosswalk without exception.
  - gold: WHEN on a marked or unmarked CROSSWALK, the DRIVER MUST NOT park or leave the vehicle.
  - C2 (PARK-LOC-02): WHEN on a CROSSWALK, the DRIVER MUST NOT STOP, UNLESS driving a bus or taxicab at an unmarked CROSSWALK where a local ordinance authorizes the stop.
- **PARK-PROH-03** (exception; conditions and exceptions): C6 adds exceptions for buses, taxis and "residential-driveway parking program"; gold has no exception for parking in front of a driveway.
  - gold: WHEN on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C6 (PARK-LOC-06): WHEN in front of a public or private driveway, the DRIVER MUST NOT STOP, UNLESS a local ordinance authorizes the stop by a bus or schoolbus or taxicab for passengers OR parking is expressly authorized under a local residential-driveway parking program.
  - C7 (PARK-LOC-07): WHEN any part of the vehicle would be on or extend over a sidewalk, the DRIVER MUST NOT STOP, UNLESS the only projecting parts are equipment expressly excepted by law.
- **PARK-PROH-08** (exception; conditions and exceptions): C12 adds "UNLESS necessary to avoid injury or damage" and C11 limits the sign exception to narrow vehicles; gold says "UNLESS signs permit it".
  - gold: WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave the vehicle, UNLESS signs permit it.
  - C11 (PARK-LOC-11): WHEN in a tube or tunnel, the DRIVER MUST NOT STOP, UNLESS the exception for vehicles of 100 inches or less in width in a locally designated and signed parking area applies.
  - C12 (PARK-LOC-12): WHEN on a bridge, the DRIVER MUST NOT STOP, UNLESS necessary to avoid injury or damage to persons or property OR on a bridge in a city where parking is authorized by ordinance and indicated by signs.
- **PARK-PROH-09** (exception; conditions and exceptions): C16 adds "UNLESS a licensed driver seated in the front seat can immediately move the vehicle"; gold has no exception.
  - gold: WHEN within 15 feet of a fire hydrant or fire station driveway, the DRIVER MUST NOT park or leave the vehicle.
  - C5 (PARK-LOC-05): WHEN within 15 feet of the driveway entrance to a fire station, the DRIVER MUST NOT STOP.
  - C16 (PARK-LOC-16): WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT STOP, UNLESS a licensed driver seated in the front seat can immediately move the vehicle if necessary OR a different distance is lawfully indicated by signs or markings OR the vehicle is owned or operated by a fire department and clearly marked as a fire department vehicle.
- **PARK-PROH-10** (exception; conditions and exceptions): C3 adds exceptions for a "locally established different distance" and commercial loading; gold has no exception.
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C3 (PARK-LOC-03): WHEN within 20 feet of the vehicle approach side of a marked or unmarked CROSSWALK without a curb extension OR within 15 feet of a CROSSWALK with a curb extension on the vehicle approach side, the DRIVER MUST NOT STOP, UNLESS a locally established different distance is identified by paint or signs and the vehicle is outside that distance OR a locally authorized commercial loading or unloading exception applies.
- **PARK-PROH-12** (exception; conditions and exceptions): C9 adds "UNLESS operating a schoolbus as permitted"; gold bans double parking without exception.
  - gold: WHEN next to a vehicle already parked at the curb, the DRIVER MUST NOT double park or leave the vehicle double parked.
  - C9 (PARK-LOC-09): WHEN on the roadway side of a vehicle stopped or parked at the curb or edge of the highway, the DRIVER MUST NOT STOP, UNLESS operating a schoolbus as permitted by Vehicle Code §22500(h).
- **PARK-PROH-13** (condition; conditions and exceptions): C39 covers the freeway, but no rule states the ban on parking "on the wrong side of the street"; C32 only implies it for two-way roads.
  - gold: WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle, UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.
  - C39 (PARK-ROAD-03): WHEN on a FREEWAY to which the freeway stopping prohibition applies, including its shoulder, the DRIVER MUST NOT STOP or leave a vehicle standing there, UNLESS necessary to avoid injury or damage OR required by law or official direction OR the vehicle is disabled and cannot avoid the stop OR stopped at a place specifically provided for that stop OR another statutory emergency, service or authorized-operation exception applies.
  - C32 (PARK-POS-01): WHEN stopping or parking a vehicle along a curb on a two-way highway, the DRIVER MUST place the right-hand wheels parallel to and within 18 inches of the right-hand curb, UNLESS angle parking is authorized OR a statutory exception for the vehicle or operation applies.
- **PARK-NOSTP-03** (exception; conditions and exceptions): C2 adds "UNLESS driving a bus or taxicab at an unmarked CROSSWALK"; gold says simply "MUST NOT stop in the middle of the CROSSWALK".
  - gold: WHEN stopping at a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.
  - C2 (PARK-LOC-02): WHEN on a CROSSWALK, the DRIVER MUST NOT STOP, UNLESS driving a bus or taxicab at an unmarked CROSSWALK where a local ordinance authorizes the stop.
- **PARK-EMER-02** (condition; conditions and exceptions): C37 applies only "on a highway outside a business or residence district"; gold applies to any stop for vehicle trouble.
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST pull off the road away from all traffic if possible.
  - C37 (PARK-ROAD-01): WHEN on a highway outside a business or residence district AND it is practicable to stop off the paved or main-traveled portion, the DRIVER MUST NOT STOP on the paved or main-traveled portion.
- **PARK-EMER-03** (condition; conditions and exceptions): C38 applies only "outside a business or residence district"; gold applies to any stop for vehicle trouble off the road.
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble AND the DRIVER cannot get completely off the road, the DRIVER MUST stop where people can see the DRIVER and the vehicle from behind.
  - C38 (PARK-ROAD-02): WHEN leaving a vehicle standing on a highway outside a business or residence district, the DRIVER MUST leave an unobstructed width opposite the vehicle for free passage of other vehicles and a clear view of the stopped vehicle from 200 feet in each direction, UNLESS the vehicle is disabled so that it is impossible to avoid temporarily leaving it there.
- **PARK-EMER-05** (action; faithfulness): C40 says "pull completely onto the shoulder"; gold says "pull over to the right shoulder".
  - gold: WHEN the vehicle stops working on a freeway, the DRIVER MUST safely pull over to the right shoulder.
  - C40 (PARK-ROAD-04): WHEN stopping on a FREEWAY because of an emergency, the DRIVER MUST pull completely onto the shoulder and stay in the vehicle with the doors locked until help arrives, UNLESS it is unsafe to remain in the vehicle.
- **PARK-EMER-07** (exception; conditions and exceptions): C40 gives a general "UNLESS it is unsafe to remain"; gold lists specific exceptions: no shoulder space, guardrail, or safe area away.
  - gold: WHEN the vehicle is stopped on a freeway because of an emergency or vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C40 (PARK-ROAD-04): WHEN stopping on a FREEWAY because of an emergency, the DRIVER MUST pull completely onto the shoulder and stay in the vehicle with the doors locked until help arrives, UNLESS it is unsafe to remain in the vehicle.

## Conflicting extracted rules (0)


## Missing gold rules (30)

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
- PARK-PROH-07: WHEN at a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT park or leave the vehicle there, UNLESS the DRIVER is driving a zero-emission vehicle.
- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-01: WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-NOSTP-02: WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.
- PARK-NOSTP-04: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT stop.
- PARK-NOSTP-05: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-01: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
- PARK-EMER-04: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST NOT stop just over a hill or just around a curve.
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

## Extra (no gold equivalent) (17)

- C1 (PARK-LOC-01): WHEN within an intersection, the DRIVER MUST NOT STOP, UNLESS necessary to avoid conflict with other traffic OR acting under the direction of a peace officer or official traffic control device OR parking alongside a curb where local ordinance permits it.
- C8 (PARK-LOC-08): WHEN alongside or opposite a street excavation or obstruction AND stopping would obstruct traffic, the DRIVER MUST NOT STOP.
- C10 (PARK-LOC-10): WHEN beside curb space designated by sign or red paint as a bus loading zone, the DRIVER MUST NOT STOP, UNLESS operating a vehicle authorized to use that zone.
- C15 (PARK-LOC-15): WHEN on a railroad track or within 7½ feet of the nearest rail, the DRIVER MUST NOT PARK.
- C17 (PARK-LOC-17): WHEN in a fire lane designated by the fire department or fire district and identified by a sign or required pavement or curb markings, the DRIVER MUST NOT STOP, UNLESS operating a vehicle owned or operated by a fire department and clearly marked as a fire department vehicle.
- C18 (PARK-SIGN-01): WHEN a no-stopping sign applies to the location and time, the DRIVER MUST NOT STOP.
- C19 (PARK-SIGN-02): WHEN a no-standing sign applies to the location and time, the DRIVER MUST NOT STAND.
- C27 (PARK-SIGN-10): WHEN a parking space is designated and signed for electric vehicle charging, the DRIVER MUST NOT PARK in the space, UNLESS the vehicle is connected for electric charging as required by the designation.
- C30 (PARK-ACC-03): WHEN the vehicle would obstruct or block access to a designated accessible parking space, the DRIVER MUST NOT PARK there.
- C31 (PARK-ACC-04): WHEN lawfully using a DISABILITY CREDENTIAL, the DRIVER MAY PARK at a green curb or in an otherwise time-limited on-street space without the ordinary time limit, at an on-street parking meter without paying, or in an on-street residential or merchant permit area without the local parking permit, UNLESS a separate prohibition applies.
- C33 (PARK-POS-02): WHEN parallel parking on a one-way street where parking is permitted on the chosen side, the DRIVER MAY PARK facing the direction of travel with the wheels on that side parallel to and within 18 inches of the curb.
- C34 (PARK-POS-03): WHEN parallel parking along an edge of a highway with no curb, the DRIVER MUST place the wheels on the parking side parallel to and as close as practicable to the edge of the roadway, UNLESS a statutory exception applies.
- C35 (PARK-POS-04): WHEN parking at a curb where ordinary curb parking is allowed, the DRIVER of a motorcycle MUST place at least one wheel or fender in contact with the curb, UNLESS a different parking position is lawfully required.
- C36 (PARK-POS-05): WHEN parking in an area marked for angle parking, the DRIVER MUST position the vehicle within the space at the angle indicated by the markings.
- C47 (PARK-LEAV-03): WHEN opening a vehicle door on the side available to moving traffic, the DRIVER or passenger MUST NOT open the door, UNLESS it is reasonably safe and can be done without interfering with moving traffic.
- C48 (PARK-LEAV-04): WHEN a vehicle door is open on the side available to moving traffic, the DRIVER or passenger MUST NOT leave it open longer than necessary to load or unload passengers.
- C49 (PARK-LEAV-05): WHEN starting a vehicle stopped, standing or parked on a highway, the DRIVER MUST NOT move the vehicle, UNLESS the movement can be made with reasonable safety.

## Covered gold rules (15)

- PARK-HILL-02 ← C44, C46
- PARK-HILL-03 ← C41, C43
- PARK-HILL-04 ← C42
- PARK-HILL-05 ← C43
- PARK-CURB-03 ← C24
- PARK-CURB-04 ← C25
- PARK-CURB-05 ← C21
- PARK-CURB-06 ← C28
- PARK-CURB-07 ← C21
- PARK-PROH-01 ← C20
- PARK-PROH-04 ← C14
- PARK-PROH-05 ← C13
- PARK-PROH-06 ← C29
- PARK-PROH-11 ← C4
- PARK-EMER-06 ← C40

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| PARK | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| DISABILITY CREDENTIAL | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
