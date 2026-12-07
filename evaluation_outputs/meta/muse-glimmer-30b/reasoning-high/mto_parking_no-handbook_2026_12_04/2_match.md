# Semantic match: mto_parking_no-handbook_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 4 covered, 6 partial, 80 missing |
| Extracted rules (29) | 13 match, 0 conflict, 1 duplicate, 0 out of scope, 15 extra |

## Partial gold rules (6)

- **PARK-LOC-04** (condition; granularity): C1, C2, C12, C13 cover sidewalk, crosswalk, driveway, parked vehicle; gold also forbids blocking "a pedestrian crossing".
  - gold: WHEN choosing where to PARK, the DRIVER MUST NOT PARK where the vehicle will block a vehicle already PARKED, a sidewalk, a CROSSWALK, a pedestrian crossing or a road entrance.
  - C1 (PARK-PROH-01): WHEN on a SIDEWALK, the DRIVER MUST NOT park a VEHICLE.
  - C2 (PARK-PROH-02): WHEN on a CROSSWALK, the DRIVER MUST NOT park a VEHICLE.
  - C12 (PARK-PROH-12): WHEN in front of a DRIVEWAY, the DRIVER MUST NOT park a VEHICLE.
  - C13 (PARK-PROH-13): WHEN another VEHICLE is parked at the CURB, the DRIVER MUST NOT park a VEHICLE.
- **PARK-LOC-06** (condition; conditions and exceptions): C8 says only "on a BRIDGE"; gold adds "OR within 100 metres of a bridge".
  - gold: WHEN on a bridge OR within 100 metres of a bridge, the DRIVER MUST NOT PARK.
  - C8 (PARK-PROH-08): WHEN on a BRIDGE, the DRIVER MUST NOT park a VEHICLE.
- **PARK-LOC-08** (condition; conditions and exceptions): C3 says "within 6 metres of an INTERSECTION"; gold says "within 9 metres of an intersection".
  - gold: WHEN within 9 metres of an intersection, the DRIVER MUST NOT PARK.
  - C3 (PARK-PROH-03): WHEN within 6 metres of an INTERSECTION, the DRIVER MUST NOT park a VEHICLE.
- **PARK-LOC-10** (condition; conditions and exceptions): C7 says "within 30 metres of a RAILWAY CROSSING"; gold says "within 15 metres of the nearest rail".
  - gold: WHEN within 15 metres of the nearest rail of a level railway crossing, the DRIVER MUST NOT PARK.
  - C7 (PARK-PROH-07): WHEN within 30 metres of a RAILWAY CROSSING, the DRIVER MUST NOT park a VEHICLE.
- **PARK-SIGN-01** (condition; conditions and exceptions): C29 says "MAY park" whenever permitted by sign; gold limits it to "times posted" and "any time limit posted".
  - gold: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
  - C29 (PARK-PERM-01): WHEN parking is permitted by a sign or road marking, the DRIVER MAY park a VEHICLE.
- **PARK-PAR-01** (exception; conditions and exceptions): C28 has no exception; gold adds "UNLESS signs say that vehicles should be PARKED at an angle".
  - gold: WHEN parking on a road where parking is allowed, the DRIVER MUST PARK parallel to the curb, UNLESS signs say that vehicles should be PARKED at an angle.
  - C28 (PARK-MARK-01): WHEN parking a VEHICLE on a roadway where parking is permitted, the DRIVER MUST park parallel to the CURB facing the direction of traffic.

## Conflicting extracted rules (0)


## Missing gold rules (80)

- PARK-GEN-01: WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking.
- PARK-GEN-02: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
- PARK-GEN-03: WHEN the vehicle has been parked, the DRIVER MUST NOT leave children or animals in the vehicle.
- PARK-GEN-04: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
- PARK-LOC-01: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-LOC-03: WHEN the location is on a curve OR on a hill OR anywhere without a clear view for at least 125 metres in both directions, the DRIVER MUST NOT PARK there.
- PARK-LOC-07: WHEN within 6 metres of a public entrance to a hotel, theatre or public hall AND that building is open to the public, the DRIVER MUST NOT PARK.
- PARK-LOC-09: WHEN within 15 metres of an intersection controlled by traffic lights, the DRIVER MUST NOT PARK.
- PARK-LOC-11: WHEN choosing where to PARK, the DRIVER MUST NOT PARK where the vehicle will get in the way of traffic or snow clearing.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-13: WHEN the vehicle has trouble on a freeway, the DRIVER MUST NOT stop in the driving lanes.
- PARK-LOC-14: WHEN the DRIVER misses a freeway exit, the DRIVER MUST NOT stop on the freeway.
- PARK-LOC-15: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-17: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-SIGN-02: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
- PARK-SIGN-03: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
- PARK-SIGN-04: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
- PARK-ACC-01: WHEN at a parking space designated for people with disabilities, the DRIVER MUST NOT PARK there, UNLESS a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle.
- PARK-ACC-02: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-01: WHEN the vehicle is parked, the DRIVER MUST NOT open a door without first making sure that doing so will not endanger any other person or vehicle or interfere with traffic.
- PARK-DOOR-02: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
- PARK-DOOR-03: WHEN a door of the stopped vehicle needs to be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-02: WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise.
- PARK-PAR-03: WHEN on a one-way road where parking is allowed, the DRIVER MAY use PARALLEL PARKING on either side of the road, UNLESS signs say otherwise.
- PARK-PAR-04: WHEN choosing a space for PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle.
- PARK-PAR-05: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.
- PARK-PAR-06: WHEN getting into position for PARALLEL PARKING, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle.
- PARK-PAR-07: WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.
- PARK-PAR-08: WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels while continuing to reverse when the outside rear corner of the parked vehicle in front of the space can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.
- PARK-PAR-09: WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.
- PARK-PAR-10: WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-PAR-11: WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-SEC-01: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
- PARK-RS-01: WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.
- PARK-RS-02: WHEN making a ROADSIDE STOP, the DRIVER MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.
- PARK-RS-03: WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST stop parallel to the curb and not more than about 30 centimetres from it.
- PARK-RS-04: WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.
- PARK-RS-05: WHEN making a ROADSIDE STOP, the DRIVER MUST NOT stop where the vehicle will block an entrance or other traffic.
- PARK-RS-06: WHEN stopped for a ROADSIDE STOP, the DRIVER MUST turn off the turn signal and turn on the HAZARD LIGHTS.
- PARK-RS-07: WHEN stopped for a ROADSIDE STOP in a vehicle with an automatic transmission, the DRIVER MUST put the gear selector in P and set the parking brake.
- PARK-RS-08: WHEN stopped for a ROADSIDE STOP in a vehicle with a manual transmission, the DRIVER MUST set the parking brake and shift into neutral if not turning off the engine, or into low or reverse if turning off the engine.
- PARK-RS-09: WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.
- PARK-RS-10: WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.
- PARK-RS-11: WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.
- PARK-RS-12: WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.
- PARK-OUT-01: WHEN moving from a PARKED position, the DRIVER MUST signal, check for traffic, and pull out only when it is safe.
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

## Duplicates (1)

- C9 (PARK-PROH-09): WHEN on an OVERPASS, the DRIVER MUST NOT park a VEHICLE. — an overpass is a bridge; repeats C8

## Out of scope (0)

None.

## Extra (no gold equivalent) (15)

- C5 (PARK-PROH-05): WHEN within 6 metres of a CROSSWALK, the DRIVER MUST NOT park a VEHICLE.
- C6 (PARK-PROH-06): WHEN within 30 metres of a PEDESTRIAN CROSSOVER, the DRIVER MUST NOT park a VEHICLE.
- C10 (PARK-PROH-10): WHEN in a TUNNEL, the DRIVER MUST NOT park a VEHICLE.
- C11 (PARK-PROH-11): WHEN within 6 metres of an entrance to a FIRE STATION, the DRIVER MUST NOT park a VEHICLE.
- C14 (PARK-STOP-01): WHEN on a SIDEWALK, the DRIVER MUST NOT stop a VEHICLE.
- C15 (PARK-STOP-02): WHEN on a CROSSWALK, the DRIVER MUST NOT stop a VEHICLE.
- C16 (PARK-STOP-03): WHEN in an INTERSECTION, the DRIVER MUST NOT stop a VEHICLE.
- C17 (PARK-STOP-04): WHEN within 5 metres of an INTERSECTION, the DRIVER MUST NOT stop a VEHICLE.
- C18 (PARK-STOP-05): WHEN within 3 metres of a FIRE HYDRANT, the DRIVER MUST NOT stop a VEHICLE.
- C19 (PARK-STOP-06): WHEN within 5 metres of a CROSSWALK, the DRIVER MUST NOT stop a VEHICLE.
- C20 (PARK-STOP-07): WHEN within 30 metres of a RAILWAY CROSSING, the DRIVER MUST NOT stop a VEHICLE.
- C21 (PARK-STOP-08): WHEN on a BRIDGE, the DRIVER MUST NOT stop a VEHICLE.
- C22 (PARK-STOP-09): WHEN on an OVERPASS, the DRIVER MUST NOT stop a VEHICLE.
- C23 (PARK-STOP-10): WHEN in a TUNNEL, the DRIVER MUST NOT stop a VEHICLE.
- C27 (PARK-LEAVE-01): WHEN leaving a VEHICLE unattended, the DRIVER MUST engage the parking brake.

## Covered gold rules (4)

- PARK-LOC-05 ← C4
- PARK-HILL-01 ← C24, C26
- PARK-HILL-02 ← C25
- PARK-HILL-03 ← C26

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| OVERPASS | (no gold equivalent) |
| TUNNEL | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| DRIVEWAY | (no gold equivalent) |
| FIRE STATION | (no gold equivalent) |
| CURB | (no gold equivalent) |
| HILL | (no gold equivalent) |
