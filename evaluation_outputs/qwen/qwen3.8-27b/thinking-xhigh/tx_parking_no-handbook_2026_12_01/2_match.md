# Semantic match: tx_parking_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 3 covered, 11 partial, 45 missing |
| Extracted rules (43) | 20 match, 1 conflict, 0 duplicate, 0 out of scope, 22 extra |

## Partial gold rules (11)

- **PARK-NPSS-02** (condition; conditions and exceptions): C10/C17/C21 cover only "marked crosswalk"; gold covers "a sidewalk or CROSSWALK".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C10 (PARK-LOC-01): WHEN the DRIVER parks in a marked crosswalk, the DRIVER MUST NOT park in the marked crosswalk.
  - C17 (PARK-LOC-08): WHEN the DRIVER stands a vehicle in a marked crosswalk, the DRIVER MUST NOT stand a vehicle in the marked crosswalk.
  - C21 (PARK-LOC-12): WHEN the DRIVER stops a vehicle in a marked crosswalk, the DRIVER MUST NOT stop a vehicle in the marked crosswalk.
- **PARK-NPSS-03** (condition; conditions and exceptions): C14/C18/C22 ban "within 50 feet of an intersection"; gold bans only "within an intersection".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C14 (PARK-LOC-05): WHEN the DRIVER parks within 50 feet of an intersection, the DRIVER MUST NOT park within 50 feet of the intersection.
  - C18 (PARK-LOC-09): WHEN the DRIVER stands a vehicle within 50 feet of an intersection, the DRIVER MUST NOT stand a vehicle within 50 feet of the intersection.
  - C22 (PARK-LOC-13): WHEN the DRIVER stops a vehicle within 50 feet of an intersection, the DRIVER MUST NOT stop a vehicle within 50 feet of the intersection.
- **PARK-NPSS-06** (condition; conditions and exceptions): C25 covers only "in a tunnel"; gold also covers "a bridge or other elevated structure".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C25 (PARK-LOC-16): WHEN the DRIVER stops a vehicle in a tunnel, the DRIVER MUST NOT stop a vehicle in the tunnel.
- **PARK-NPSS-07** (condition; conditions and exceptions): Candidates ban "within 100 feet of a railroad crossing"; gold bans halting "on any railroad track" anywhere.
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C16 (PARK-LOC-07): WHEN the DRIVER parks within 100 feet of a railroad crossing, the DRIVER MUST NOT park within 100 feet of the railroad crossing.
  - C19 (PARK-LOC-10): WHEN the DRIVER stands a vehicle within 100 feet of a railroad crossing, the DRIVER MUST NOT stand a vehicle within 100 feet of the railroad crossing.
  - C23 (PARK-LOC-14): WHEN the DRIVER stops a vehicle within 100 feet of a railroad crossing, the DRIVER MUST NOT stop a vehicle within 100 feet of the railroad crossing.
- **PARK-NPS-02** (condition; conditions and exceptions): C11 says "within 20 feet of a fire hydrant"; gold says "within 15 feet".
  - gold: WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C11 (PARK-LOC-02): WHEN the DRIVER parks within 20 feet of a fire hydrant, the DRIVER MUST NOT park within 20 feet of the fire hydrant.
- **PARK-NPS-03** (condition; conditions and exceptions): C13 says "within 20 feet of a marked crosswalk"; gold says "within 20 feet of a CROSSWALK at an intersection".
  - gold: WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C13 (PARK-LOC-04): WHEN the DRIVER parks within 20 feet of a marked crosswalk, the DRIVER MUST NOT park within 20 feet of the marked crosswalk.
- **PARK-NPS-04** (condition; conditions and exceptions): C12 says "within 20 feet of a stop or yield sign"; gold says "within 30 feet upon the approach".
  - gold: WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C12 (PARK-LOC-03): WHEN the DRIVER parks within 20 feet of a stop or yield sign or similar sign, the DRIVER MUST NOT park within 20 feet of a stop or yield sign or similar sign.
- **PARK-NP-01** (condition; conditions and exceptions): C16 says "within 100 feet of a railroad crossing"; gold says "within 50 feet of the nearest rail".
  - gold: WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, whether occupied or not.
  - C16 (PARK-LOC-07): WHEN the DRIVER parks within 100 feet of a railroad crossing, the DRIVER MUST NOT park within 100 feet of the railroad crossing.
- **PARK-HWY-01** (condition; conditions and exceptions): C1/C2 apply on any highway; gold limits to "outside a business or residential district" where parking off road is possible.
  - gold: WHEN on a HIGHWAY outside a business or residential district AND it is possible to PARK off the road, the DRIVER MUST NOT PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY.
  - C1 (PARK-GEN-01): WHEN the DRIVER parks on a highway, the DRIVER MUST NOT park other than in a designated parking space or on the right-hand side or shoulder of the highway completely clear of the traveled portion.
  - C2 (PARK-GEN-02): WHEN the DRIVER stands a vehicle on a highway, the DRIVER MUST NOT stand a vehicle other than in a designated parking space or on the right-hand side or shoulder of the highway completely clear of the traveled portion.
- **PARK-DIS-01** (exception; conditions and exceptions): C32 exception requires placard "AND the vehicle is occupied by a person with a disability"; gold exception is plate or card alone.
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C32 (PARK-SPACE-07): WHEN the DRIVER parks in a space designated for a person with a disability, the DRIVER MUST NOT park in the space, UNLESS the vehicle is displaying a placard or license plate AND the vehicle is occupied by a person with a disability or a person transporting a person with a disability.
- **PARK-PAR-05** (action; faithfulness): C29 says "within 12 inches of the curb"; gold says right-hand wheels "within 18 inches".
  - gold: WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
  - C29 (PARK-SPACE-04): WHEN the DRIVER parks on the right-hand side of a roadway, the DRIVER MUST park the vehicle within 12 inches of the curb or edge of pavement.

## Conflicting extracted rules (1)

- **C30 (PARK-SPACE-05): WHEN the DRIVER parks on the right-hand side of a hill, the DRIVER MUST turn the wheels toward the curb.** (action; faithfulness): C30 says "turn the wheels toward the curb" on any hill; gold uphill with curb says "turn the back of the front wheels to the curb".
  - gold PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.

## Missing gold rules (45)

- PARK-GEN-01: WHEN the vehicle is parked AND the DRIVER is about to open a car door, the DRIVER MUST look behind for any oncoming traffic before opening the door.
- PARK-GEN-02: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.
- PARK-GEN-03: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND idling without turning off the engine, locking the ignition and removing the key from the ignition, UNLESS the engine was started with a remote starter or other similar device that remotely starts the engine without the key in the ignition.
- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-01: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-04: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-05: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
- PARK-NPSS-09: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NPS-01: WHEN in front of a public or private driveway, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
- PARK-NPS-05: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-HWY-02: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.
- PARK-HWY-03: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.
- PARK-HWY-04: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
- PARK-HWY-05: WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.
- PARK-DIS-02: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
- PARK-DIS-03: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
- PARK-DIS-04: WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp.
- PARK-DIS-05: WHEN at a striped area adjacent to a DISABLED PARKING SPACE OR a striped area in front of a business entrance adjacent to a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK in the striped area.
- PARK-PAR-01: WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-03: WHEN PARALLEL PARKING AND stopped beside the car ahead of the space, the DRIVER MUST make sure the vehicle will not interfere with oncoming traffic, then turn the front wheels all the way to the right and back slowly toward the curb.
- PARK-PAR-04: WHEN PARALLEL PARKING AND the front seat is opposite the rear bumper of the car ahead, the DRIVER MUST turn the steering wheel all the way to the left and back slowly toward the car behind without touching it.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-PAR-07: WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.
- PARK-PAR-08: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
- PARK-HILL-01: WHEN leaving the vehicle unattended on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road.
- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.
- PARK-LEAVE-01: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
- PARK-LEAVE-02: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
- PARK-LEAVE-03: WHEN leaving a parking space, the DRIVER MUST signal to notify other DRIVERS.
- PARK-ENF-01: WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
- PARK-ENF-02: WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.
- PARK-BRK-01: WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.
- PARK-CO-01: WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.
- PARK-CO-02: WHEN the car is parked, the DRIVER MUST NOT leave the motor running with the windows closed.
- PARK-CO-03: WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.
- PARK-BIKE-01: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (22)

- C3 (PARK-GEN-03): WHEN the DRIVER stops a vehicle on a highway, the DRIVER MUST NOT stop a vehicle other than in a designated parking space or on the right-hand side or shoulder of the highway completely clear of the traveled portion.
- C4 (PARK-GEN-04): WHEN the DRIVER parks or stands or stops a vehicle AND the vehicle is obstructing traffic, the DRIVER MUST NOT park or stand or stop the vehicle.
- C5 (PARK-GEN-05): WHEN the DRIVER parks a vehicle on a roadway, the DRIVER MUST park the vehicle facing the direction of traffic.
- C6 (PARK-GEN-06): WHEN the DRIVER parks on the left-hand side of a roadway, the DRIVER MUST NOT park on the left-hand side of the roadway, UNLESS a sign authorizes it.
- C7 (PARK-GEN-07): WHEN the DRIVER parks on a controlled-access highway, the DRIVER MUST NOT park other than in a designated parking area.
- C8 (PARK-GEN-08): WHEN the DRIVER stands a vehicle on a controlled-access highway, the DRIVER MUST NOT stand a vehicle other than in a designated parking area.
- C9 (PARK-GEN-09): WHEN the DRIVER stops a vehicle on a controlled-access highway, the DRIVER MUST NOT stop a vehicle other than in a designated parking area.
- C15 (PARK-LOC-06): WHEN the DRIVER parks within 50 feet of a school bus that is stopped for children and displaying red lights, the DRIVER MUST NOT park within 50 feet of the school bus.
- C20 (PARK-LOC-11): WHEN the DRIVER stands a vehicle on a hill within 100 feet of an intersection or crest of a hill, the DRIVER MUST NOT stand a vehicle on the hill within 100 feet of the intersection or crest of the hill.
- C24 (PARK-LOC-15): WHEN the DRIVER stops a vehicle on a hill within 100 feet of an intersection or crest of a hill, the DRIVER MUST NOT stop a vehicle on the hill within 100 feet of the intersection or crest of the hill.
- C26 (PARK-SPACE-01): WHEN the DRIVER parks in a designated parking space, the DRIVER MUST park the vehicle entirely within the space.
- C27 (PARK-SPACE-02): WHEN the DRIVER parks in a designated parking space adjacent to a curb that is marked for parallel parking, the DRIVER MUST park the vehicle parallel to the curb.
- C28 (PARK-SPACE-03): WHEN the DRIVER parks in a designated parking space that is marked for angled parking, the DRIVER MUST park the vehicle at the marked angle to the curb.
- C31 (PARK-SPACE-06): WHEN the DRIVER parks on the left-hand side of a hill, the DRIVER MUST turn the wheels away from the curb.
- C36 (PARK-SIGN-04): WHEN a parking sign shows a time limit, the DRIVER MUST NOT park longer than the time limit shown.
- C37 (PARK-MARK-01): WHEN there is a red curb, the DRIVER MUST NOT stop or stand or park at the red curb.
- C38 (PARK-MARK-02): WHEN there is a yellow curb, the DRIVER MUST NOT stop at the yellow curb.
- C39 (PARK-MARK-03): WHEN there is a white curb, the DRIVER MUST NOT park at the white curb, UNLESS the vehicle is loading or unloading passengers.
- C40 (PARK-MARK-04): WHEN there is a green curb, the DRIVER MUST NOT park at the green curb, UNLESS the vehicle is parking for a short period.
- C41 (PARK-MARK-05): WHEN there is a blue curb, the DRIVER MUST NOT park at the blue curb, UNLESS the vehicle is displaying a placard or license plate AND the vehicle is occupied by a person with a disability or a person transporting a person with a disability.
- C42 (PARK-MARK-06): WHEN the DRIVER stops or stands or parks a vehicle in a bike lane, the DRIVER MUST NOT stop or stand or park the vehicle in the bike lane.
- C43 (PARK-MARK-07): WHEN the DRIVER stops or stands or parks a vehicle in a lane marked for buses, the DRIVER MUST NOT stop or stand or park the vehicle in the lane.

## Covered gold rules (3)

- PARK-NPSS-08 ← C34
- PARK-NPS-06 ← C33, C35
- PARK-NP-02 ← C33

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
