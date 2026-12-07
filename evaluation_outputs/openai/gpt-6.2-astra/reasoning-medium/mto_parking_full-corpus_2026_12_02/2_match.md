# Semantic match: mto_parking_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_parking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 75 covered, 9 partial, 6 missing |
| Extracted rules (80) | 64 match, 0 conflict, 0 duplicate, 7 out of scope, 9 extra |

## Partial gold rules (9)

- **PARK-GEN-02** (exception; conditions and exceptions): C25 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C25 (PARK-DOOR-04): WHEN leaving the vehicle after parking, the DRIVER MUST turn off the ignition and lights, remove the key and lock the door.
- **PARK-LOC-01** (exception; conditions and exceptions): C10 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C10 (PARK-LOC-05): WHEN parking along a road, the DRIVER MUST NOT park on the travelled part of the road.
- **PARK-LOC-15** (condition; conditions and exceptions): C67/C68 apply only when "visibility ... decreasing rapidly" or fog "too dense"; gold applies whenever "driving in fog OR in blowing snow OR in a whiteout".
  - gold: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
  - C67 (PARK-SPEC-12): WHEN visibility in fog is decreasing rapidly OR fog is too dense to continue, the DRIVER MUST pull completely off the travelled road, seek a safe parking area and wait for the fog to lift with emergency flashers and low beams on.
  - C68 (PARK-SPEC-13): WHEN in blowing snow or a whiteout AND visibility is near zero or decreasing rapidly, the DRIVER MUST avoid stopping on the travelled road and look for an opportunity to pull into a safe parking area to wait for conditions to improve.
- **PARK-SEC-01** (condition; conditions and exceptions): C39/C43 apply only "after parallel parking" or "on a hill"; gold applies whenever "the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C39 (PARK-PARA-12): WHEN securing the vehicle after parallel parking or making a roadside stop, the DRIVER MUST set the parking brake and select park in an automatic, or select neutral in a manual if leaving the engine running and low or reverse if turning it off.
  - C43 (PARK-HILL-04): WHEN leaving a vehicle parked on a hill, the DRIVER MUST set the parking brake, select park in an automatic or first or reverse in a manual, turn off the engine, remove the key, check traffic before opening the door and lock the vehicle.
- **PARK-COND-05** (condition; conditions and exceptions): C70 adds "AND lifting it with the foot does not work"; gold applies whenever "the gas pedal sticks".
  - gold: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
  - C70 (PARK-SPEC-15): WHEN the gas pedal sticks AND lifting it with the foot does not work, the DRIVER MUST turn on the hazards, shift to neutral, stop as soon as safely possible, preferably off the road, turn off the ignition and remain stopped while seeking help.
- **PARK-COND-07** (condition; conditions and exceptions): C70 adds "AND lifting it with the foot does not work"; gold applies whenever "the gas pedal sticks".
  - gold: WHEN the gas pedal sticks, the DRIVER SHOULD stop off the road where possible.
  - C70 (PARK-SPEC-15): WHEN the gas pedal sticks AND lifting it with the foot does not work, the DRIVER MUST turn on the hazards, shift to neutral, stop as soon as safely possible, preferably off the road, turn off the ignition and remain stopped while seeking help.
- **PARK-PULL-03** (action; faithfulness): C63 says "keep ... intersections ... clear" but omits gold's "stop parallel to the roadway" (only in its note).
  - gold: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER SHOULD stop parallel to the roadway and clear of any intersections, including highway on and off ramps.
  - C63 (PARK-SPEC-08): WHEN pulling aside for an approaching emergency vehicle, the DRIVER MUST keep the shoulder, intersections and highway ramps clear rather than driving onto or stopping on the shoulder.
- **PARK-PULL-04** (exception; conditions and exceptions): C63 has no exception; gold adds "UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over".
  - gold: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder of the roadway, UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over.
  - C63 (PARK-SPEC-08): WHEN pulling aside for an approaching emergency vehicle, the DRIVER MUST keep the shoulder, intersections and highway ramps clear rather than driving onto or stopping on the shoulder.
- **PARK-PULL-05** (condition; conditions and exceptions): C63 applies "pulling aside for an approaching emergency vehicle"; gold applies "approaching a stopped EMERGENCY VEHICLE or tow truck".
  - gold: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
  - C63 (PARK-SPEC-08): WHEN pulling aside for an approaching emergency vehicle, the DRIVER MUST keep the shoulder, intersections and highway ramps clear rather than driving onto or stopping on the shoulder.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-PULL-07: WHEN the vehicle is being pulled over by a police officer or other enforcement officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS the officer directs the DRIVER to stop elsewhere OR the DRIVER turns and stops on a side street with less traffic in the immediate vicinity.
- PARK-PULL-09: WHEN the vehicle is being pulled over by a police officer or other enforcement officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street, UNLESS the officer directs the DRIVER to stop elsewhere.

## Duplicates (0)

None.

## Out of scope (7)

- C23 (PARK-DOOR-02): WHEN opening the driver's door after parking, the DRIVER SHOULD use the right hand to open it and check over the shoulder. — hand used to open the door is a human-only action
- C33 (PARK-PARA-06): WHEN slowing to PARALLEL PARK, the DRIVER MUST reduce speed steadily without coasting with the clutch pedal depressed in a manual vehicle. — coasting with the clutch is out of scope per scope notes
- C44 (PARK-STOP-01): WHEN braking for a planned roadside stop, the DRIVER MUST use the right foot and press the brake pedal firmly and evenly. — which foot presses the brake is a human-only action
- C49 (PARK-STOP-06): WHEN slowing for a roadside stop, the DRIVER of a manual vehicle MUST NOT coast with the clutch pedal depressed. — coasting with the clutch is out of scope per scope notes
- C59 (PARK-SPEC-04): WHEN experiencing a warning sign of serious drowsiness, the DRIVER MUST pull off the road, park in a safe, secure place, use a well-lit rest stop or truck stop on a busy road, lock the doors, close the windows and take a nap. — triggered by driver drowsiness, a human state
- C79 (PARK-SPEC-24): WHEN needing to stop on a trail, the DRIVER of a snowmobile MUST choose a location where the snowmobile will be visible and pull over as far right as possible. — snowmobile stopping on trails is out of scope per scope notes
- C80 (PARK-SPEC-25): WHEN parking on a trail with a group of snowmobilers, the DRIVER of a snowmobile SHOULD park the snowmobiles in single file and leave them running for visibility at night. — snowmobile parking on trails is out of scope per scope notes

## Extra (no gold equivalent) (9)

- C6 (PARK-LOC-01): WHEN approaching an intersection on a main road AND traffic blocks the intersection, the DRIVER MUST stop before entering and wait for traffic ahead to move on, UNLESS turning left or right.
- C21 (PARK-ACC-03): WHEN leaving the vehicle parked at an Ontario airport for a flight, the DRIVER using a traveller permit MUST place the traveller permit on the dashboard or sun visor and take the regular permit along.
- C27 (PARK-DOOR-06): WHEN parked for more than 10 seconds, the DRIVER SHOULD turn off the engine.
- C61 (PARK-SPEC-06): WHEN needing to respond personally to a call or text or to make a call or send a text using a hand-held phone, the DRIVER MUST carefully pull over to a safe area before using the phone, UNLESS calling 911 in an emergency.
- C65 (PARK-SPEC-10): WHEN stopped to let an emergency vehicle pass, the DRIVER MUST wait for it to pass, watch for additional emergency vehicles, check that the way is clear and signal before re-entering traffic.
- C69 (PARK-SPEC-14): WHEN the vehicle has been brought to a stop after its brakes failed, the DRIVER MUST NOT drive away.
- C75 (PARK-SPEC-20): WHEN involved in a collision, the DRIVER MUST remain at the scene or return immediately and give all possible assistance.
- C76 (PARK-SPEC-21): WHEN not personally involved in a collision AND police or other officials have not arrived, the DRIVER SHOULD stop to offer help.
- C78 (PARK-SPEC-23): WHEN holding up a line of traffic, the DRIVER towing a trailer MUST signal and pull over to let the other vehicles pass.

## Covered gold rules (75)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C26
- PARK-LOC-03 ← C11
- PARK-LOC-04 ← C12
- PARK-LOC-05 ← C13
- PARK-LOC-06 ← C14
- PARK-LOC-07 ← C15
- PARK-LOC-08 ← C16
- PARK-LOC-09 ← C16
- PARK-LOC-10 ← C17
- PARK-LOC-11 ← C18
- PARK-LOC-12 ← C60
- PARK-LOC-13 ← C72
- PARK-LOC-14 ← C58
- PARK-LOC-16 ← C7
- PARK-LOC-17 ← C8
- PARK-LOC-18 ← C9
- PARK-SIGN-01 ← C2
- PARK-SIGN-02 ← C3
- PARK-SIGN-03 ← C4
- PARK-SIGN-04 ← C5
- PARK-ACC-01 ← C19
- PARK-ACC-02 ← C20
- PARK-DOOR-01 ← C22
- PARK-DOOR-02 ← C22
- PARK-DOOR-03 ← C24
- PARK-DOOR-04 ← C73
- PARK-PAR-01 ← C28
- PARK-PAR-02 ← C29
- PARK-PAR-03 ← C30
- PARK-PAR-04 ← C31
- PARK-PAR-05 ← C32
- PARK-PAR-06 ← C34
- PARK-PAR-07 ← C35
- PARK-PAR-08 ← C36, C38
- PARK-PAR-09 ← C37, C38
- PARK-PAR-10 ← C32
- PARK-PAR-11 ← C32
- PARK-HILL-01 ← C40
- PARK-HILL-02 ← C41
- PARK-HILL-03 ← C42
- PARK-RS-01 ← C45
- PARK-RS-02 ← C46
- PARK-RS-03 ← C47, C48
- PARK-RS-04 ← C47
- PARK-RS-05 ← C47
- PARK-RS-06 ← C50
- PARK-RS-07 ← C39
- PARK-RS-08 ← C39
- PARK-RS-10 ← C45
- PARK-RS-11 ← C46
- PARK-RS-12 ← C47
- PARK-OUT-01 ← C51
- PARK-OUT-02 ← C52
- PARK-OUT-03 ← C53
- PARK-OUT-04 ← C51
- PARK-OUT-05 ← C54
- PARK-OUT-06 ← C55
- PARK-OUT-07 ← C55
- PARK-OUT-08 ← C52
- PARK-OUT-09 ← C51
- PARK-COND-01 ← C67
- PARK-COND-02 ← C67
- PARK-COND-03 ← C72
- PARK-COND-04 ← C68
- PARK-COND-06 ← C71
- PARK-COND-08 ← C74
- PARK-COND-09 ← C77
- PARK-PULL-01 ← C62
- PARK-PULL-02 ← C62
- PARK-PULL-06 ← C66
- PARK-PULL-08 ← C63
- PARK-PULL-10 ← C56
- PARK-PULL-11 ← C57
- PARK-PULL-12 ← C64

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CROSSWALK | CROSSWALK |
| ACCESSIBLE PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARK | PARALLEL PARKING |
| BLIND SPOT | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
