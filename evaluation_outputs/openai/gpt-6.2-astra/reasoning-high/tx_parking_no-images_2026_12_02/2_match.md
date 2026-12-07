# Semantic match: tx_parking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 45 covered, 11 partial, 3 missing |
| Extracted rules (92) | 54 match, 0 conflict, 0 duplicate, 34 out of scope, 4 extra |

## Partial gold rules (11)

- **PARK-NPSS-01** (strength; strength): C3 says "SHOULD NOT park, stop, or let the vehicle stand"; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C3 (PARK-SITE-03): WHEN on the road side of a vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT park, stop, or let the vehicle stand idling.
- **PARK-NPSS-02** (strength; strength): C4 says "SHOULD NOT park, stop" on sidewalk or crosswalk; gold says "MUST NOT PARK, STOP".
  - gold: WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C4 (PARK-SITE-04): WHEN on a sidewalk OR on a crosswalk, the DRIVER SHOULD NOT park, stop, or let the vehicle stand idling, UNLESS the vehicle is a bicycle on a sidewalk AND it does not impede the normal and reasonable movement of pedestrians or other sidewalk traffic.
- **PARK-NPSS-03** (strength; strength): C5 says "SHOULD NOT park, stop" within an intersection; gold says "MUST NOT".
  - gold: WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C5 (PARK-SITE-05): WHEN within an intersection, the DRIVER SHOULD NOT park, stop, or let the vehicle stand idling.
- **PARK-NPSS-04** (strength; strength): C6 says "SHOULD NOT park, stop" near a safety zone; gold says "MUST NOT".
  - gold: WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C6 (PARK-SITE-06): WHEN between a safety zone and the adjacent curb OR within 30 feet of a point on the curb immediately opposite the end of a safety zone, the DRIVER SHOULD NOT park, stop, or let the vehicle stand idling.
- **PARK-NPSS-05** (strength; strength): C7 says "SHOULD NOT park, stop" by an excavation; gold says "MUST NOT".
  - gold: WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C7 (PARK-SITE-07): WHEN alongside or opposite a street excavation or obstruction AND stopping there would obstruct traffic, the DRIVER SHOULD NOT park, stop, or let the vehicle stand idling.
- **PARK-NPSS-06** (strength; strength): C8 says "SHOULD NOT park, stop" on bridges or tunnels; gold says "MUST NOT".
  - gold: WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.
  - C8 (PARK-SITE-08): WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT park, stop, or let the vehicle stand idling.
- **PARK-NPSS-07** (strength; strength): C9 says "SHOULD NOT park or let the vehicle stand" on tracks; gold says "MUST NOT PARK ... or STAND".
  - gold: WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling.
  - C9 (PARK-SITE-09): WHEN on any railroad track, the DRIVER SHOULD NOT park or let the vehicle stand idling.
  - C79 (PARK-RAIL-05): WHEN traversing a railroad crossing, the DRIVER MUST NOT stop on the tracks.
- **PARK-NPSS-10** (action; faithfulness): C18 says "MUST NOT stop or park" on light-rail tracks; gold says "MUST NOT drive, STOP or PARK".
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C18 (PARK-SITE-18): WHEN on light-rail tracks, the DRIVER MUST NOT stop or park the vehicle.
- **PARK-NP-03** (action; faithfulness): C1 says only "MUST NOT park on that street"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C1 (PARK-SITE-01): WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT park on that street.
- **PARK-NP-04** (condition; conditions and exceptions): C2 limits to "choosing a parking location at an emergency scene"; gold applies "WHEN about to PARK" anywhere.
  - gold: WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.
  - C2 (PARK-SITE-02): WHEN choosing a parking location at an emergency scene, the DRIVER MUST NOT park where the vehicle interferes with an ambulance arriving at or departing from the scene.
- **PARK-BIKE-02** (exception; conditions and exceptions): C59 has no exception; gold adds "UNLESS the CYCLIST is stopping temporarily to obey signs, signals".
  - gold: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.
  - C59 (PARK-BIKE-03): WHEN choosing a place to stop, park, or repair the bicycle, the CYCLIST MUST move off the street.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PARK-HILL-02: WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.
- PARK-HILL-03: WHEN parking facing downhill next to a curb, the DRIVER MUST turn the front wheels to the curb.
- PARK-HILL-04: WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.

## Duplicates (0)

None.

## Out of scope (34)

- C21 (PARK-ACC-03): WHEN in possession of a disabled parking windshield identification card, the CARD HOLDER MUST NOT lend the card to someone else. — lending a windshield card is out of scope per scope notes
- C23 (PARK-ACC-05): WHEN dealing with disabled parking windshield identification cards, the PERSON MUST NOT make, sell, possess, or display a counterfeit card or alter a card. — counterfeiting a windshield card is out of scope per scope notes
- C33 (PARK-ROAD-08): WHEN a cell phone call must be made by the DRIVER, the DRIVER MUST pull safely off the road to make the call. — phone use is out of scope per scope notes
- C58 (PARK-BIKE-02): WHEN signaling an intended stop, the CYCLIST MUST point the left arm downward to signal the stop. — hand-and-arm signal, a human-only action
- C60 (PARK-CTRL-01): WHEN entering or crossing a road, street, or HIGHWAY from a private road, alley, building, or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching vehicles and pedestrians. — stop required by yielding, out of scope
- C61 (PARK-CTRL-02): WHEN approaching a through street from a street that ends at the intersection, the DRIVER MUST stop and YIELD to vehicles on the through street. — stop required by yielding, out of scope
- C62 (PARK-CTRL-03): WHEN approaching a school bus from either direction AND the bus displays alternately flashing red lights, the DRIVER MUST stop and not pass until the bus resumes motion, its driver signals to proceed, or the red lights stop flashing, UNLESS the bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross. — school bus stop, out of scope
- C63 (PARK-CTRL-04): WHEN facing a steady red traffic light, the DRIVER MUST stop before entering the crosswalk or intersection, UNLESS a law enforcement officer directing traffic directs otherwise OR a simultaneous green arrow permits the intended movement after yielding to vehicles and pedestrians. — signal-required stop, out of scope
- C64 (PARK-CTRL-05): WHEN facing a flashing red intersection signal, the DRIVER MUST stop completely before entering the crosswalk or intersection and proceed only when safe, UNLESS a law enforcement officer directing traffic directs otherwise. — signal-required stop, out of scope
- C65 (PARK-CTRL-06): WHEN facing a steady yellow light AND a stop can be made safely, the DRIVER MUST stop before entering the nearest crosswalk at the intersection, UNLESS a law enforcement officer directing traffic directs otherwise. — signal-required stop, out of scope
- C66 (PARK-CTRL-07): WHEN approaching a stop sign, the DRIVER MUST come to a complete stop before the crosswalk, intersection, or stop sign, YIELD to pedestrians or other vehicles, and then proceed carefully. — stop sign, out of scope
- C67 (PARK-CTRL-08): WHEN approaching a stop sign with a sign indicating all approaches must stop, the DRIVER MUST stop before proceeding in arrival order and YIELD to the vehicle on the right if the two vehicles arrive at the same time. — stop sign, out of scope
- C68 (PARK-CTRL-09): WHEN at an intersection without a stop line AND a traffic sign, traffic signal, or PEDESTRIAN in the crosswalk requires a stop, the DRIVER MUST stop before the crosswalk. — stop position for traffic control, out of scope
- C69 (PARK-CTRL-10): WHEN required to stop at a traffic sign or signal AND a white stop line is present across the lane, the DRIVER MUST stop behind the stop line. — stop line, out of scope
- C70 (PARK-CTRL-11): WHEN a work-zone flag person instructs the DRIVER to stop, the DRIVER MUST stop in the current lane without veering right or left and remain stopped until the flag person instructs the DRIVER to go forward. — traffic-control stop by flag person, out of scope
- C71 (PARK-CTRL-12): WHEN stopped behind a truck on an upgrade, the DRIVER MUST leave space in case the truck drifts back and keep to the left within the lane so its driver can see the stopped vehicle. — spacing behind trucks in traffic, not parking
- C72 (PARK-CTRL-13): WHEN stopping behind a motorcyclist at an intersection, signal, or crossing, the DRIVER MUST stop a safe distance behind the motorcyclist. — stopping distance in traffic, not parking
- C73 (PARK-CTRL-14): WHEN stopping behind a motorcyclist at an intersection, signal, or crossing, the DRIVER SHOULD leave a full vehicle length behind the motorcyclist. — stopping distance in traffic, not parking
- C74 (PARK-CTRL-15): WHEN a PEDESTRIAN is crossing or attempting to cross the street AND only stopping will avoid injury or danger to the PEDESTRIAN, the DRIVER MUST bring the vehicle to a full stop. — yielding stop for pedestrians, out of scope
- C75 (PARK-RAIL-01): WHEN a signal or other warning device indicates an approaching train OR red lights flash OR warning bells sound OR a gate is lowered OR a flag person warns of a train or directs a stop OR an official traffic-control device or signal requires a stop OR an approaching train is within about 1,500 feet of the crossing OR an approaching train is visible and in close proximity to the crossing, the DRIVER approaching a railroad grade crossing MUST stop between 15 and 50 feet from the nearest rail and remain stopped until allowed to proceed or it is safe to proceed. — railroad crossing stop, out of scope
- C76 (PARK-RAIL-02): WHEN approaching a railroad crossing marked only by a CROSSBUCK or reduce-speed sign, the DRIVER MUST look both ways, listen for a whistle, and stop if a train is approaching. — railroad crossing stop, out of scope
- C77 (PARK-RAIL-03): WHEN red lights flash at a railroad crossing, the DRIVER MUST stop and, if a train is approaching, remain stopped until it passes and the lights stop flashing. — railroad crossing stop, out of scope
- C78 (PARK-RAIL-04): WHEN lights begin flashing at a gated railroad crossing OR the crossing gate is lowered, the DRIVER MUST stop without waiting for a flashing-light gate to lower and remain stopped until the train has passed, the gates are raised, and any flashing lights have stopped flashing. — railroad crossing stop, out of scope
- C80 (PARK-EMER-01): WHEN approached by an emergency vehicle sounding a siren or bell or showing a flashing red light AND traffic allows a pull-over to the right, the DRIVER MUST YIELD by pulling to the right edge of the road and stopping, UNLESS the DRIVER is in a roundabout circle. — emergency vehicle yielding, out of scope
- C81 (PARK-EMER-02): WHEN yielding to an emergency vehicle at a roundabout, the DRIVER MUST pull over on the approach or exit and, if already in the circle, clear the circle before pulling over rather than stopping in it. — emergency vehicle yielding, out of scope
- C82 (PARK-EMER-03): WHEN involved in a motor vehicle crash resulting in injury to or death of a person, the DRIVER MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if not stopped at the scene, and remain until the required identification, license display, and assistance duties are met. — crash duties, out of scope
- C83 (PARK-EMER-04): WHEN involved in a crash resulting only in damage to a driven or attended vehicle, the DRIVER MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if not stopped at the scene, and remain to give the required information and show the license if requested and available. — crash duties, out of scope
- C84 (PARK-EMER-05): WHEN a crash damages only a driven or attended vehicle AND it occurs on a main lane, ramp, shoulder, median, or adjacent area AND every involved vehicle can be normally and safely driven, the DRIVER MUST move the vehicle as soon as possible to a designated crash investigation site if available, a location on the frontage road, the nearest suitable cross street, or another suitable location. — crash duties, out of scope
- C85 (PARK-EMER-06): WHEN the DRIVER's motor vehicle collides with and damages an unattended vehicle, the DRIVER MUST stop immediately and either locate its operator or owner and give the DRIVER's name and address, or securely attach a visible written notice to the vehicle giving the DRIVER's name, address, and the circumstances of the collision. — crash duties, out of scope
- C88 (PARK-LAW-03): WHEN stopped by law enforcement at night, the DRIVER SHOULD turn on the interior dome light. — conduct during a traffic stop, out of scope
- C89 (PARK-LAW-04): WHEN released by the law enforcement officer at the conclusion of a traffic stop, the DRIVER SHOULD give the appropriate signals and safely return to the proper lane of traffic. — conduct during a traffic stop, out of scope
- C90 (PARK-LAW-05): WHEN approached for a stop by an authorized emergency vehicle, the DRIVER MUST stop immediately. — emergency vehicle stop, out of scope
- C91 (PARK-LAW-06): WHEN the DRIVER feels the area is unsafe for an immediate police stop OR has concerns that the vehicle is not a real police vehicle, the DRIVER MAY turn on hazard lights, drive slowly and carefully below the posted limit to a nearby well-lighted, populated place to stop, and call 911 to verify the officer's identity while stopping. — conduct during a traffic stop, out of scope
- C92 (PARK-LAW-07): WHEN stopped in an unsafe location AND an officer directs the DRIVER to move to a safer location, the DRIVER MUST follow the officer's directions. — conduct during a traffic stop, out of scope

## Extra (no gold equivalent) (4)

- C42 (PARK-MAN-01): WHEN performing PARALLEL PARKING during the driving exam, the DRIVER MAY use the vehicle's back-up camera.
- C43 (PARK-MAN-02): WHEN performing PARALLEL PARKING or the backing maneuver during the driving exam, the DRIVER MUST NOT use an automated vehicle parking function.
- C46 (PARK-MAN-05): WHEN signaling a stop, the DRIVER MUST pump the brakes a few times to attract attention.
- C52 (PARK-MAN-11): WHEN completing PARALLEL PARKING at the edge of a road without a curb, the DRIVER MUST NOT park more than 18 inches from the road edge.

## Covered gold rules (45)

- PARK-GEN-01 ← C36
- PARK-GEN-02 ← C34
- PARK-GEN-03 ← C35
- PARK-GEN-04 ← C38
- PARK-GEN-05 ← C44, C45
- PARK-NPSS-08 ← C10
- PARK-NPSS-09 ← C26
- PARK-NPS-01 ← C11
- PARK-NPS-02 ← C12
- PARK-NPS-03 ← C13
- PARK-NPS-04 ← C14
- PARK-NPS-05 ← C15
- PARK-NPS-06 ← C16
- PARK-NP-01 ← C17
- PARK-NP-02 ← C16
- PARK-HWY-01 ← C27
- PARK-HWY-02 ← C28
- PARK-HWY-03 ← C28
- PARK-HWY-04 ← C29
- PARK-HWY-05 ← C30
- PARK-DIS-01 ← C19
- PARK-DIS-02 ← C24
- PARK-DIS-03 ← C20
- PARK-DIS-04 ← C22
- PARK-DIS-05 ← C25
- PARK-PAR-01 ← C47
- PARK-PAR-02 ← C47
- PARK-PAR-03 ← C48
- PARK-PAR-04 ← C50
- PARK-PAR-05 ← C49
- PARK-PAR-06 ← C53
- PARK-PAR-07 ← C54
- PARK-PAR-08 ← C51
- PARK-HILL-01 ← C37
- PARK-LEAVE-01 ← C55
- PARK-LEAVE-02 ← C56
- PARK-LEAVE-03 ← C55
- PARK-ENF-01 ← C86
- PARK-ENF-02 ← C87
- PARK-BRK-01 ← C31
- PARK-BRK-02 ← C32
- PARK-CO-01 ← C39
- PARK-CO-02 ← C40
- PARK-CO-03 ← C41
- PARK-BIKE-01 ← C57

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| CARD HOLDER | (no gold equivalent) |
| PERSON | (no gold equivalent) |
| PEDESTRIAN | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
| PARALLEL PARKING | PARALLEL PARKING |
| CROSSBUCK | (no gold equivalent) |
| YIELD | (no gold equivalent) |
