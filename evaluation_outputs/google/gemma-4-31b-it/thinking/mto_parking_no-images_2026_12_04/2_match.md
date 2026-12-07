# Semantic match: mto_parking_no-images_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 14 covered, 20 partial, 56 missing |
| Extracted rules (24) | 23 match, 0 conflict, 0 duplicate, 1 out of scope, 0 extra |

## Partial gold rules (20)

- **PARK-GEN-02** (strength; strength): C9 says "SHOULD turn off the ignition and the lights"; gold says "MUST turn off the ignition and the lights".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C9 (PARK-GEN-09): WHEN parking a vehicle, the DRIVER SHOULD turn off the ignition and the lights, remove the key and lock the door.
- **PARK-LOC-01** (exception; conditions and exceptions): C1 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C1 (PARK-GEN-01): WHEN parking, the DRIVER MUST NOT park on the TRAVELLED PART of a road.
- **PARK-DOOR-01** (strength; strength): C8 says "SHOULD NOT endanger any other person"; gold says "MUST NOT open a door without first making sure".
  - gold: WHEN the vehicle is parked, the DRIVER MUST NOT open a door without first making sure that doing so will not endanger any other person or vehicle or interfere with traffic.
  - C8 (PARK-GEN-08): WHEN opening the door of a parked vehicle, the DRIVER SHOULD NOT endanger any other person or vehicle or interfere with traffic.
- **PARK-PAR-02** (exception; conditions and exceptions): C12 excepts "UNLESS signs say otherwise"; gold excepts "UNLESS the road is a one-way road AND no signs say otherwise".
  - gold: WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise.
  - C12 (PARK-PARA-01): WHEN parallel parking, the DRIVER MUST park on the right side of the road in the direction of traffic, UNLESS signs say otherwise.
- **PARK-SEC-01** (condition; conditions and exceptions): C17 applies only "WHEN parking on a hill"; gold applies "WHEN the vehicle has been properly PARKED" anywhere.
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C17 (PARK-HILL-04): WHEN parking on a hill, the DRIVER MUST set the parking brake, move the gear selector into park (or shift into first or reverse gear for manual transmission), turn off the engine, remove the key, and lock the vehicle.
- **PARK-HILL-01** (strength; strength): C14 says "SHOULD turn the front wheels"; gold says "MUST turn the front wheels towards the curb".
  - gold: WHEN parking facing downhill, the DRIVER MUST turn the front wheels towards the curb or right shoulder.
  - C14 (PARK-HILL-01): WHEN parking facing downhill, the DRIVER SHOULD turn the front wheels towards the curb or right shoulder.
- **PARK-HILL-02** (strength; strength): C15 says "SHOULD turn the steering wheel to the left"; gold says "MUST".
  - gold: WHEN parking facing uphill with a curb, the DRIVER MUST turn the steering wheel to the left so the wheels are turned towards the road.
  - C15 (PARK-HILL-02): WHEN parking facing uphill with a curb, the DRIVER SHOULD turn the steering wheel to the left.
- **PARK-HILL-03** (strength; strength): C16 says "SHOULD turn the wheels sharply to the right"; gold says "MUST".
  - gold: WHEN parking facing uphill without a curb, the DRIVER MUST turn the wheels sharply to the right.
  - C16 (PARK-HILL-03): WHEN parking facing uphill without a curb, the DRIVER SHOULD turn the wheels sharply to the right.
- **PARK-RS-02** (strength; strength): C18 says "SHOULD ... signal before slowing down"; gold says "MUST turn on the signal before slowing down".
  - gold: WHEN making a ROADSIDE STOP, the DRIVER MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
  - C18 (PARK-STOP-01): WHEN making a ROADSIDE STOP, the DRIVER SHOULD check mirrors and blind spot, signal before slowing down (unless vehicles are waiting to enter), steer to the side and stop parallel to the curb or edge of the road within 30 centimetres, turn off the signal, and turn on hazard lights.
- **PARK-RS-03** (strength; strength): C18 says "SHOULD ... stop parallel to the curb ... within 30 centimetres"; gold says "MUST".
  - gold: WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres from it.
  - C18 (PARK-STOP-01): WHEN making a ROADSIDE STOP, the DRIVER SHOULD check mirrors and blind spot, signal before slowing down (unless vehicles are waiting to enter), steer to the side and stop parallel to the curb or edge of the road within 30 centimetres, turn off the signal, and turn on hazard lights.
- **PARK-RS-06** (strength; strength): C18 says "SHOULD ... turn off the signal, and turn on hazard lights"; gold says "MUST".
  - gold: WHEN stopped for a ROADSIDE STOP, the DRIVER MUST turn off the turn signal and turn on the HAZARD LIGHTS.
  - C18 (PARK-STOP-01): WHEN making a ROADSIDE STOP, the DRIVER SHOULD check mirrors and blind spot, signal before slowing down (unless vehicles are waiting to enter), steer to the side and stop parallel to the curb or edge of the road within 30 centimetres, turn off the signal, and turn on hazard lights.
- **PARK-RS-12** (strength; strength): C18 says "SHOULD ... steer to the side"; gold says "MUST steer to the side of the road".
  - gold: WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.
  - C18 (PARK-STOP-01): WHEN making a ROADSIDE STOP, the DRIVER SHOULD check mirrors and blind spot, signal before slowing down (unless vehicles are waiting to enter), steer to the side and stop parallel to the curb or edge of the road within 30 centimetres, turn off the signal, and turn on hazard lights.
- **PARK-OUT-01** (action; faithfulness): C10 says "signal and check for traffic"; gold adds "pull out only when it is safe".
  - gold: WHEN moving from a PARKED position, the DRIVER MUST signal, check for traffic, and pull out only when it is safe.
  - C10 (PARK-GEN-10): WHEN moving from a parked position, the DRIVER MUST signal and check for traffic.
- **PARK-OUT-02** (strength; strength): C19 says "SHOULD release the parking brake, select gear"; gold says "MUST".
  - gold: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.
  - C19 (PARK-STOP-02): WHEN pulling out from a ROADSIDE STOP, the DRIVER SHOULD release the parking brake, select gear, turn off flashers, turn on left-turn signal, check mirrors and left blind spot, accelerate to blend with traffic, and turn off the signal once back on the road.
- **PARK-OUT-03** (strength; strength): C19 says "SHOULD ... turn off flashers, turn on left-turn signal"; gold says "MUST".
  - gold: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST turn off the HAZARD LIGHTS and turn on the left-turn signal.
  - C19 (PARK-STOP-02): WHEN pulling out from a ROADSIDE STOP, the DRIVER SHOULD release the parking brake, select gear, turn off flashers, turn on left-turn signal, check mirrors and left blind spot, accelerate to blend with traffic, and turn off the signal once back on the road.
- **PARK-OUT-04** (strength; strength): C19 says "SHOULD ... check mirrors and left blind spot"; gold says "MUST check the mirrors and blind spot".
  - gold: WHEN just before pulling away from a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to make sure the way is clear of vehicles and cyclists.
  - C19 (PARK-STOP-02): WHEN pulling out from a ROADSIDE STOP, the DRIVER SHOULD release the parking brake, select gear, turn off flashers, turn on left-turn signal, check mirrors and left blind spot, accelerate to blend with traffic, and turn off the signal once back on the road.
- **PARK-OUT-06** (strength; strength): C19 says "SHOULD ... turn off the signal once back on the road"; gold says "MUST".
  - gold: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST turn off the left-turn signal as soon as the vehicle is back on the road.
  - C19 (PARK-STOP-02): WHEN pulling out from a ROADSIDE STOP, the DRIVER SHOULD release the parking brake, select gear, turn off flashers, turn on left-turn signal, check mirrors and left blind spot, accelerate to blend with traffic, and turn off the signal once back on the road.
- **PARK-COND-01** (strength; strength): C23 says "SHOULD pull completely off the road"; gold says "MUST pull off the road into a safe parking area".
  - gold: WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift.
  - C23 (PARK-SITU-02): WHEN visibility is too dense due to fog or blowing snow, the DRIVER SHOULD pull completely off the road and park in a safe parking area.
- **PARK-COND-03** (action; faithfulness): C21 only says "pull over to the nearest shoulder"; gold adds "check the mirrors, put on the HAZARD LIGHTS, take the foot off the gas".
  - gold: WHEN there is a first sign of vehicle trouble on a freeway, the DRIVER MUST check the mirrors, put on the HAZARD LIGHTS, take the foot off the gas pedal and pull over to the nearest shoulder as quickly as possible.
  - C21 (PARK-FRAY-02): WHEN experiencing trouble on a freeway, the DRIVER MUST pull over to the nearest shoulder as quickly as possible AND MUST NOT stop in the driving lanes.
- **PARK-COND-04** (strength; strength): C23 says "SHOULD pull completely off the road" in blowing snow; gold says "MUST look for an opportunity to pull off".
  - gold: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
  - C23 (PARK-SITU-02): WHEN visibility is too dense due to fog or blowing snow, the DRIVER SHOULD pull completely off the road and park in a safe parking area.

## Conflicting extracted rules (0)


## Missing gold rules (56)

- PARK-GEN-01: WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking.
- PARK-GEN-03: WHEN the vehicle has been parked, the DRIVER MUST NOT leave children or animals in the vehicle.
- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-ACC-02: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-02: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
- PARK-DOOR-03: WHEN a door of the stopped vehicle needs to be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-01: WHEN parking on a road where parking is allowed, the DRIVER MUST PARK parallel to the curb, UNLESS signs say that vehicles should be PARKED at an angle.
- PARK-PAR-04: WHEN choosing a space for PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle.
- PARK-PAR-05: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
- PARK-PAR-06: WHEN getting into position for PARALLEL PARKING, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle.
- PARK-PAR-07: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
- PARK-PAR-08: WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels while continuing to reverse when the outside rear corner of the parked vehicle in front of the space can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.
- PARK-PAR-09: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
- PARK-PAR-10: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-01: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
- PARK-RS-04: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
- PARK-RS-05: WHEN making a ROADSIDE STOP, the DRIVER MUST NOT stop where the vehicle will block an entrance or other traffic.
- PARK-RS-07: WHEN stopped for a ROADSIDE STOP in a vehicle with an automatic transmission, the DRIVER MUST put the gear selector in P and set the parking brake.
- PARK-RS-08: WHEN stopped for a ROADSIDE STOP in a vehicle with a manual transmission, the DRIVER MUST set the parking brake and shift into neutral if not turning off the engine, or into low or reverse if turning off the engine.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-11: WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-OUT-05: WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.
- PARK-OUT-07: WHEN the DRIVER has left a parallel-parking space, the DRIVER MUST turn off the turn signal.
- PARK-OUT-08: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
- PARK-OUT-09: WHEN just before pulling out of a parallel-parking space, the DRIVER MUST check the mirrors and blind spot.
- PARK-COND-02: WHEN stopped completely off the road because the fog is too dense to continue, the DRIVER MUST turn on the HAZARD LIGHTS and keep the low-beam headlights on.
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

## Out of scope (1)

- C22 (PARK-SITU-01): WHEN feeling drowsy, the DRIVER SHOULD pull off the road and park the vehicle in a safe, secure place. — triggered by the driver's drowsiness, a human state

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (14)

- PARK-LOC-03 ← C2
- PARK-LOC-04 ← C3
- PARK-LOC-05 ← C4
- PARK-LOC-06 ← C4
- PARK-LOC-07 ← C4
- PARK-LOC-08 ← C5
- PARK-LOC-09 ← C5
- PARK-LOC-10 ← C6
- PARK-LOC-11 ← C7
- PARK-LOC-13 ← C21
- PARK-LOC-14 ← C20
- PARK-LOC-15 ← C24
- PARK-ACC-01 ← C11
- PARK-PAR-03 ← C13

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TRAVELLED PART | TRAVELLED PART OF THE ROAD |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| ROADSIDE STOP | ROADSIDE STOP |
