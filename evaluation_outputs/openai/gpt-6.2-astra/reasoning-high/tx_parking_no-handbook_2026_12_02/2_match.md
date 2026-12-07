# Semantic match: tx_parking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 23 covered, 20 partial, 16 missing |
| Extracted rules (54) | 39 match, 0 conflict, 0 duplicate, 3 out of scope, 12 extra |

## Partial gold rules (20)

- **PARK-GEN-02** (condition; conditions and exceptions): C39 applies "when leaving a motor vehicle unattended on a HIGHWAY"; gold applies whenever "leaving the vehicle unattended".
  - gold: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.
  - C39 (PARK-LEAV-02): WHEN leaving a motor vehicle unattended on a HIGHWAY, the DRIVER MUST remove the key from the ignition and effectively set the parking brake.
- **PARK-GEN-03** (condition; conditions and exceptions): C38/C39 limited to "unattended on a HIGHWAY"; gold applies whenever "leaving the vehicle unattended".
  - gold: WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND idling without turning off the engine, locking the ignition and removing the key from the ignition, UNLESS the engine was started with a remote starter or other similar device that remotely starts the engine without the key in the ignition.
  - C38 (PARK-LEAV-01): WHEN leaving a motor vehicle unattended on a HIGHWAY, the DRIVER MUST stop the engine and lock the ignition, UNLESS the engine was started by a QUALIFYING REMOTE START.
  - C39 (PARK-LEAV-02): WHEN leaving a motor vehicle unattended on a HIGHWAY, the DRIVER MUST remove the key from the ignition and effectively set the parking brake.
- **PARK-NPSS-01** (exception; conditions and exceptions): C1 adds "a municipal central-business-district ordinance lawfully permits the maneuver"; gold excepts only stopping "to obey signs, signals".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PARK-HALT-01): WHEN on the ROADWAY side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT STOP, STAND, or PARK there, UNLESS there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies OR a municipal central-business-district ordinance lawfully permits the maneuver there.
- **PARK-NPSS-04** (exception; conditions and exceptions): C6 adds "UNLESS the location is outside a different length designated by municipal signs"; gold fixes "within 30 feet".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-HALT-06): WHEN between a SAFETY ZONE and the adjacent curb OR within 30 feet of a point on the curb immediately opposite either end of a SAFETY ZONE, the DRIVER MUST NOT STOP, STAND, or PARK there, UNLESS the location is outside a different length designated by municipal signs or markings OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NPSS-07** (exception; conditions and exceptions): C9 adds "UNLESS there is a TRAFFIC NECESSITY"; gold has no exception for railroad tracks ("never stop on the tracks").
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C9 (PARK-HALT-09): WHEN on a railroad track, the DRIVER MUST NOT STOP, STAND, or PARK there, UNLESS there is a TRAFFIC NECESSITY OR an EMERGENCY PRIVILEGE applies.
- **PARK-NPSS-09** (condition; scope): C25 applies "on a freeway" generally; gold applies where "an 'Emergency Stopping Only' sign designates the shoulder".
  - gold: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
  - C25 (PARK-ROAD-02): WHEN on a freeway, the DRIVER MUST NOT stop on the traveled lanes or shoulder for a discretionary parking stop, UNLESS there is an emergency.
- **PARK-NPS-01** (exception; conditions and exceptions): C11 adds "UNLESS the halt is only momentary to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN in front of a public or private driveway, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C11 (PARK-STND-01): WHEN in front of a public or private driveway, the DRIVER MUST NOT STAND or PARK there, UNLESS the halt is only momentary to pick up or discharge a passenger OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NPS-02** (exception; conditions and exceptions): C12 adds "UNLESS the halt is only momentary to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C12 (PARK-STND-02): WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT STAND or PARK there, UNLESS the halt is only momentary to pick up or discharge a passenger OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NPS-03** (exception; conditions and exceptions): C13 adds "UNLESS the halt is only momentary to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C13 (PARK-STND-03): WHEN within 20 feet of a CROSSWALK at an INTERSECTION, the DRIVER MUST NOT STAND or PARK there, UNLESS the halt is only momentary to pick up or discharge a passenger OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NPS-04** (exception; conditions and exceptions): C14 adds "UNLESS the halt is only momentary to pick up or discharge a passenger"; gold has no such exception.
  - gold: WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C14 (PARK-STND-04): WHEN within 30 feet on the approach to a flashing signal, stop sign, yield sign, or traffic-control signal located at the side of a ROADWAY, the DRIVER MUST NOT STAND or PARK there, UNLESS the halt is only momentary to pick up or discharge a passenger OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NPS-05** (exception; conditions and exceptions): C15/C16 add "momentary to pick up or discharge a passenger" exception; gold has none (C16 also requires a sign).
  - gold: WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.
  - C15 (PARK-STND-05): WHEN within 20 feet of the driveway entrance to a fire station, the DRIVER MUST NOT STAND or PARK there, UNLESS the halt is only momentary to pick up or discharge a passenger OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
  - C16 (PARK-STND-06): WHEN on the side of a street opposite the driveway entrance to a fire station AND within 75 feet of the entrance AND the entrance is properly marked by a sign, the DRIVER MUST NOT STAND or PARK there, UNLESS the halt is only momentary to pick up or discharge a passenger OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NPS-06** (exception; conditions and exceptions): C17/C19 add passenger and "load or unload merchandise" exceptions; gold says "MUST NOT PARK or STAND" without exception.
  - gold: WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.
  - C17 (PARK-STND-07): WHEN an official sign prohibits standing at the location at that time, the DRIVER MUST NOT STAND or PARK there, UNLESS the halt is only momentary to pick up or discharge a passenger OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
  - C19 (PARK-LOC-02): WHEN an official sign prohibits parking at the location at that time, the DRIVER MUST NOT PARK there, UNLESS the halt is temporarily to load or unload merchandise or passengers OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NP-01** (exception; conditions and exceptions): C18 adds "UNLESS the halt is temporarily to load or unload merchandise or passengers"; gold has no such exception.
  - gold: WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK the vehicle, whether occupied or not.
  - C18 (PARK-LOC-01): WHEN within 50 feet of the nearest rail of a railroad crossing, the DRIVER MUST NOT PARK there, UNLESS the halt is temporarily to load or unload merchandise or passengers OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-NP-02** (exception; conditions and exceptions): C19 adds "UNLESS the halt is temporarily to load or unload merchandise or passengers"; gold has no such exception.
  - gold: WHEN at any place where an official sign prohibits parking, the DRIVER MUST NOT PARK the vehicle.
  - C19 (PARK-LOC-02): WHEN an official sign prohibits parking at the location at that time, the DRIVER MUST NOT PARK there, UNLESS the halt is temporarily to load or unload merchandise or passengers OR there is a TRAFFIC NECESSITY OR an ELEVATOR EXEMPTION applies OR an EMERGENCY PRIVILEGE applies.
- **PARK-DIS-01** (action; faithfulness): C47 only forbids to "stand the vehicle in the space"; gold forbids to "PARK, STOP or STAND".
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C47 (PARK-ACCS-01): WHEN at an ACCESS SPACE, the DRIVER MUST NOT stand the vehicle in the space, UNLESS an ACCESS CREDENTIAL is displayed AND use of the space is for the person entitled to that credential to enter or exit the vehicle.
- **PARK-DIS-02** (action; faithfulness): C47 forbids only to "stand the vehicle"; gold forbids to "STOP or STAND the vehicle in the space".
  - gold: WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.
  - C47 (PARK-ACCS-01): WHEN at an ACCESS SPACE, the DRIVER MUST NOT stand the vehicle in the space, UNLESS an ACCESS CREDENTIAL is displayed AND use of the space is for the person entitled to that credential to enter or exit the vehicle.
- **PARK-DIS-03** (condition; scope): C47 limits use to the space "for the person entitled...to enter or exit"; gold forbids any use of the card unless "transporting the disabled person".
  - gold: WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.
  - C47 (PARK-ACCS-01): WHEN at an ACCESS SPACE, the DRIVER MUST NOT stand the vehicle in the space, UNLESS an ACCESS CREDENTIAL is displayed AND use of the space is for the person entitled to that credential to enter or exit the vehicle.
- **PARK-PAR-08** (action; faithfulness): C28/C29 give only "within 18 inches"; gold requires "6 to 18 inches from the curb".
  - gold: WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.
  - C28 (PARK-CURB-01): WHEN stopping or parking at the side of a two-way ROADWAY, the DRIVER MUST place the right-hand wheels parallel to and within 18 inches of the right-hand curb or edge of the ROADWAY, UNLESS angle parking is lawfully permitted there OR an EMERGENCY PRIVILEGE applies.
  - C29 (PARK-CURB-02): WHEN stopping or parking at the side of a one-way ROADWAY, the DRIVER MUST face the authorized direction of travel parallel to the curb or edge with the right-hand wheels within 18 inches of the right curb or edge or the left-hand wheels within 18 inches of the left curb or edge, UNLESS angle parking is lawfully permitted there OR an EMERGENCY PRIVILEGE applies.
- **PARK-HILL-01** (condition; conditions and exceptions): C40 applies "on a grade on a HIGHWAY"; gold applies "on any grade".
  - gold: WHEN leaving the vehicle unattended on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road.
  - C40 (PARK-LEAV-03): WHEN leaving a motor vehicle unattended on a grade on a HIGHWAY, the DRIVER MUST turn the front wheels to the curb or side of the HIGHWAY.
- **PARK-BRK-01** (condition; scope): C26 applies when "an emergency makes a freeway stop necessary"; gold applies when "the vehicle breaks down on a HIGHWAY".
  - gold: WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.
  - C26 (PARK-ROAD-03): WHEN an emergency makes a freeway stop necessary, the DRIVER MUST pull as far off the traveled ROADWAY as possible and use the emergency flashers.

## Conflicting extracted rules (0)


## Missing gold rules (16)

- PARK-GEN-04: WHEN the engine was started remotely without the key in the ignition AND the DRIVER is about to operate the vehicle, the DRIVER MUST have the key placed in the ignition or physically present in the vehicle.
- PARK-GEN-05: WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.
- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-NP-03: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
- PARK-NP-04: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
- PARK-PAR-02: WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space.
- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-LEAVE-01: WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.
- PARK-LEAVE-02: WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.
- PARK-ENF-01: WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.
- PARK-ENF-02: WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.
- PARK-BRK-02: WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.
- PARK-CO-01: WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.
- PARK-CO-02: WHEN the car is parked, the DRIVER MUST NOT leave the motor running with the windows closed.
- PARK-CO-03: WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.
- PARK-BIKE-02: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

## Duplicates (0)

None.

## Out of scope (3)

- C5 (PARK-HALT-05): WHEN approaching an INTERSECTION or a marked CROSSWALK AND there is insufficient space on the other side to accommodate the vehicle without obstructing the passage of other vehicles or pedestrians, the DRIVER MUST NOT enter the INTERSECTION or marked CROSSWALK. — about not entering a blocked intersection, a traffic-flow rule, not parking
- C44 (PARK-LEAV-07): WHEN a child younger than seven years is in a motor vehicle, the PERSON MUST NOT knowingly or intentionally leave the child in the vehicle for longer than five minutes, UNLESS an individual at least 14 years old attends the child in the vehicle. — about leaving a child in the vehicle, the people in a stopped vehicle
- C50 (PARK-ACCS-04): WHEN a disability parking placard has been issued to the PERSON, the PERSON MUST NOT lend it to someone who uses it in violation of the disability parking law. — lending a windshield card is out of scope per scope notes

## Extra (no gold equivalent) (12)

- C20 (PARK-LOC-03): WHEN an applicable official sign or marking restricts use of a parking area, the DRIVER MUST observe the indicated limits on location, hours, duration, vehicle class, and use, UNLESS lawfully exempt from the indicated restriction.
- C21 (PARK-LOC-04): WHEN a fire lane is designated as a no-parking area by signs or fire-lane markings, the DRIVER MUST NOT PARK in the designated lane, UNLESS authorized to use it in the performance of emergency duties.
- C23 (PARK-LOC-06): WHEN a vehicle is not lawfully under the PERSON's control, the PERSON MUST NOT move it into a place where stopping, standing, or parking is prohibited or away from a curb to an unlawful distance.
- C27 (PARK-ROAD-04): WHEN remaining with a parked vehicle at a state HIGHWAY rest area, the DRIVER MUST NOT remain at the rest area for longer than 24 hours, UNLESS a HIGHWAY or vehicle emergency or another cause of a similar nature prevents earlier departure.
- C30 (PARK-CURB-03): WHEN a municipality permits angle parking on the ROADWAY at that location, the DRIVER MAY PARK at the designated angle.
- C37 (PARK-HILL-04): WHEN securing a vehicle parked on a hill, the DRIVER MUST set the parking brake and leave a manual transmission in low gear or reverse or an automatic transmission in park.
- C42 (PARK-LEAV-05): WHEN a motor vehicle door is on the side available to moving traffic, the PERSON MUST NOT open the door, UNLESS it can be opened in reasonable safety without interfering with the movement of other traffic.
- C43 (PARK-LEAV-06): WHEN a vehicle door is on the side next to moving traffic, the PERSON MUST NOT leave it open longer than necessary to load or unload a passenger.
- C48 (PARK-ACCS-02): WHEN using a disability parking placard as the ACCESS CREDENTIAL for a parked vehicle, the DRIVER MUST display the placard on the rearview mirror or, if the vehicle has no rearview mirror, on the dashboard.
- C51 (PARK-ACCS-05): WHEN lawfully using an ACCESS SPACE with an ACCESS CREDENTIAL for the person entitled to it, the DRIVER MAY PARK in the designated space for an unlimited period, UNLESS parking at that time or place is prohibited.
- C52 (PARK-ACCS-06): WHEN parking at a state or local government parking meter AND the vehicle displays an ACCESS CREDENTIAL AND the vehicle is operated by or for the transportation of the person entitled to it, the DRIVER MAY PARK without paying the meter fee, UNLESS the meter is within the boundaries of a municipal airport subject to a parking fee OR parking at that time or place is prohibited.
- C54 (PARK-EXIT-02): WHEN a vehicle is stopped, standing, or parked, the DRIVER MUST NOT begin moving the vehicle, UNLESS the movement can be made safely.

## Covered gold rules (23)

- PARK-GEN-01 ← C41
- PARK-NPSS-02 ← C2, C4
- PARK-NPSS-03 ← C3
- PARK-NPSS-05 ← C7
- PARK-NPSS-06 ← C8
- PARK-NPSS-08 ← C10
- PARK-HWY-01 ← C24
- PARK-HWY-02 ← C24
- PARK-HWY-03 ← C24
- PARK-HWY-04 ← C45, C46
- PARK-HWY-05 ← C45, C46
- PARK-DIS-04 ← C49
- PARK-DIS-05 ← C49
- PARK-PAR-01 ← C31
- PARK-PAR-03 ← C32
- PARK-PAR-04 ← C33
- PARK-PAR-05 ← C28
- PARK-PAR-07 ← C33
- PARK-HILL-02 ← C35
- PARK-HILL-03 ← C34
- PARK-HILL-04 ← C36
- PARK-LEAVE-03 ← C53
- PARK-BIKE-01 ← C22

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| CYCLIST | CYCLIST |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| HIGHWAY | HIGHWAY |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| TRAFFIC NECESSITY | (no gold equivalent) |
| ELEVATOR EXEMPTION | (no gold equivalent) |
| EMERGENCY PRIVILEGE | (no gold equivalent) |
| NIGHTTIME | (no gold equivalent) |
| ACCESS CREDENTIAL | (no gold equivalent) |
| ACCESS SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| QUALIFYING REMOTE START | (no gold equivalent) |
