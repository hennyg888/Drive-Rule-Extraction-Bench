# Semantic match: mto_parking_no-images_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_parking_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 37 covered, 17 partial, 36 missing |
| Extracted rules (59) | 47 match, 0 conflict, 0 duplicate, 6 out of scope, 6 extra |

## Partial gold rules (17)

- **PARK-GEN-02** (exception; conditions and exceptions): C8 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C8 (PARK-GEN-08): WHEN the DRIVER has parked the vehicle, the DRIVER MUST turn off the ignition and the lights, remove the key, set the parking brake, select park (or first or reverse if the vehicle has a manual transmission), check for traffic before opening a door, and lock the vehicle.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PARK-GEN-02): WHEN parking on a road, the DRIVER MUST NOT park on the travelled part of a road.
- **PARK-LOC-12** (action; faithfulness): C18 only says "MUST NOT park on the shoulder"; gold also requires "find a safe place to pull completely off the road and PARK".
  - gold: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
  - C18 (PARK-LOC-08): WHEN stopping to watch an animal, the DRIVER MUST NOT park on the shoulder of the road.
- **PARK-LOC-13** (condition; conditions and exceptions): C22 applies "on a freeway" generally; gold only "WHEN the vehicle has trouble on a freeway".
  - gold: WHEN the vehicle has trouble on a freeway, the DRIVER MUST NOT stop in the driving lanes.
  - C22 (PARK-LOC-12): WHEN on a freeway, the DRIVER MUST NOT stop in the driving lanes.
- **PARK-LOC-15** (condition; conditions and exceptions): C21 covers "fog or a whiteout"; gold also includes "blowing snow".
  - gold: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
  - C21 (PARK-LOC-11): WHEN driving in fog or a whiteout, the DRIVER MUST NOT stop on the travelled portion of the road.
- **PARK-ACC-02** (exception; conditions and exceptions): C24 exception is only a displayed permit; gold also requires "the stop is to pick up or drop off passengers with disabilities".
  - gold: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
  - C24 (PARK-DISP-02): WHEN at a DESIGNATED DISABLED AREA, including curb areas reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT park, stand or stop, UNLESS the vehicle displays an ACCESSIBLE PARKING PERMIT in the windshield that belongs to the DRIVER or one of the passengers.
- **PARK-ACC-03** (action; faithfulness): C23 says "MAY park"; gold says "MAY PARK, STAND or stop" in designated areas.
  - gold: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
  - C23 (PARK-DISP-01): WHEN the vehicle in which a person named on an ACCESSIBLE PARKING PERMIT is travelling is at a DESIGNATED DISABLED AREA, the DRIVER MAY park in the DESIGNATED DISABLED AREA.
- **PARK-DOOR-04** (strength; strength): C56 says "SHOULD leave through the door away from traffic"; gold says "MUST leave ... if possible".
  - gold: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
  - C56 (PARK-COND-07): WHEN getting out of the vehicle after stopping on a freeway due to trouble, the DRIVER SHOULD leave through the door away from traffic.
- **PARK-PAR-05** (action; faithfulness): C28 only "check the traffic beside and behind"; gold also requires mirror check before slowing and blind-spot check before backing position.
  - gold: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
  - C28 (PARK-PARL-04): WHEN parallel parking on the right-hand side of the road, the DRIVER MUST check the traffic beside and behind and signal before pulling over, drive alongside the vehicle ahead of the empty space leaving about 1 metre between the vehicles, and stop when the rear bumper is in line with that vehicle.
- **PARK-PAR-09** (action; faithfulness): C32 only "MUST NOT hit the curb or touch another vehicle"; gold also requires moving forward or backward to fit markings.
  - gold: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
  - C32 (PARK-PARL-08): WHEN entering the parallel parking space, the DRIVER MUST NOT hit the curb or touch another vehicle.
- **PARK-SEC-01** (exception; conditions and exceptions): C8 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C8 (PARK-GEN-08): WHEN the DRIVER has parked the vehicle, the DRIVER MUST turn off the ignition and the lights, remove the key, set the parking brake, select park (or first or reverse if the vehicle has a manual transmission), check for traffic before opening a door, and lock the vehicle.
- **PARK-RS-01** (action; faithfulness): C37 omits gold's "scan the road for traffic approaching from the front and rear".
  - gold: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
  - C37 (PARK-STOP-01): WHEN making a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot and check for signs to see if it is legal to stop, before slowing down.
- **PARK-OUT-05** (condition; conditions and exceptions): C48 applies only "pulling out from a ROADSIDE STOP"; gold also covers "or a parallel-parking space".
  - gold: WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.
  - C48 (PARK-PULL-03): WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST accelerate smoothly to return to normal traffic speed and blend with the traffic around the vehicle.
- **PARK-COND-03** (action; faithfulness): C54 omits gold's "check the mirrors" and "take the foot off the gas pedal".
  - gold: WHEN there is a first sign of vehicle trouble on a freeway, the DRIVER MUST check the mirrors, put on the HAZARD LIGHTS, take the foot off the gas pedal and pull over to the nearest shoulder as quickly as possible.
  - C54 (PARK-COND-05): WHEN the vehicle has trouble on a freeway, the DRIVER MUST pull over to the nearest shoulder as quickly as possible and turn on the hazard lights.
- **PARK-COND-04** (condition; conditions and exceptions): C51 covers "fog or a whiteout"; gold also covers "blowing snow" and near-zero visibility.
  - gold: WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.
  - C51 (PARK-COND-02): WHEN driving in fog or a whiteout and visibility is decreasing rapidly or too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for conditions to improve.
- **PARK-PULL-05** (condition; conditions and exceptions): C20 applies "on the roadway" generally; gold only "WHEN approaching a stopped EMERGENCY VEHICLE or tow truck".
  - gold: WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLES.
  - C20 (PARK-LOC-10): WHEN on the roadway, the DRIVER MUST keep the roadway shoulders, intersections and highway ramps clear for emergency-vehicle use.
- **PARK-PULL-08** (condition; conditions and exceptions): C19 applies "on a freeway" always; gold requires "an EMERGENCY VEHICLE is approaching with its lights or siren on".
  - gold: WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder.
  - C19 (PARK-LOC-09): WHEN on a freeway, the DRIVER MUST NOT drive on or block the shoulder.

## Conflicting extracted rules (0)


## Missing gold rules (36)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-DOOR-02: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
- PARK-PAR-04: WHEN choosing a space for PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle.
- PARK-PAR-08: WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels while continuing to reverse when the outside rear corner of the parked vehicle in front of the space can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.
- PARK-PAR-10: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-11: WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-12: WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.
- PARK-OUT-02: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.
- PARK-OUT-07: WHEN the DRIVER has left a parallel-parking space, the DRIVER MUST turn off the turn signal.
- PARK-OUT-08: WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road.
- PARK-OUT-09: WHEN just before pulling out of a parallel-parking space, the DRIVER MUST check the mirrors and blind spot.
- PARK-COND-05: WHEN the gas pedal sticks, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.
- PARK-COND-06: WHEN the headlights go out and stay out, the DRIVER MUST turn on the HAZARD LIGHTS and bring the vehicle to a safe stop off the road.
- PARK-COND-07: WHEN the gas pedal sticks, the DRIVER SHOULD stop off the road where possible.
- PARK-COND-08: WHEN a tire blows out, the DRIVER MUST take the foot off the gas pedal to slow down, steer the vehicle firmly in the intended direction and bring the vehicle to a stop off the road.
- PARK-COND-09: WHEN in a collision where no one is injured AND the vehicles are drivable, the DRIVER MUST move the vehicles as far off the road as possible.
- PARK-PULL-01: WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is bringing the vehicle to a stop, the DRIVER MUST stop as near as is practical to the right-hand curb or edge of the roadway, UNLESS the road is a one-way road or a divided highway having more than two lanes of traffic.
- PARK-PULL-02: WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is on a one-way road or a divided highway having more than two lanes of traffic, the DRIVER MUST stop as near as is practical to the closest curb or edge of the roadway.
- PARK-PULL-03: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER SHOULD stop parallel to the roadway and clear of any intersections, including highway on and off ramps.
- PARK-PULL-04: WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder of the roadway, UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over.
- PARK-PULL-06: WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop.
- PARK-PULL-07: WHEN the vehicle is being pulled over by a police officer or other enforcement officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS the officer directs the DRIVER to stop elsewhere OR the DRIVER turns and stops on a side street with less traffic in the immediate vicinity.
- PARK-PULL-09: WHEN the vehicle is being pulled over by a police officer or other enforcement officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street, UNLESS the officer directs the DRIVER to stop elsewhere.
- PARK-PULL-10: WHEN in a roundabout AND an EMERGENCY VEHICLE approaches, the DRIVER MUST exit at the DRIVER's intended exit and proceed beyond the traffic island at that exit before pulling over.
- PARK-PULL-11: WHEN approaching a roundabout that the DRIVER has not yet entered AND an EMERGENCY VEHICLE approaches, the DRIVER MUST pull over to the right if possible and wait until the EMERGENCY VEHICLE has passed.
- PARK-PULL-12: WHEN in an intersection AND preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.

## Duplicates (0)

None.

## Out of scope (6)

- C5 (PARK-GEN-05): WHEN opening the driver's door of a parked vehicle, the DRIVER SHOULD open the door with the right hand (the Dutch reach) so that a shoulder check is made at the same time. — hand position for opening the door (Dutch reach) is a human-only action
- C50 (PARK-COND-01): WHEN drowsy to the point of risk of falling asleep, the DRIVER MUST pull off the road and park in a safe, secure place, lock the doors, and roll up the windows. — triggered by the driver's drowsiness, a human state
- C53 (PARK-COND-04): WHEN stranded in severe weather, the DRIVER MUST stay with the vehicle, open a window slightly for ventilation, run the motor sparingly, and use the emergency flashers. — being stranded in severe weather is out of scope per scope notes
- C57 (PARK-COND-08): WHEN waiting for help after stopping on a freeway, the DRIVER MUST stay in the vehicle with the doors locked. — staying in the vehicle is out of scope per scope notes
- C58 (PARK-SNOW-01): WHEN stopping a snowmobile on a trail, the DRIVER of a snowmobile MUST select a location where the snowmobile is visible and pull over to the right as far as possible. — snowmobiles stopping on trails are out of scope
- C59 (PARK-SNOW-02): WHEN parking a group of snowmobiles at night on a trail, the DRIVER of a snowmobile SHOULD park the snowmobiles in single file and leave the vehicles running so they are visible. — snowmobiles parking on trails are out of scope

## Extra (no gold equivalent) (6)

- C3 (PARK-GEN-03): WHEN the DRIVER must stop on a road, the DRIVER SHOULD drive off the road onto the shoulder.
- C6 (PARK-GEN-06): WHEN opening a door of a parked vehicle next to traffic, the DRIVER SHOULD take extra precautions to avoid opening the door in the path of cyclists.
- C29 (PARK-PARL-05): WHEN stopping in front of the empty space to parallel park, the DRIVER MUST stop beside or parallel to the parked vehicle in front of the space, leave at least 60 centimetres between the vehicles, and be completely in front of the empty space.
- C33 (PARK-PARL-09): WHEN parallel parking where there is no curb, the DRIVER MUST park off the travelled part of the road.
- C41 (PARK-STOP-05): WHEN making a ROADSIDE STOP, the DRIVER SHOULD ensure a 150-metre gap in traffic in both directions.
- C55 (PARK-COND-06): WHEN stopped on a freeway due to vehicle trouble, the DRIVER MUST NOT raise the hood.

## Covered gold rules (37)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C9
- PARK-LOC-03 ← C11
- PARK-LOC-04 ← C12
- PARK-LOC-05 ← C13
- PARK-LOC-06 ← C13
- PARK-LOC-07 ← C13
- PARK-LOC-08 ← C14
- PARK-LOC-09 ← C14
- PARK-LOC-10 ← C15
- PARK-LOC-11 ← C16
- PARK-LOC-14 ← C17
- PARK-ACC-01 ← C24
- PARK-DOOR-01 ← C4
- PARK-DOOR-03 ← C7
- PARK-PAR-01 ← C25
- PARK-PAR-02 ← C26, C27
- PARK-PAR-03 ← C27
- PARK-PAR-06 ← C28
- PARK-PAR-07 ← C30, C31
- PARK-HILL-01 ← C34
- PARK-HILL-02 ← C35
- PARK-HILL-03 ← C36
- PARK-RS-02 ← C38
- PARK-RS-03 ← C39
- PARK-RS-04 ← C39
- PARK-RS-05 ← C40
- PARK-RS-06 ← C42
- PARK-RS-07 ← C43
- PARK-RS-08 ← C44
- PARK-RS-09 ← C45
- PARK-OUT-01 ← C10
- PARK-OUT-03 ← C46
- PARK-OUT-04 ← C47
- PARK-OUT-06 ← C49
- PARK-COND-01 ← C51
- PARK-COND-02 ← C52

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DESIGNATED DISABLED AREA | (no gold equivalent) |
| ROADSIDE STOP | ROADSIDE STOP |
