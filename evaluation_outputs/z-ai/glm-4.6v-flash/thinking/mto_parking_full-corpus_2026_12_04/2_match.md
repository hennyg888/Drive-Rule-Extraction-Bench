# Semantic match: mto_parking_full-corpus_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 20 covered, 11 partial, 59 missing |
| Extracted rules (12) | 12 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (11)

- **PARK-LOC-01** (exception; conditions and exceptions): C1 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C1 (PARK-PROHIBITED-01): WHEN on a road, the DRIVER MUST NOT park on the travelled part.
- **PARK-ACC-01** (exception; conditions and exceptions): C9 only requires "display an Accessible Parking Permit"; gold requires a permit "belonging to the DRIVER or to one of the passengers".
  - gold: WHEN at a parking space designated for people with disabilities, the DRIVER MUST NOT PARK there, UNLESS a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle.
  - C9 (PARK-PERMITTED-09): WHEN parking in a space designated for people with disabilities, the DRIVER MUST display an Accessible Parking Permit in the windshield of the vehicle.
- **PARK-DOOR-02** (action; faithfulness): C8 only says "MUST NOT open the door in the path of a cyclist"; gold also requires checking traffic, looking behind, mirrors and blind spots.
  - gold: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
  - C8 (PARK-PROHIBITED-08): WHEN opening the driver's door next to traffic, the DRIVER MUST NOT open the door in the path of a cyclist.
- **PARK-PAR-05** (action; faithfulness): C10 only says "check traffic beside and behind"; gold adds "check the mirror before slowing down and check the blind spot".
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
  - C10 (PARK-PROCEDURE-10): WHEN attempting to parallel park on the right-hand side of the road, the DRIVER MUST find a space approximately one and one-half times longer than the vehicle, check traffic beside and behind, signal, drive alongside the vehicle ahead leaving about a metre, stop when rear bumper is in line, reverse into space turning steering fully toward curb, straighten wheels when outside rear corner is visible, turn steering fully toward road to align with curb, drive forward to straighten if needed, set parking brake and move gear selector into park or reverse, turn off engine, remove key, check traffic before opening door.
- **PARK-SEC-01** (condition; conditions and exceptions): C10 and C11 set the brake and gear only when parallel or hill parking; gold applies "WHEN the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C10 (PARK-PROCEDURE-10): WHEN attempting to parallel park on the right-hand side of the road, the DRIVER MUST find a space approximately one and one-half times longer than the vehicle, check traffic beside and behind, signal, drive alongside the vehicle ahead leaving about a metre, stop when rear bumper is in line, reverse into space turning steering fully toward curb, straighten wheels when outside rear corner is visible, turn steering fully toward road to align with curb, drive forward to straighten if needed, set parking brake and move gear selector into park or reverse, turn off engine, remove key, check traffic before opening door.
  - C11 (PARK-PROCEDURE-11): WHEN parking on a hill, the DRIVER MUST turn the front wheels towards the curb or right shoulder when facing downhill, turn the wheels towards the road when facing uphill with a curb, turn the wheels sharply to the right when facing uphill without a curb, and set the parking brake and move the gear selector into park or reverse as appropriate.
- **PARK-RS-01** (action; faithfulness): C12 only says "check mirrors and blind spot"; gold adds "scan for signs" and "scan the road for traffic approaching from the front and rear".
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C12 (STOP-PROCEDURE-12): WHEN stopping by the side of the road, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing, steer to the curb, stop parallel to it, turn off signal and turn on hazard lights, set parking brake and move gear selector into park or neutral; when resuming, release parking brake, select gear, turn off hazard lights and turn on left-turn signal, check mirrors and blind spot, accelerate smoothly to blend with traffic.
- **PARK-RS-02** (exception; conditions and exceptions): C12 says "turn on signal before slowing" without gold's exception "UNLESS vehicles are waiting to enter the road".
  - gold: WHEN making a ROADSIDE STOP, the DRIVER MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
  - C12 (STOP-PROCEDURE-12): WHEN stopping by the side of the road, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing, steer to the curb, stop parallel to it, turn off signal and turn on hazard lights, set parking brake and move gear selector into park or neutral; when resuming, release parking brake, select gear, turn off hazard lights and turn on left-turn signal, check mirrors and blind spot, accelerate smoothly to blend with traffic.
- **PARK-RS-03** (action; faithfulness): C12 says "stop parallel to it"; gold adds "not more than about 30 centimetres from it".
  - gold: WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres from it.
  - C12 (STOP-PROCEDURE-12): WHEN stopping by the side of the road, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing, steer to the curb, stop parallel to it, turn off signal and turn on hazard lights, set parking brake and move gear selector into park or neutral; when resuming, release parking brake, select gear, turn off hazard lights and turn on left-turn signal, check mirrors and blind spot, accelerate smoothly to blend with traffic.
- **PARK-RS-07** (action; faithfulness): C12 says "park or neutral" without tying gears to transmission; gold requires P for automatic transmission.
  - gold: WHEN stopped for a ROADSIDE STOP in a vehicle with an automatic transmission, the DRIVER MUST put the gear selector in P and set the parking brake.
  - C12 (STOP-PROCEDURE-12): WHEN stopping by the side of the road, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing, steer to the curb, stop parallel to it, turn off signal and turn on hazard lights, set parking brake and move gear selector into park or neutral; when resuming, release parking brake, select gear, turn off hazard lights and turn on left-turn signal, check mirrors and blind spot, accelerate smoothly to blend with traffic.
- **PARK-RS-08** (action; faithfulness): C12 says "park or neutral"; gold says neutral if engine running, "low or reverse if turning off the engine".
  - gold: WHEN stopped for a ROADSIDE STOP in a vehicle with a manual transmission, the DRIVER MUST set the parking brake and shift into neutral if not turning off the engine, or into low or reverse if turning off the engine.
  - C12 (STOP-PROCEDURE-12): WHEN stopping by the side of the road, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing, steer to the curb, stop parallel to it, turn off signal and turn on hazard lights, set parking brake and move gear selector into park or neutral; when resuming, release parking brake, select gear, turn off hazard lights and turn on left-turn signal, check mirrors and blind spot, accelerate smoothly to blend with traffic.
- **PARK-OUT-05** (condition; conditions and exceptions): C12 covers only resuming from a roadside stop; gold also applies when pulling out of "a parallel-parking space".
  - gold: WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.
  - C12 (STOP-PROCEDURE-12): WHEN stopping by the side of the road, the DRIVER MUST check mirrors and blind spot, turn on signal before slowing, steer to the curb, stop parallel to it, turn off signal and turn on hazard lights, set parking brake and move gear selector into park or neutral; when resuming, release parking brake, select gear, turn off hazard lights and turn on left-turn signal, check mirrors and blind spot, accelerate smoothly to blend with traffic.

## Conflicting extracted rules (0)


## Missing gold rules (59)

- PARK-GEN-01: WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking.
- PARK-GEN-02: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
- PARK-GEN-03: WHEN the vehicle has been parked, the DRIVER MUST NOT leave children or animals in the vehicle.
- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-13: WHEN the vehicle has trouble on a freeway, the DRIVER MUST NOT stop in the driving lanes.
- PARK-LOC-14: WHEN the DRIVER misses a freeway exit, the DRIVER MUST NOT stop on the freeway.
- PARK-LOC-15: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-ACC-02: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-01: WHEN the vehicle is parked, the DRIVER MUST NOT open a door without first making sure that doing so will not endanger any other person or vehicle or interfere with traffic.
- PARK-DOOR-03: WHEN a door of the stopped vehicle needs to be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-01: WHEN parking on a road where parking is allowed, the DRIVER MUST PARK parallel to the curb, UNLESS signs say that vehicles should be PARKED at an angle.
- PARK-PAR-02: WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise.
- PARK-PAR-03: WHEN on a one-way road where parking is allowed, the DRIVER MAY use PARALLEL PARKING on either side of the road, UNLESS signs say otherwise.
- PARK-PAR-07: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
- PARK-PAR-09: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
- PARK-PAR-10: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-04: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
- PARK-RS-05: WHEN making a ROADSIDE STOP, the DRIVER MUST NOT stop where the vehicle will block an entrance or other traffic.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-11: WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-OUT-01: WHEN moving from a PARKED position, the DRIVER MUST signal, check for traffic, and pull out only when it is safe.
- PARK-OUT-06: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST turn off the left-turn signal as soon as the vehicle is back on the road.
- PARK-OUT-07: WHEN the DRIVER has left a parallel-parking space, the DRIVER MUST turn off the turn signal.
- PARK-OUT-08: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
- PARK-OUT-09: WHEN just before pulling out of a parallel-parking space, the DRIVER MUST check the mirrors and blind spot.
- PARK-COND-01: WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift.
- PARK-COND-02: WHEN stopped completely off the road because the fog is too dense to continue, the DRIVER MUST turn on the HAZARD LIGHTS and keep the low-beam headlights on.
- PARK-COND-03: WHEN there is a first sign of vehicle trouble on a freeway, the DRIVER MUST check the mirrors, put on the HAZARD LIGHTS, take the foot off the gas pedal and pull over to the nearest shoulder as quickly as possible.
- PARK-COND-04: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
- PARK-COND-05: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
- PARK-COND-06: WHEN the headlights go out and stay out, the DRIVER MUST turn on the HAZARD LIGHTS and bring the vehicle to a safe stop off the road.
- PARK-COND-07: WHEN the gas pedal sticks, the DRIVER SHOULD stop off the road where possible.
- PARK-COND-08: WHEN a tire blows out, the DRIVER MUST take the foot off the gas pedal to slow down, steer the vehicle firmly in the intended direction and bring the vehicle to a stop off the road.
- PARK-COND-09: WHEN in a collision where no one is injured AND the vehicles are drivable, the DRIVER MUST move the vehicles as far off the road as possible.
- PARK-PULL-01: WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is bringing the vehicle to a stop, the DRIVER MUST stop as near as is practical to the right-hand curb or edge of the roadway, UNLESS the road is a one-way road or a divided highway having more than two lanes of traffic.
- PARK-PULL-02: WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is on a one-way road or a divided highway having more than two lanes of traffic, the DRIVER MUST stop as near as is practical to the closest curb or edge of the roadway.
- PARK-PULL-03: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER SHOULD stop parallel to the roadway and clear of any intersections, including highway on and off ramps.
- PARK-PULL-04: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder of the roadway, UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over.
- PARK-PULL-05: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
- PARK-PULL-06: WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop.
- PARK-PULL-07: WHEN the vehicle is being pulled over by a police officer or other enforcement officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS the officer directs the DRIVER to stop elsewhere OR the DRIVER turns and stops on a side street with less traffic in the immediate vicinity.
- PARK-PULL-08: WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder.
- PARK-PULL-09: WHEN the vehicle is being pulled over by a police officer or other enforcement officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street, UNLESS the officer directs the DRIVER to stop elsewhere.
- PARK-PULL-10: WHEN in a roundabout AND an EMERGENCY VEHICLE approaches, the DRIVER MUST exit at the DRIVER's intended exit and proceed beyond the traffic island at that exit before pulling over.
- PARK-PULL-11: WHEN approaching a roundabout that the DRIVER has not yet entered AND an EMERGENCY VEHICLE approaches, the DRIVER MUST pull over to the right if possible and wait until the EMERGENCY VEHICLE has passed.
- PARK-PULL-12: WHEN in an intersection AND preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (20)

- PARK-LOC-03 ← C2
- PARK-LOC-04 ← C3
- PARK-LOC-05 ← C4
- PARK-LOC-06 ← C4
- PARK-LOC-07 ← C4
- PARK-LOC-08 ← C5
- PARK-LOC-09 ← C5
- PARK-LOC-10 ← C6
- PARK-LOC-11 ← C7
- PARK-PAR-04 ← C10
- PARK-PAR-06 ← C10
- PARK-PAR-08 ← C10
- PARK-HILL-01 ← C11
- PARK-HILL-02 ← C11
- PARK-HILL-03 ← C11
- PARK-RS-06 ← C12
- PARK-RS-12 ← C12
- PARK-OUT-02 ← C12
- PARK-OUT-03 ← C12
- PARK-OUT-04 ← C12

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PARKING SPACE | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| CURB | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
