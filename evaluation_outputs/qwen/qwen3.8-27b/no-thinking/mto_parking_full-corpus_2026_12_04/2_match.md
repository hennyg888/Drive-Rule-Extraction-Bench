# Semantic match: mto_parking_full-corpus_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 18 covered, 13 partial, 59 missing |
| Extracted rules (28) | 28 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (13)

- **PARK-GEN-02** (exception; conditions and exceptions): C13 has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... vehicle trouble OR ... fog".
  - gold: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
  - C13 (PRK-SAFE-02): WHEN after parking the vehicle, the DRIVER MUST turn off the ignition and the lights AND remove the key AND lock the door.
- **PARK-LOC-01** (exception; conditions and exceptions): C2 has no exception; gold adds "UNLESS the DRIVER is parking at a curb where parking is allowed".
  - gold: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
  - C2 (PRK-PROH-01): WHEN the vehicle is parked, the DRIVER MUST NOT park on the travelled part of a road.
- **PARK-LOC-04** (strength; strength): C4 says "SHOULD NOT park where it will block"; gold says "MUST NOT PARK where the vehicle will block".
  - gold: WHEN choosing where to PARK, the DRIVER MUST NOT PARK where the vehicle will block a vehicle already PARKED, a sidewalk, a CROSSWALK, a pedestrian crossing or a road entrance.
  - C4 (PRK-PROH-03): WHEN the vehicle is parked, the DRIVER SHOULD NOT park where it will block a vehicle already parked OR block a sidewalk OR block a pedestrian crossing OR block a road entrance.
- **PARK-LOC-05** (strength; strength): C5 says "SHOULD NOT park" near a hydrant; gold says "MUST NOT PARK".
  - gold: WHEN within 3 metres of a fire hydrant, the DRIVER MUST NOT PARK.
  - C5 (PRK-PROH-04): WHEN the vehicle is parked within three metres of a fire hydrant, the DRIVER SHOULD NOT park.
- **PARK-LOC-06** (strength; strength): C6 says "SHOULD NOT park" near a bridge; gold says "MUST NOT PARK".
  - gold: WHEN on a bridge OR within 100 metres of a bridge, the DRIVER MUST NOT PARK.
  - C6 (PRK-PROH-05): WHEN the vehicle is parked on or within 100 metres of a bridge, the DRIVER SHOULD NOT park.
- **PARK-LOC-07** (strength; strength): C7 says "SHOULD NOT park" near a public entrance; gold says "MUST NOT PARK".
  - gold: WHEN within 6 metres of a public entrance to a hotel, theatre or public hall AND that building is open to the public, the DRIVER MUST NOT PARK.
  - C7 (PRK-PROH-06): WHEN the vehicle is parked within six metres of a public entrance to a hotel, theatre or public hall AND the establishment is open to the public, the DRIVER SHOULD NOT park.
- **PARK-LOC-08** (strength; strength): C8 says "SHOULD NOT park" within nine metres; gold says "MUST NOT PARK".
  - gold: WHEN within 9 metres of an intersection, the DRIVER MUST NOT PARK.
  - C8 (PRK-PROH-07): WHEN the vehicle is parked within nine metres of an intersection, the DRIVER SHOULD NOT park.
- **PARK-LOC-09** (strength; strength): C9 says "SHOULD NOT park" within 15 metres of signals; gold says "MUST NOT PARK".
  - gold: WHEN within 15 metres of an intersection controlled by traffic lights, the DRIVER MUST NOT PARK.
  - C9 (PRK-PROH-08): WHEN the vehicle is parked within 15 metres of an intersection controlled by traffic lights, the DRIVER SHOULD NOT park.
- **PARK-LOC-10** (strength; strength): C10 says "SHOULD NOT park" near a railway crossing; gold says "MUST NOT PARK".
  - gold: WHEN within 15 metres of the nearest rail of a level railway crossing, the DRIVER MUST NOT PARK.
  - C10 (PRK-PROH-09): WHEN the vehicle is parked within 15 metres of the nearest rail of a level railway crossing, the DRIVER SHOULD NOT park.
- **PARK-LOC-11** (strength; strength): C11 says "SHOULD NOT park where it will get in the way"; gold says "MUST NOT PARK".
  - gold: WHEN choosing where to PARK, the DRIVER MUST NOT PARK where the vehicle will get in the way of traffic or snow clearing.
  - C11 (PRK-PROH-10): WHEN the vehicle is parked, the DRIVER SHOULD NOT park where it will get in the way of traffic OR get in the way of snow clearing.
- **PARK-SIGN-01** (condition; conditions and exceptions): C28 allows parking "during the times posted" only; gold adds "for no longer than any time limit posted".
  - gold: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
  - C28 (PRK-SIGN-04): WHEN in the area between permitted parking signs AND during the times posted, the DRIVER MAY park.
- **PARK-PAR-02** (exception; conditions and exceptions): C17 requires "on the right side" with no one-way exception; gold adds "UNLESS the road is a one-way road".
  - gold: WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise.
  - C17 (PRK-PAR-01): WHEN parallel parking on roads where parking is allowed AND there are no signs saying otherwise, the DRIVER MUST park parallel to the curb AND on the right side of the road in the direction of traffic.
- **PARK-SEC-01** (condition; conditions and exceptions): C21 applies only "WHEN parking on a hill"; gold applies whenever "the vehicle has been properly PARKED".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C21 (PRK-HILL-04): WHEN parking on a hill, the DRIVER MUST set the parking brake AND move the gear selector into park OR shift into first or reverse gear if the vehicle has a manual transmission AND turn off the engine AND remove the key.

## Conflicting extracted rules (0)


## Missing gold rules (59)

- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-13: WHEN the vehicle has trouble on a freeway, the DRIVER MUST NOT stop in the driving lanes.
- PARK-LOC-14: WHEN the DRIVER misses a freeway exit, the DRIVER MUST NOT stop on the freeway.
- PARK-LOC-15: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-ACC-02: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-02: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
- PARK-DOOR-03: WHEN a door of the stopped vehicle needs to be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-03: WHEN on a one-way road where parking is allowed, the DRIVER MAY use PARALLEL PARKING on either side of the road, UNLESS signs say otherwise.
- PARK-PAR-04: WHEN choosing a space for PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle.
- PARK-PAR-05: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
- PARK-PAR-06: WHEN getting into position for PARALLEL PARKING, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle.
- PARK-PAR-07: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
- PARK-PAR-08: WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels while continuing to reverse when the outside rear corner of the parked vehicle in front of the space can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.
- PARK-PAR-09: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
- PARK-PAR-10: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-01: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
- PARK-RS-02: WHEN making a ROADSIDE STOP, the DRIVER MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-RS-04: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-11: WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-12: WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.
- PARK-OUT-02: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.
- PARK-OUT-03: WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST turn off the HAZARD LIGHTS and turn on the left-turn signal.
- PARK-OUT-04: WHEN just before pulling away from a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to make sure the way is clear of vehicles and cyclists.
- PARK-OUT-05: WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.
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

## Covered gold rules (18)

- PARK-GEN-01 ← C1
- PARK-GEN-03 ← C14
- PARK-LOC-03 ← C3
- PARK-SIGN-02 ← C25
- PARK-SIGN-03 ← C26
- PARK-SIGN-04 ← C27
- PARK-ACC-01 ← C16
- PARK-DOOR-01 ← C12
- PARK-PAR-01 ← C17
- PARK-HILL-01 ← C18
- PARK-HILL-02 ← C19
- PARK-HILL-03 ← C20
- PARK-RS-03 ← C22
- PARK-RS-05 ← C22
- PARK-RS-06 ← C23
- PARK-RS-07 ← C24
- PARK-RS-08 ← C24
- PARK-OUT-01 ← C15

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PARK | PARK |
| STOP | (no gold equivalent) |
| STAND | STAND |
