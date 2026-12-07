# Semantic match: tx_parking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 48 covered, 10 partial, 1 missing |
| Extracted rules (112) | 53 match, 0 conflict, 0 duplicate, 50 out of scope, 9 extra |

## Partial gold rules (10)

- **PARK-NPSS-01** (exception; conditions and exceptions): C1 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C1 (PARK-LOC-01): WHEN alongside the roadway side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NPSS-02** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C2 (PARK-LOC-02): WHEN on a sidewalk OR on a CROSSWALK, the DRIVER of a motor vehicle MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NPSS-03** (exception; conditions and exceptions): C3 rule has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-LOC-03): WHEN within an intersection, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NPSS-04** (exception; conditions and exceptions): C4 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-LOC-04): WHEN between a safety zone and the adjacent curb OR within 30 feet of the point on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NPSS-05** (exception; conditions and exceptions): C5 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-LOC-05): WHEN alongside or opposite a street excavation or obstruction AND stopping, standing, or parking there would obstruct traffic, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NPSS-06** (exception; conditions and exceptions): C6 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-LOC-06): WHEN on a bridge or other elevated structure on a HIGHWAY OR inside a HIGHWAY tunnel, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NPSS-08** (exception; conditions and exceptions): C8 has no exception; gold adds "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like".
  - gold: WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-LOC-08): WHEN at a place where an official sign prohibits stopping, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NPSS-10** (action; faithfulness): C7 forbids "park, stop, or allow the vehicle to stand idling" on tracks; gold also forbids to "drive" on light rail tracks.
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C7 (PARK-LOC-07): WHEN on any railroad track, the DRIVER MUST NOT park, stop, or allow the vehicle to stand idling.
- **PARK-NP-03** (action; faithfulness): C86 says only "MUST NOT park the vehicle"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C86 (PARK-EMER-02): WHEN on the street where a fire truck has answered an alarm, the DRIVER MUST NOT park the vehicle.
- **PARK-BIKE-01** (strength; strength): C107 says "MAY ONLY stop, stand, or park", forbidding it otherwise; gold says "MAY STOP, STAND or PARK".
  - gold: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
  - C107 (PARK-BIKE-01): WHEN on a sidewalk AND the bicycle does not impede the normal and reasonable movement of pedestrians or other sidewalk traffic, the CYCLIST MAY ONLY stop, stand, or park the bicycle on the sidewalk.

## Conflicting extracted rules (0)


## Missing gold rules (1)

- PARK-PAR-06: WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.

## Duplicates (0)

None.

## Out of scope (50)

- C22 (PARK-ACCS-03): WHEN issued a windshield identification card for disabled parking, the holder of a windshield identification card for disabled parking MUST NOT lend the card to someone else. — lending a windshield card is out of scope per scope notes
- C24 (PARK-ACCS-05): WHEN handling a windshield identification card for disabled parking, the road user MUST NOT make, sell, possess, or display a counterfeit card or alter a disabled parking card. — counterfeiting a windshield card is out of scope per scope notes
- C47 (PARK-PROC-13): WHEN getting into or out of a car stopped alongside a road AND the curb side can be used, the vehicle occupant MUST enter or exit on the curb side. — people getting in and out of a stopped vehicle is out of scope
- C51 (PARK-SIG-03): WHEN signaling an intended stop or pull-over, the DRIVER MAY use vehicle signal lights or a hand-and-arm signal. — concerns hand-and-arm signals
- C52 (PARK-SIG-04): WHEN using a hand signal to indicate a stop or a slowdown, the DRIVER MUST extend the left hand and arm well out of the window with the forearm pointing downward so others can easily see it. — hand-and-arm signal
- C55 (PARK-CTRL-01): WHEN entering or crossing a road, street, or HIGHWAY from a private road, alley, building, or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and pedestrians. — stop and yield required when entering from driveway
- C56 (PARK-CTRL-02): WHEN approaching a through street from a street that ends at the intersection, the DRIVER MUST stop and YIELD to vehicles on the through street. — yielding stop at through street
- C57 (PARK-CTRL-03): WHEN a pedestrian hybrid beacon at a marked CROSSWALK displays steady red lights to approaching traffic, the DRIVER MUST stop before entering the CROSSWALK and remain stopped during the steady-red phase, UNLESS a law enforcement officer directing traffic instructs otherwise. — signal-required stop
- C58 (PARK-CTRL-04): WHEN a pedestrian hybrid beacon at a marked CROSSWALK displays alternating flashing red lights, the DRIVER MUST stop before the CROSSWALK and proceed only if it is clear, UNLESS a law enforcement officer directing traffic instructs otherwise. — signal-required stop
- C59 (PARK-CTRL-05): WHEN a law enforcement officer is directing the DRIVER to stop or proceed, the DRIVER MUST obey the officer even if a traffic signal or the ordinary traffic rule indicates otherwise. — obeying traffic officer
- C60 (PARK-CTRL-06): WHEN facing a steady red traffic light at an intersection, the DRIVER MUST stop before entering the CROSSWALK or intersection, UNLESS a law enforcement officer directing traffic instructs otherwise. — signal-required stop
- C61 (PARK-CTRL-07): WHEN facing a steady red traffic light AND already stopped AND all pedestrians and other traffic lawfully using the intersection have been yielded to AND the turn is not prohibited by law, the DRIVER MAY ONLY turn right, or turn left if both streets are one-way. — turn on red, traffic control
- C62 (PARK-CTRL-08): WHEN facing a flashing red traffic light at an intersection, the DRIVER MUST stop completely before entering the CROSSWALK or intersection and proceed only when it is safe, UNLESS a law enforcement officer directing traffic instructs otherwise. — signal-required stop
- C63 (PARK-CTRL-09): WHEN approaching an intersection on a steady yellow traffic light AND able to stop safely, the DRIVER MUST stop before entering the nearest CROSSWALK, UNLESS a law enforcement officer directing traffic instructs otherwise. — signal-required stop
- C64 (PARK-CTRL-10): WHEN a freeway ramp meter displays red to the DRIVER's ramp lane, the DRIVER MUST stop and wait for the ramp meter to allow entry, UNLESS a law enforcement officer directing traffic instructs otherwise. — ramp meter traffic control stop
- C65 (PARK-CTRL-11): WHEN approaching a stop sign that applies to the DRIVER, the DRIVER MUST come to a complete stop behind the STOP LINE if present, otherwise before the CROSSWALK, intersection, or stop sign as applicable, then YIELD to pedestrians and other vehicles before proceeding carefully, UNLESS a law enforcement officer directing traffic instructs otherwise. — stop sign required stop
- C66 (PARK-CTRL-12): WHEN approaching a yield sign AND slowing alone is not enough to YIELD to vehicles, pedestrians, or bicycles on the other road, the DRIVER SHOULD stop to let those road users proceed first. — yield sign stop
- C67 (PARK-CTRL-13): WHEN approaching a stop sign with a four-way or all-way plaque, the DRIVER MUST stop, proceed in order of arrival, and YIELD to the vehicle on the right if two vehicles arrive at the same time, UNLESS a law enforcement officer directing traffic instructs otherwise. — all-way stop sign
- C68 (PARK-CTRL-14): WHEN a traffic sign, signal, or PEDESTRIAN in the CROSSWALK requires a stop at an intersection AND there is no STOP LINE, the DRIVER MUST stop before the CROSSWALK. — stop position for traffic control
- C69 (PARK-CTRL-15): WHEN a traffic sign or signal requires a stop AND a STOP LINE is present, the DRIVER MUST stop behind the STOP LINE, UNLESS a law enforcement officer directing traffic instructs otherwise. — stop line position
- C70 (PARK-CTRL-16): WHEN a work-zone flag person directs the DRIVER to stop, the DRIVER MUST stop in the current lane without veering right or left and wait until the flag person instructs the DRIVER to proceed. — flag person traffic control stop
- C71 (PARK-RAIL-01): WHEN approaching a RAILROAD GRADE CROSSING at which a visible railroad signal or other warning device indicates an approaching train OR the crossing gate is lowered OR a flag person warns of a train or directs a stop OR an official traffic control device requires a stop OR red lights are flashing or warning bells are sounding OR an approaching train giving an audible warning is within about 1,500 feet of the crossing OR an approaching train is visible and in close proximity to the crossing, the DRIVER MUST stop 15 to 50 feet from the nearest rail. — railroad crossing stop
- C72 (PARK-RAIL-02): WHEN stopped as required at a RAILROAD GRADE CROSSING, the DRIVER MUST remain stopped until allowed to proceed or it is safe to proceed. — railroad crossing stop
- C73 (PARK-RAIL-03): WHEN approaching a RAILROAD GRADE CROSSING marked only with a CROSSBUCK or a reduce-speed sign, the DRIVER MUST look both ways, listen for a whistle, and stop if a train is approaching. — railroad crossing stop
- C74 (PARK-RAIL-04): WHEN red lights are flashing at a RAILROAD GRADE CROSSING AND a train is approaching, the DRIVER MUST stop and remain stopped until the train has passed and the lights stop flashing. — railroad crossing stop
- C75 (PARK-RAIL-05): WHEN warning lights begin flashing at a gated RAILROAD GRADE CROSSING OR a crossing gate on the DRIVER's side is lowered, the DRIVER MUST stop and remain stopped until the train has passed, the gates are raised, and any flashing crossing lights have stopped. — railroad crossing stop
- C76 (PARK-RAIL-06): WHEN about to proceed across a RAILROAD GRADE CROSSING after stopping, the DRIVER MUST make sure all tracks are clear before crossing. — railroad crossing
- C77 (PARK-RAIL-07): WHEN the vehicle is stalled on the tracks AND it cannot be restarted AND no train is approaching, the DRIVER MUST get out, try to push the vehicle off the tracks, and get help if it cannot be pushed off. — getting people out of a stuck car
- C78 (PARK-RAIL-08): WHEN the vehicle is stalled on the tracks AND a train is approaching, the DRIVER MUST get out quickly, move away from the tracks, and run toward the approaching train off to the side of the tracks to avoid flying debris. — getting people out of a stuck car
- C79 (PARK-USER-01): WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop and do not pass until the bus resumes motion, its driver signals to proceed, or its red lights stop flashing, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY and the bus is stopped in a loading zone where pedestrians are not permitted to cross. — school bus stop
- C83 (PARK-USER-05): WHEN seeing a PEDESTRIAN crossing or attempting to cross the street, the DRIVER MUST slow down, be prepared to stop, and use the horn if necessary. — yielding to pedestrians
- C84 (PARK-USER-06): WHEN a PEDESTRIAN is crossing or attempting to cross the street AND injury or danger can be avoided only by stopping, the DRIVER MUST bring the vehicle to a full stop. — yielding stop for pedestrians
- C85 (PARK-EMER-01): WHEN an emergency vehicle is sounding a siren or bell or flashing a red light AND traffic allows the DRIVER to pull to the right edge of the road, the DRIVER MUST pull to the right edge and stop to YIELD to the emergency vehicle, UNLESS the DRIVER is already in the circulating part of a ROUNDABOUT. — emergency vehicle yielding
- C89 (PARK-EMER-05): WHEN the vehicle has broken down AND it cannot be moved off the road, the DRIVER MUST get everyone out of the vehicle and off the road. — getting people out of a stuck car
- C93 (PARK-EMER-09): WHEN a tire goes flat or blows out while the vehicle is moving, the DRIVER MUST release the accelerator, apply the brakes gently rather than suddenly and hard, and steer straight ahead to a stop. — handling a blowout while driving, not parking
- C94 (PARK-EMER-10): WHEN circulating in a ROUNDABOUT AND an emergency vehicle needs to pass, the DRIVER MUST NOT stop in the circle to let the emergency vehicle pass. — emergency vehicle yielding
- C95 (PARK-EMER-11): WHEN on a ROUNDABOUT approach or exit AND an emergency vehicle needs to pass, the DRIVER MUST pull over for the emergency vehicle, after clearing the circle if already circulating. — emergency vehicle yielding
- C96 (PARK-CRSH-01): WHEN involved in a crash that injures or kills a person, the DRIVER of a motor vehicle MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if not stopped at the scene, and remain until the applicable information, license-display, and assistance duties have been met. — crash duties
- C97 (PARK-CRSH-02): WHEN involved in a crash resulting only in damage to a vehicle that is driven or attended, the DRIVER of a motor vehicle MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if not stopped at the scene, and stay until the required information is given and the license is shown if requested and available. — crash duties
- C98 (PARK-CRSH-03): WHEN a crash resulting only in damage to a driven or attended vehicle occurs on a main lane, ramp, shoulder, median, or adjacent area AND each involved vehicle can be driven normally and safely, the DRIVER involved in the crash MUST move the vehicle as soon as possible to a designated crash investigation site if available, a location on the frontage road, the nearest suitable cross street, or another suitable location. — crash duties
- C99 (PARK-CRSH-04): WHEN the vehicle collides with and damages an unattended vehicle, the DRIVER of a motor vehicle MUST stop immediately and either locate the operator or owner and give the DRIVER's name and address or securely attach a visible written notice with the DRIVER's name, address, and the circumstances of the collision. — crash duties
- C102 (PARK-POL-03): WHEN released by the officer at the end of a traffic stop, the DRIVER SHOULD give the appropriate signals and return safely to the proper traffic lane. — conduct during a traffic stop
- C103 (PARK-POL-04): WHEN approached by an authorized emergency vehicle directing the DRIVER to stop, the DRIVER MUST stop immediately, UNLESS the officer directs the DRIVER to move to a safer stopping location. — conduct during a traffic stop
- C104 (PARK-POL-05): WHEN being directed to stop by a vehicle that appears to be a law enforcement vehicle AND the DRIVER believes it is unsafe to stop immediately or doubts the vehicle is genuine, the DRIVER MUST turn on the HAZARD FLASHERS and drive slowly and carefully below the posted speed limit while finding a place to stop. — conduct during a traffic stop
- C105 (PARK-POL-06): WHEN being directed to stop by a vehicle that appears to be a law enforcement vehicle AND the DRIVER believes it is unsafe to stop immediately or doubts the vehicle is genuine, the DRIVER MAY drive to a nearby well-lighted, populated place to stop. — conduct during a traffic stop
- C106 (PARK-POL-07): WHEN stopped in an unsafe location AND an officer directs the DRIVER to move to a safer location, the DRIVER MUST follow the officer's directions. — conduct during a traffic stop
- C108 (PARK-BIKE-02): WHEN approaching an applicable stop sign OR approaching an applicable red traffic light, the CYCLIST MUST stop, UNLESS a law enforcement officer directing traffic instructs otherwise. — traffic control required stop for cyclist
- C109 (PARK-BIKE-03): WHEN about to stop the bicycle, the CYCLIST MUST signal by pointing the left arm downward. — hand-and-arm signal
- C111 (PARK-TRIP-01): WHEN on a long HIGHWAY drive, even if feeling well, the DRIVER SHOULD stop at least every two hours or every 100 miles and get out to walk around. — fatigue breaks
- C112 (PARK-TRIP-02): WHEN the DRIVER needs to make a cell phone call during a trip, the DRIVER MUST pull safely off the road before making the call. — phone use

## Extra (no gold equivalent) (9)

- C26 (PARK-SEC-01): WHEN checking the parking brake, the DRIVER SHOULD ensure it is adequate to stop and hold the car.
- C35 (PARK-PROC-01): WHEN performing the parallel parking exercise, the DRIVER taking a driving exam MAY use the vehicle's backup camera.
- C36 (PARK-PROC-02): WHEN performing the parallel parking exercise OR performing the backing exercise, the DRIVER taking a driving exam MUST NOT use an automated vehicle parking function.
- C53 (PARK-SIG-05): WHEN signaling a stop, the DRIVER MUST pump the brakes a few times to attract attention.
- C80 (PARK-USER-02): WHEN stopped behind a truck on an upgrade, the DRIVER MUST leave space for the truck to drift back and keep to the left within the lane so the truck driver can see the stopped vehicle.
- C81 (PARK-USER-03): WHEN stopping behind a motorcyclist at an intersection, signal, or crossing, the DRIVER MUST leave a safe distance behind the motorcyclist.
- C82 (PARK-USER-04): WHEN stopping behind a motorcyclist at an intersection, signal, or crossing, the DRIVER SHOULD leave a full vehicle length between the vehicle and the motorcyclist.
- C90 (PARK-EMER-06): WHEN the vehicle has broken down AND it cannot be moved off the road, the DRIVER SHOULD use portable warning devices to warn oncoming traffic.
- C92 (PARK-EMER-08): WHEN the vehicle is stopped because of a breakdown, the DRIVER MUST tie a white cloth where it can be easily seen or raise the hood if no white cloth is available.

## Covered gold rules (48)

- PARK-GEN-01 ← C28
- PARK-GEN-02 ← C27
- PARK-GEN-03 ← C29
- PARK-GEN-04 ← C31
- PARK-GEN-05 ← C54, C50
- PARK-NPSS-07 ← C7
- PARK-NPSS-09 ← C16
- PARK-NPS-01 ← C9
- PARK-NPS-02 ← C10
- PARK-NPS-03 ← C11
- PARK-NPS-04 ← C12
- PARK-NPS-05 ← C13
- PARK-NPS-06 ← C14
- PARK-NP-01 ← C15
- PARK-NP-02 ← C14
- PARK-NP-04 ← C87
- PARK-HWY-01 ← C17
- PARK-HWY-02 ← C18
- PARK-HWY-03 ← C18
- PARK-HWY-04 ← C19
- PARK-HWY-05 ← C19
- PARK-DIS-01 ← C20
- PARK-DIS-02 ← C20
- PARK-DIS-03 ← C21
- PARK-DIS-04 ← C23
- PARK-DIS-05 ← C25
- PARK-PAR-01 ← C37
- PARK-PAR-02 ← C37
- PARK-PAR-03 ← C38
- PARK-PAR-04 ← C40
- PARK-PAR-05 ← C39
- PARK-PAR-07 ← C41
- PARK-PAR-08 ← C48
- PARK-HILL-01 ← C30
- PARK-HILL-02 ← C42
- PARK-HILL-03 ← C43
- PARK-HILL-04 ← C44
- PARK-LEAVE-01 ← C45
- PARK-LEAVE-02 ← C46
- PARK-LEAVE-03 ← C49
- PARK-ENF-01 ← C100
- PARK-ENF-02 ← C101
- PARK-BRK-01 ← C88
- PARK-BRK-02 ← C91
- PARK-CO-01 ← C32
- PARK-CO-02 ← C33
- PARK-CO-03 ← C34
- PARK-BIKE-02 ← C110

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| STOP LINE | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
| RAILROAD GRADE CROSSING | (no gold equivalent) |
| CROSSBUCK | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
| HAZARD FLASHERS | (no gold equivalent) |
| YIELD | (no gold equivalent) |
