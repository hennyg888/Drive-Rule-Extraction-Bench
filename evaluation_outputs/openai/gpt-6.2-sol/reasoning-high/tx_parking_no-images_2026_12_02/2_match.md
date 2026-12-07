# Semantic match: tx_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 45 covered, 10 partial, 4 missing |
| Extracted rules (87) | 53 match, 0 conflict, 0 duplicate, 27 out of scope, 7 extra |

## Partial gold rules (10)

- **PARK-NPSS-01** (strength; strength): C3 says "SHOULD NOT park, stop, or leave the vehicle standing"; gold says "MUST NOT PARK, STOP or allow the vehicle to STAND".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-LOC-03): WHEN on the roadway side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-02** (strength; strength): C4 says "SHOULD NOT park, stop" on sidewalk or crosswalk; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-LOC-04): WHEN on a sidewalk OR on a crosswalk, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-03** (strength; strength): C5 says "SHOULD NOT park, stop" within an intersection; gold says "MUST NOT PARK, STOP".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-LOC-05): WHEN within an intersection, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-04** (strength; strength): C6 says "SHOULD NOT park, stop" near a safety zone; gold says "MUST NOT PARK, STOP".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-LOC-06): WHEN between a safety zone and the adjacent curb OR within 30 feet of the point on the curb immediately opposite the end of a safety zone, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-05** (strength; strength): C7 says "SHOULD NOT park, stop" alongside an excavation; gold says "MUST NOT PARK, STOP".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PARK-LOC-07): WHEN alongside or opposite a street excavation or obstruction AND parking, stopping, or standing there would obstruct traffic, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-06** (strength; strength): C8 says "SHOULD NOT park, stop" on a bridge or in a tunnel; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-LOC-08): WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT park, stop, or leave the vehicle standing idling.
- **PARK-NPSS-09** (strength; strength): C2 says "SHOULD NOT use the shoulder"; gold says "MUST NOT STOP on that shoulder".
  - gold: WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.
  - C2 (PARK-LOC-02): WHEN a sign designates the shoulder for emergency stopping, the DRIVER SHOULD NOT use the shoulder, UNLESS a mechanical breakdown, tire trouble, lack of fuel, or another emergency makes it necessary to stop.
- **PARK-NPSS-10** (action; faithfulness): C18 says "MUST NOT stop or park" on light rail tracks; gold says "MUST NOT drive, STOP or PARK".
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C18 (PARK-LOC-18): WHEN at light rail tracks, the DRIVER MUST NOT stop or park the vehicle on the tracks.
- **PARK-NP-03** (action; faithfulness): C24 says "MUST NOT park on that street"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C24 (PARK-EMER-06): WHEN on a street where a fire truck has answered an alarm, the DRIVER MUST NOT park on that street.
- **PARK-BIKE-01** (strength; strength): C45 says "MAY ONLY stop, stand, or park the bicycle on the sidewalk"; gold says "MAY STOP, STAND or PARK".
  - gold: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
  - C45 (PARK-BIKE-01): WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY ONLY stop, stand, or park the bicycle on the sidewalk.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.
- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.

## Duplicates (0)

None.

## Out of scope (27)

- C19 (PARK-EMER-01): WHEN the vehicle has stalled on railroad tracks AND it cannot be restarted, the DRIVER MUST get out and try to push it off the tracks, and get help if it cannot be pushed off, UNLESS a train is approaching. — stalled car on railroad tracks; railroad crossings and stuck cars are out of scope
- C20 (PARK-EMER-02): WHEN the vehicle has stalled on railroad tracks AND a train is approaching, the DRIVER MUST get out quickly, move away from the tracks, and run toward the approaching train off to the side of the tracks to avoid flying debris. — getting out of a stuck car on tracks is out of scope
- C21 (PARK-EMER-03): WHEN a stopped vehicle creates an emergency at a highway-rail grade crossing, the DRIVER MUST locate the blue and white emergency notification sign, call the railroad emergency number on it, and give the dispatcher the crossing identification number and the nature of the emergency. — railroad crossing emergency reporting is out of scope
- C22 (PARK-EMER-04): WHEN an emergency vehicle is using a siren, bell, or flashing red light AND traffic allows pulling to the right edge of the road, the DRIVER MUST pull to the right edge of the road and stop, UNLESS the vehicle is in the circulating part of a roundabout. — yielding to emergency vehicles is out of scope
- C23 (PARK-EMER-05): WHEN an emergency vehicle is using a siren, bell, or flashing red light AND the DRIVER cannot pull over to the right, the DRIVER MUST slow down and leave a clear path for the emergency vehicle. — yielding to emergency vehicles is out of scope
- C26 (PARK-EMER-08): WHEN on a roundabout approach or exit AND yielding to an emergency vehicle, the DRIVER MUST pull over for the emergency vehicle. — yielding to emergency vehicles is out of scope
- C27 (PARK-EMER-09): WHEN in the circulating part of a roundabout AND yielding to an emergency vehicle, the DRIVER MUST clear the circle without stopping for the emergency vehicle, then pull over. — yielding to emergency vehicles is out of scope
- C30 (PARK-SIG-03): WHEN signaling a parking, pull-over, or stopping maneuver, the DRIVER MAY use turn signal lights or hand and arm signals. — hand-and-arm signals are human-only actions
- C31 (PARK-SIG-04): WHEN using a hand and arm signal for a parking, pull-over, or stopping maneuver, the DRIVER MUST extend the hand and arm well out of the car window. — hand-and-arm signals are human-only actions
- C37 (PARK-ACCS-03): WHEN issued a disabled parking windshield identification card, the DRIVER MUST NOT lend the card to anyone else. — lending a windshield card is out of scope
- C39 (PARK-ACCS-05): WHEN dealing with a disabled parking windshield identification card, the DRIVER MUST NOT make, sell, possess, or display a counterfeit card, or alter a card. — counterfeiting a windshield card is out of scope
- C44 (PARK-ROAD-04): WHEN a call must be made during a trip, the DRIVER MUST pull safely off the road and make the call there. — phone use is out of scope
- C58 (PARK-MAN-12): WHEN getting into or out of a car at the roadside AND using the curb side is possible, the DRIVER MUST get into or out of the car on the curb side of the road. — people getting in and out of a stopped vehicle are out of scope
- C66 (PARK-BRDN-01): WHEN the car breaks down on the road AND it cannot be moved off the road, the DRIVER MUST get everyone out of the car and off the road. — getting people out of a stuck car is out of scope
- C72 (PARK-CRSH-01): WHEN involved in a crash that injures or kills a person, the DRIVER MUST immediately stop at the crash scene or as close as possible to it without obstructing traffic more than necessary. — crash duties are out of scope
- C73 (PARK-CRSH-02): WHEN involved in a crash that injures or kills a person AND the DRIVER did not stop at the scene, the DRIVER MUST return immediately and remain at the scene until the required information has been given, the license has been shown if requested and available, and reasonable assistance has been provided to anyone injured. — crash duties are out of scope
- C74 (PARK-CRSH-03): WHEN involved in a crash resulting only in damage to a vehicle that is driven or attended by a person, the DRIVER MUST immediately stop at the crash scene or as close as possible to it without obstructing traffic more than necessary. — crash duties are out of scope
- C75 (PARK-CRSH-04): WHEN a crash resulting only in damage to a driven or attended vehicle occurs on a main lane, ramp, shoulder, median, or adjacent area AND each involved vehicle can be normally and safely driven, the DRIVER MUST move the vehicle as soon as possible to a designated crash investigation site if available, a location on the frontage road, the nearest suitable cross street, or another suitable location. — crash duties are out of scope
- C76 (PARK-CRSH-05): WHEN involved in a crash resulting only in damage to a driven or attended vehicle AND the DRIVER did not stop at the scene, the DRIVER MUST return immediately and remain there until the required name, address, vehicle registration number, and liability insurer's name have been given and the driver's license has been shown if requested and available. — crash duties are out of scope
- C77 (PARK-CRSH-06): WHEN the DRIVER's vehicle collides with and damages an unattended vehicle, the DRIVER MUST stop immediately and either locate its operator or owner and give the DRIVER's name and address, or securely attach a visible written notice giving the DRIVER's name and address and the circumstances of the collision. — crash duties are out of scope
- C81 (PARK-POL-04): WHEN parked for a law enforcement stop at night, the DRIVER SHOULD turn on the interior dome light. — conduct during a traffic stop is out of scope
- C82 (PARK-POL-05): WHEN stopped by law enforcement, the DRIVER SHOULD NOT exit the vehicle, UNLESS the officer asks the DRIVER to exit. — conduct during a traffic stop is out of scope
- C83 (PARK-POL-06): WHEN a law enforcement officer asks the DRIVER to exit the stopped vehicle, the DRIVER SHOULD check for passing vehicles before exiting. — conduct during a traffic stop is out of scope
- C84 (PARK-POL-07): WHEN released by the law enforcement officer at the end of a traffic stop, the DRIVER SHOULD give the appropriate signals and safely return to the proper lane of traffic. — conduct during a traffic stop is out of scope
- C85 (PARK-POL-08): WHEN approached for a traffic stop by an authorized emergency vehicle, the DRIVER MUST stop immediately. — stops required by emergency vehicles are out of scope
- C86 (PARK-POL-09): WHEN the DRIVER considers the immediate stopping area unsafe OR the DRIVER doubts that the approaching vehicle is a genuine police vehicle, the DRIVER MAY turn on the HAZARD FLASHERS and drive slowly and carefully below the posted speed limit to a nearby well-lighted, populated place to stop. — conduct during a traffic stop is out of scope
- C87 (PARK-POL-10): WHEN stopped at an unsafe location during a traffic stop AND the officer directs the DRIVER to move to a safer location, the DRIVER MUST follow the officer's directions to move the vehicle. — conduct during a traffic stop is out of scope

## Extra (no gold equivalent) (7)

- C32 (PARK-SIG-05): WHEN signaling a parking, pull-over, or stopping maneuver, the DRIVER MUST make sure the signal can be easily seen by others and signal in plenty of time.
- C33 (PARK-SIG-06): WHEN signaling a stop, the DRIVER MUST pump the brakes a few times to attract attention.
- C47 (PARK-MAN-01): WHEN performing PARALLEL PARKING during a driving exam, the DRIVER MAY use the vehicle's backup camera.
- C48 (PARK-MAN-02): WHEN performing PARALLEL PARKING during a driving exam OR performing the backing maneuver during a driving exam, the DRIVER MUST NOT use an automated vehicle parking function.
- C67 (PARK-BRDN-02): WHEN the car breaks down on the road AND it cannot be moved off the road, the DRIVER SHOULD use portable warning devices to warn oncoming traffic.
- C69 (PARK-BRDN-04): WHEN the car has a flat tire or blowout AND it can still be moved off the road, the DRIVER MAY drive slowly off the road.
- C71 (PARK-BRDN-06): WHEN the car is stopped after a breakdown, the DRIVER MUST tie a white cloth to the antenna, door handle, or another place where it can be easily seen, or raise the hood if no white cloth is available.

## Covered gold rules (45)

- PARK-GEN-01 ← C49
- PARK-GEN-02 ← C60
- PARK-GEN-03 ← C59
- PARK-GEN-04 ← C62
- PARK-GEN-05 ← C34, C29
- PARK-NPSS-07 ← C1, C9
- PARK-NPSS-08 ← C10
- PARK-NPS-01 ← C11
- PARK-NPS-02 ← C12
- PARK-NPS-03 ← C13
- PARK-NPS-04 ← C14
- PARK-NPS-05 ← C15
- PARK-NPS-06 ← C16
- PARK-NP-01 ← C17
- PARK-NP-02 ← C16
- PARK-NP-04 ← C25
- PARK-HWY-01 ← C41
- PARK-HWY-02 ← C42
- PARK-HWY-03 ← C42
- PARK-HWY-04 ← C43
- PARK-HWY-05 ← C43
- PARK-DIS-01 ← C35
- PARK-DIS-02 ← C35
- PARK-DIS-03 ← C36
- PARK-DIS-04 ← C38
- PARK-DIS-05 ← C40
- PARK-PAR-01 ← C50
- PARK-PAR-02 ← C50
- PARK-PAR-03 ← C51
- PARK-PAR-04 ← C53
- PARK-PAR-05 ← C52
- PARK-PAR-07 ← C55
- PARK-PAR-08 ← C54
- PARK-HILL-01 ← C61
- PARK-LEAVE-01 ← C56
- PARK-LEAVE-02 ← C57
- PARK-LEAVE-03 ← C28
- PARK-ENF-01 ← C78, C79
- PARK-ENF-02 ← C80
- PARK-BRK-01 ← C68
- PARK-BRK-02 ← C70
- PARK-CO-01 ← C63
- PARK-CO-02 ← C64
- PARK-CO-03 ← C65
- PARK-BIKE-02 ← C46

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| HIGHWAY | HIGHWAY |
| PARALLEL PARKING | PARALLEL PARKING |
| HAZARD FLASHERS | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
