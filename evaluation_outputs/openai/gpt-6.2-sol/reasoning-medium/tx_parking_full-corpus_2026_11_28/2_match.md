# Semantic match: tx_parking_full-corpus_2026_11_28

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` (59 rules) |
| Scope notes | `gold_set/tx/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-081440-eval-match-all-tx-parking` |
| Gold rules | 55 covered, 4 partial, 0 missing |
| Extracted rules (82) | 57 match, 0 conflict, 0 duplicate, 19 out of scope, 6 extra |

## Partial gold rules (4)

- **PARK-NPSS-10** (action; faithfulness): C1 forbids to "stop, stand idling, or park" on light-rail tracks; gold also says "MUST NOT drive" on them.
  - gold: WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks.
  - C1 (PARK-LOC-01): WHEN on railroad tracks, including light-rail tracks, the DRIVER MUST NOT stop, stand idling, or park the vehicle.
- **PARK-NP-03** (action; faithfulness): C2 says only "MUST NOT park on that street"; gold says "MUST NOT drive or PARK on that street".
  - gold: WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.
  - C2 (PARK-LOC-02): WHEN a fire truck has answered an alarm on the street, the DRIVER MUST NOT park on that street.
- **PARK-BIKE-01** (strength; strength): C81 says "MAY ONLY stop, stand, or park" on the sidewalk; gold says "MAY STOP, STAND or PARK".
  - gold: WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.
  - C81 (PARK-BIKE-01): WHEN using a sidewalk to stop, stand, or park a bicycle AND the bicycle does not impede the normal and reasonable movement of pedestrians or other sidewalk traffic, the BICYCLIST MAY ONLY stop, stand, or park the bicycle on the sidewalk.
- **PARK-BIKE-02** (strength; strength): C82 says "SHOULD move off the street"; gold says "MUST move off the street".
  - gold: WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.
  - C82 (PARK-BIKE-02): WHEN choosing a place to stop, park, or repair the bicycle, the BICYCLIST SHOULD move off the street before stopping, parking, or making repairs.

## Conflicting extracted rules (0)


## Missing gold rules (0)

None.

## Duplicates (0)

None.

## Out of scope (19)

- C23 (PARK-ACC-04): WHEN issued a disabled parking windshield identification card, the DRIVER MUST NOT lend the card to another person. — lending a windshield card is out of scope per scope notes
- C25 (PARK-ACC-06): WHEN handling or displaying a disabled parking windshield identification card, the DRIVER MUST NOT make, sell, possess, or display a counterfeit card or alter a card. — counterfeiting a windshield card is out of scope per scope notes
- C29 (PARK-CTRL-03): WHEN signaling a stop, the DRIVER MAY use a hand-and-arm signal by extending the left arm well out of the window with the forearm and hand pointing down. — hand-and-arm signal is a human-only action
- C58 (PARK-ROAD-05): WHEN on a highway trip, even if feeling well, the DRIVER SHOULD stop for a break at least every two hours or every 100 miles. — fatigue breaks are out of scope
- C59 (PARK-ROAD-06): WHEN a cell-phone call must be made during a trip, the DRIVER MUST pull safely off the road before making the call. — phone use is out of scope
- C60 (PARK-EMER-01): WHEN an emergency vehicle approaches sounding a siren or bell or displaying a flashing red light AND traffic allows pulling over to the right, the DRIVER MUST yield by pulling to the right edge of the road and stopping, UNLESS the vehicle is still in the circulating part of a roundabout. — yielding to emergency vehicles is out of scope
- C61 (PARK-EMER-02): WHEN an emergency vehicle approaches sounding a siren or bell or displaying a flashing red light AND the driver cannot pull over to the right, the DRIVER MUST slow down and leave a clear path for the emergency vehicle. — yielding to emergency vehicles is out of scope
- C62 (PARK-EMER-03): WHEN the vehicle breaks down AND cannot be moved off the road, the DRIVER MUST get everyone out of the vehicle and off the road. — getting people out of a stuck car is out of scope
- C68 (PARK-EMER-09): WHEN an emergency vehicle approaches AND the vehicle is in the circulating part of a roundabout, the DRIVER MUST NOT stop for the emergency vehicle before clearing the circle. — yielding to emergency vehicles is out of scope
- C69 (PARK-EMER-10): WHEN involved in a motor vehicle crash that injures or kills a person, the DRIVER MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if the stop was not made at the scene, and remain until the required information and assistance have been provided and the license has been shown if requested and available. — crash duties are out of scope
- C70 (PARK-EMER-11): WHEN involved in a motor vehicle crash that results only in damage to a vehicle being driven or attended by a person, the DRIVER MUST stop immediately at the scene or as close as possible without obstructing traffic more than necessary, return immediately if the stop was not made at the scene, and remain until the required information has been provided and the license has been shown if requested and available. — crash duties are out of scope
- C71 (PARK-EMER-12): WHEN a crash results only in damage to a driven or attended vehicle AND the crash occurs on a main lane, ramp, shoulder, median, or adjacent area AND every vehicle involved can be driven normally and safely, the DRIVER MUST move the vehicle as soon as possible to a designated crash investigation site if available, a frontage-road location, the nearest suitable cross street, or another suitable location. — crash duties are out of scope
- C72 (PARK-EMER-13): WHEN the vehicle collides with and damages an unattended vehicle, the DRIVER MUST stop immediately and either locate its owner or operator and give the driver's name and address or securely attach a visible written notice giving the driver's name, address, and circumstances of the collision. — crash duties are out of scope
- C75 (PARK-POL-03): WHEN parked for a law enforcement stop at night, the DRIVER SHOULD turn on the interior dome light. — conduct during a traffic stop is out of scope
- C76 (PARK-POL-04): WHEN released by the law enforcement officer at the end of a traffic stop, the DRIVER SHOULD give the appropriate signals and return safely to the proper lane of traffic. — conduct during a traffic stop is out of scope
- C77 (PARK-POL-05): WHEN approached by an authorized emergency vehicle initiating a law enforcement stop, the DRIVER MUST stop immediately. — stopping for law enforcement is out of scope
- C78 (PARK-POL-06): WHEN an apparent law enforcement vehicle initiates a stop AND an immediate stop appears unsafe or the vehicle's authenticity is in doubt, the DRIVER SHOULD turn on the hazard warning lights and drive slowly and carefully below the posted speed limit while preparing to stop. — conduct during a traffic stop is out of scope
- C79 (PARK-POL-07): WHEN an apparent law enforcement vehicle initiates a stop AND an immediate stop appears unsafe or the vehicle's authenticity is in doubt, the DRIVER MAY drive to a nearby well-lighted, populated place to stop. — conduct during a traffic stop is out of scope
- C80 (PARK-POL-08): WHEN stopped in an unsafe location AND a law enforcement officer directs the vehicle to a safer location, the DRIVER MUST follow the officer's directions and move the vehicle as directed. — conduct during a traffic stop is out of scope

## Extra (no gold equivalent) (6)

- C30 (PARK-CTRL-04): WHEN signaling a stop using the brakes, the DRIVER MUST pump the brakes a few times to attract attention.
- C39 (PARK-MAN-01): WHEN performing PARALLEL PARKING during the driving exam, the DRIVER MAY use the vehicle's backup camera.
- C40 (PARK-MAN-02): WHEN performing PARALLEL PARKING or the backing exercise during the driving exam, the DRIVER MUST NOT use an automated vehicle parking function.
- C63 (PARK-EMER-04): WHEN the vehicle breaks down AND cannot be moved off the road, the DRIVER SHOULD use portable warning devices to warn oncoming traffic.
- C65 (PARK-EMER-06): WHEN the vehicle has a flat tire or blowout AND can still be moved off the road, the DRIVER MAY drive slowly off the road.
- C67 (PARK-EMER-08): WHEN stopped because of a vehicle breakdown, the DRIVER MUST tie a white cloth where it may be easily seen or raise the hood if no white cloth is available.

## Covered gold rules (55)

- PARK-GEN-01 ← C31
- PARK-GEN-02 ← C33
- PARK-GEN-03 ← C32
- PARK-GEN-04 ← C35
- PARK-GEN-05 ← C27, C28
- PARK-NPSS-01 ← C5
- PARK-NPSS-02 ← C6
- PARK-NPSS-03 ← C7
- PARK-NPSS-04 ← C8
- PARK-NPSS-05 ← C9
- PARK-NPSS-06 ← C10
- PARK-NPSS-07 ← C1
- PARK-NPSS-08 ← C11
- PARK-NPSS-09 ← C4
- PARK-NPS-01 ← C12
- PARK-NPS-02 ← C13
- PARK-NPS-03 ← C14
- PARK-NPS-04 ← C15
- PARK-NPS-05 ← C16
- PARK-NPS-06 ← C17, C19
- PARK-NP-01 ← C18
- PARK-NP-02 ← C19
- PARK-NP-04 ← C3
- PARK-HWY-01 ← C54
- PARK-HWY-02 ← C55
- PARK-HWY-03 ← C56
- PARK-HWY-04 ← C57
- PARK-HWY-05 ← C57
- PARK-DIS-01 ← C20, C21
- PARK-DIS-02 ← C21
- PARK-DIS-03 ← C22
- PARK-DIS-04 ← C24
- PARK-DIS-05 ← C26
- PARK-PAR-01 ← C41
- PARK-PAR-02 ← C41
- PARK-PAR-03 ← C42
- PARK-PAR-04 ← C44
- PARK-PAR-05 ← C43
- PARK-PAR-06 ← C45
- PARK-PAR-07 ← C46
- PARK-PAR-08 ← C53
- PARK-HILL-01 ← C34
- PARK-HILL-02 ← C47
- PARK-HILL-03 ← C48
- PARK-HILL-04 ← C49
- PARK-LEAVE-01 ← C50
- PARK-LEAVE-02 ← C51
- PARK-LEAVE-03 ← C52
- PARK-ENF-01 ← C73
- PARK-ENF-02 ← C74
- PARK-BRK-01 ← C64
- PARK-BRK-02 ← C66
- PARK-CO-01 ← C36
- PARK-CO-02 ← C37
- PARK-CO-03 ← C38

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
| PARALLEL PARKING | PARALLEL PARKING |
| HIGHWAY | HIGHWAY |
