# Semantic match: tx_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 44 covered, 11 partial, 4 missing |
| Extracted rules (76) | 53 match, 0 conflict, 0 duplicate, 17 out of scope, 6 extra |

## Partial gold rules (11)

- **PARK-NPSS-01** (strength; strength): C1 says "SHOULD NOT park, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PARK-STOP-01): WHEN on the roadway side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-02** (strength; strength): C2 says "SHOULD NOT park, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C2 (PARK-STOP-02): WHEN on a sidewalk OR on a crosswalk, the DRIVER of a motor vehicle SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-03** (strength; strength): C3 says "SHOULD NOT park, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-STOP-03): WHEN within an intersection, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-04** (strength; strength): C4 says "SHOULD NOT park, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-STOP-04): WHEN between a safety zone and its adjacent curb OR within 30 feet of a point on the curb immediately opposite the end of a safety zone, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-05** (strength; strength): C5 says "SHOULD NOT stop, park"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-STOP-05): WHEN alongside or opposite a street excavation or obstruction AND stopping, standing, or parking would obstruct traffic, the DRIVER SHOULD NOT stop, park, or leave the vehicle standing idling.
- **PARK-NPSS-06** (strength; strength): C6 says "SHOULD NOT park, stop"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-STOP-06): WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-09** (strength; strength): C18 says "SHOULD NOT use that shoulder"; gold says "MUST NOT STOP on that shoulder".
  - gold: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
  - C18 (PARK-HWY-01): WHEN a sign designates the shoulder for vehicles required to stop for emergencies, the DRIVER SHOULD NOT use that shoulder, UNLESS the vehicle must stop because of mechanical breakdown, tire trouble, lack of fuel, or another emergency.
- **PARK-NP-03** (action; faithfulness): C15 says only "MUST NOT park"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C15 (PARK-ONLY-01): WHEN on a street where a fire truck has answered an alarm, the DRIVER MUST NOT park.
- **PARK-DIS-01** (action; faithfulness): C23 says only "MUST NOT park there"; gold says "MUST NOT PARK, STOP or STAND the vehicle in the space".
  - gold: WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.
  - C23 (PARK-DSBL-01): WHEN a parking space is reserved for individuals with disabilities, the DRIVER MUST NOT park there, UNLESS the vehicle has a disabled license plate OR the vehicle has a PARKING PLACARD.
- **PARK-PAR-05** (condition; conditions and exceptions): C39 applies "WHEN parking on a roadway that allows two-way traffic"; gold limits it to "WHEN PARALLEL PARKING" on such a roadway.
  - gold: WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
  - C39 (PARK-PARA-05): WHEN parking on a roadway that allows two-way traffic, the DRIVER MUST park with the right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.
- **PARK-BIKE-01** (strength; strength): C52 says "MAY ONLY stop, stand, or park"; gold says "MAY STOP, STAND or PARK", a plain permission.
  - gold: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
  - C52 (PARK-BIKE-01): WHEN on a sidewalk AND the bicycle does not impede the normal and reasonable movement of pedestrians or other sidewalk traffic, the CYCLIST MAY ONLY stop, stand, or park the bicycle there.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-NPSS-10: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.

## Duplicates (0)

None.

## Out of scope (17)

- C26 (PARK-DSBL-04): WHEN issued a PARKING PLACARD, the DRIVER MUST NOT lend it to someone else. — lending a windshield card is out of scope per scope notes
- C28 (PARK-DSBL-06): WHEN handling or displaying a PARKING PLACARD, the DRIVER MUST NOT make, sell, possess, or display a counterfeit placard, or alter a PARKING PLACARD. — counterfeiting a windshield card is out of scope per scope notes
- C47 (PARK-MOVE-03): WHEN using a hand signal for a parking-related movement, the DRIVER MUST extend the hand and arm well out of the vehicle window. — hand-and-arm signals are human-only actions
- C54 (PARK-EMER-01): WHEN the vehicle is stalled on railroad tracks AND a train is approaching, the DRIVER MUST get out quickly and move away from the tracks, running toward the approaching train to the side of the tracks to avoid flying debris. — getting people out of a car stalled on tracks is out of scope
- C55 (PARK-EMER-02): WHEN the vehicle is stalled on railroad tracks AND it cannot be restarted, the DRIVER MUST get out and try to push the vehicle off the tracks, and get help if unable to push it clear, UNLESS a train is approaching. — stalled-on-tracks procedure, people near a stuck car, out of scope
- C56 (PARK-EMER-03): WHEN an emergency vehicle is approaching with a siren, bell, or flashing red light AND traffic allows pulling to the right, the DRIVER MUST pull to the right edge of the road and stop, UNLESS the driver is inside a roundabout circle. — stopping for emergency vehicles is out of scope
- C57 (PARK-EMER-04): WHEN inside a roundabout circle AND an emergency vehicle needs to pass, the DRIVER MUST clear the circle without stopping for the emergency vehicle and then pull over. — yielding to emergency vehicles is out of scope
- C58 (PARK-EMER-05): WHEN the vehicle breaks down on a HIGHWAY AND it cannot be moved off the road, the DRIVER MUST get everyone out of the vehicle and off the road. — getting people out of a stuck car is out of scope
- C63 (PARK-CRSH-01): WHEN involved in a crash resulting in injury or death, the DRIVER of a motor vehicle MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, and return immediately if the initial stop was not at the scene. — crash duties are out of scope
- C64 (PARK-CRSH-02): WHEN involved in a crash resulting only in damage to a vehicle that is driven or attended by a person, the DRIVER of a motor vehicle MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, and return immediately if the initial stop was not at the scene. — crash duties are out of scope
- C65 (PARK-CRSH-03): WHEN a crash resulting only in damage to a driven or attended vehicle occurred on a main lane, ramp, shoulder, median, or adjacent area AND every involved vehicle can be normally and safely driven, the DRIVER involved in the crash MUST move the vehicle as soon as possible to a designated crash investigation site if available, a location on the frontage road, the nearest suitable cross street, or another suitable location. — crash duties are out of scope
- C66 (PARK-CRSH-04): WHEN the motor vehicle collides with and damages an unattended vehicle, the DRIVER of a motor vehicle MUST stop immediately. — crash duties are out of scope
- C69 (PARK-POLO-03): WHEN parked for a law enforcement stop at night, the DRIVER SHOULD turn on the interior dome light. — conduct during a traffic stop is out of scope
- C70 (PARK-POLO-04): WHEN released by the law enforcement officer at the conclusion of a traffic stop, the DRIVER SHOULD give the appropriate signals and safely return to the proper lane of traffic. — conduct during a traffic stop is out of scope
- C71 (PARK-POLO-05): WHEN approached for a stop by an authorized emergency vehicle, the DRIVER MUST stop immediately. — stops for emergency vehicles are out of scope
- C72 (PARK-POLO-06): WHEN being pulled over AND either the immediate stopping location feels unsafe or the apparent police vehicle's identity is in doubt, the DRIVER MAY drive to a nearby well-lighted, populated place to stop. — conduct during a traffic stop is out of scope
- C73 (PARK-POLO-07): WHEN stopped in an unsafe location for law enforcement AND the officer directs the driver to move, the DRIVER MUST follow the officer's directions to move to a safer location. — conduct during a traffic stop is out of scope

## Extra (no gold equivalent) (6)

- C35 (PARK-PARA-01): WHEN performing PARALLEL PARKING during the exam, the DRIVER taking a driving exam MAY use the vehicle's back-up camera.
- C36 (PARK-PARA-02): WHEN performing PARALLEL PARKING during the exam OR performing the exam's backing maneuver, the DRIVER taking a driving exam MUST NOT use an automated vehicle parking function.
- C46 (PARK-MOVE-02): WHEN signaling a pull-over or departure from a parking space, the DRIVER MAY use turn signal lights or hand and arm signals.
- C48 (PARK-MOVE-04): WHEN signaling a stop to pull over or park, the DRIVER MUST pump the brakes a few times to attract attention.
- C59 (PARK-EMER-06): WHEN the vehicle breaks down on a HIGHWAY AND it cannot be moved off the road, the DRIVER SHOULD use portable warning devices to warn oncoming traffic.
- C62 (PARK-EMER-09): WHEN stopped because of a breakdown on a HIGHWAY, the DRIVER MUST tie a white cloth to the antenna, door handle, or another place where it can be easily seen, or raise the hood if no white cloth is available.

## Covered gold rules (44)

- PARK-GEN-01 ← C32
- PARK-GEN-02 ← C31
- PARK-GEN-03 ← C30
- PARK-GEN-04 ← C34
- PARK-GEN-05 ← C49
- PARK-NPSS-07 ← C7
- PARK-NPSS-08 ← C8
- PARK-NPS-01 ← C9
- PARK-NPS-02 ← C10
- PARK-NPS-03 ← C11
- PARK-NPS-04 ← C12
- PARK-NPS-05 ← C13
- PARK-NPS-06 ← C14
- PARK-NP-01 ← C17
- PARK-NP-02 ← C14
- PARK-NP-04 ← C16
- PARK-HWY-01 ← C19
- PARK-HWY-02 ← C20
- PARK-HWY-03 ← C21
- PARK-HWY-04 ← C22
- PARK-HWY-05 ← C22
- PARK-DIS-02 ← C24
- PARK-DIS-03 ← C25
- PARK-DIS-04 ← C27
- PARK-DIS-05 ← C29
- PARK-PAR-01 ← C37
- PARK-PAR-02 ← C37
- PARK-PAR-03 ← C38
- PARK-PAR-04 ← C40
- PARK-PAR-06 ← C41
- PARK-PAR-07 ← C43
- PARK-PAR-08 ← C42, C44
- PARK-HILL-01 ← C33
- PARK-LEAVE-01 ← C50
- PARK-LEAVE-02 ← C51
- PARK-LEAVE-03 ← C45
- PARK-ENF-01 ← C67
- PARK-ENF-02 ← C68
- PARK-BRK-01 ← C60
- PARK-BRK-02 ← C61
- PARK-CO-01 ← C74
- PARK-CO-02 ← C75
- PARK-CO-03 ← C76
- PARK-BIKE-02 ← C53

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| PARALLEL PARKING | PARALLEL PARKING |
| PARKING PLACARD | (no gold equivalent) |
| HAZARD FLASHERS | (no gold equivalent) |
