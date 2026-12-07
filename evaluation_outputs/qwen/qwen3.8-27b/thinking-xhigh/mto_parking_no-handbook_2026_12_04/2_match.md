# Semantic match: mto_parking_no-handbook_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` (90 rules) |
| Scope notes | `gold_set/mto/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-231608-eval-match-all-mto-parking` |
| Gold rules | 3 covered, 12 partial, 75 missing |
| Extracted rules (34) | 17 match, 1 conflict, 0 duplicate, 0 out of scope, 16 extra |

## Partial gold rules (12)

- **PARK-GEN-04** (exception; conditions and exceptions): C32 "MUST turn off the engine" has no exception; gold adds "UNLESS the stop is a ROADSIDE STOP OR ... stranded in severe weather".
  - gold: WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stranded in severe weather.
  - C32 (PARK-LEAVE-02): WHEN leaving a vehicle parked, the DRIVER MUST turn off the engine.
- **PARK-LOC-04** (condition; granularity): C4, C7, C10 cover crosswalk, driveway and sidewalk but omit "block a vehicle already PARKED" and C10 adds a marked-space exception.
  - gold: WHEN choosing where to PARK, the DRIVER MUST NOT PARK where the vehicle will block a vehicle already PARKED, a sidewalk, a CROSSWALK, a pedestrian crossing or a road entrance.
  - C4 (PARK-LOC-01): WHEN the vehicle is in a CROSSWALK, the DRIVER MUST NOT park, stand or stop it.
  - C7 (PARK-LOC-04): WHEN the vehicle is in front of a DRIVEWAY or a parking lot entrance AND the vehicle blocks entry or exit, the DRIVER MUST NOT park, stand or stop it.
  - C10 (PARK-LOC-07): WHEN the vehicle is on a sidewalk, the DRIVER MUST NOT park or stop it, UNLESS there is a MARKED PARKING SPACE.
- **PARK-LOC-05** (condition; conditions and exceptions): C16 says "within 5 metres of a FIRE HYDRANT"; gold says "within 3 metres of a fire hydrant".
  - gold: WHEN within 3 metres of a fire hydrant, the DRIVER MUST NOT PARK.
  - C16 (PARK-DIST-05): WHEN the vehicle is within 5 metres of a FIRE HYDRANT, the DRIVER MUST NOT park, stand or stop it.
- **PARK-LOC-06** (condition; conditions and exceptions): C6 covers only "on a BRIDGE"; gold also includes "within 100 metres of a bridge".
  - gold: WHEN on a bridge OR within 100 metres of a bridge, the DRIVER MUST NOT PARK.
  - C6 (PARK-LOC-03): WHEN the vehicle is on a BRIDGE, the DRIVER MUST NOT park it.
- **PARK-LOC-11** (condition; faithfulness): C1 says "without obstructing traffic"; gold also forbids getting in the way of "snow clearing".
  - gold: WHEN choosing where to PARK, the DRIVER MUST NOT PARK where the vehicle will get in the way of traffic or snow clearing.
  - C1 (PARK-GEN-01): WHEN parking or stopping a vehicle on a road, the DRIVER MUST park or stop only in a MARKED PARKING SPACE or on the side of the road without obstructing traffic.
- **PARK-LOC-17** (strength; strength): C11 says "MUST NOT park, stand or stop" on a crossing; gold says "SHOULD NOT stop in the middle of the tracks".
  - gold: WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks.
  - C11 (PARK-LOC-08): WHEN the vehicle is on a RAILWAY CROSSING, the DRIVER MUST NOT park, stand or stop it.
- **PARK-SIGN-02** (exception; conditions and exceptions): C27 adds "UNLESS the stop is necessary in an emergency"; gold says "MUST NOT stop the vehicle, even for a moment".
  - gold: WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.
  - C27 (PARK-SIGN-03): WHEN a NO STOPPING SIGN is displayed, the DRIVER MUST NOT stop, stand or park the vehicle, UNLESS the stop is necessary in an emergency.
- **PARK-SIGN-03** (exception; conditions and exceptions): C26 exempts stops "to load or unload property"; gold STAND allows only loading or unloading passengers.
  - gold: WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.
  - C26 (PARK-SIGN-02): WHEN a NO STANDING SIGN is displayed, the DRIVER MUST NOT stop, stand or park the vehicle, UNLESS the stop is to pick up or drop off passengers or to load or unload property.
- **PARK-SIGN-04** (exception; conditions and exceptions): C25 adds "UNLESS a supplemental plate permits parking"; gold has no exception.
  - gold: WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.
  - C25 (PARK-SIGN-01): WHEN a NO PARKING SIGN is displayed, the DRIVER MUST NOT park the vehicle, UNLESS a supplemental plate permits parking.
- **PARK-ACC-01** (exception; conditions and exceptions): C30 requires only "a valid disabled parking permit"; gold requires a permit "belonging to the DRIVER or to one of the passengers".
  - gold: WHEN at a parking space designated for people with disabilities, the DRIVER MUST NOT PARK there, UNLESS a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle.
  - C30 (PARK-SIGN-06): WHEN a DISABLED PARKING SPACE is marked, the DRIVER MUST NOT park the vehicle in it, UNLESS the vehicle displays a valid disabled parking permit.
- **PARK-PAR-02** (exception; conditions and exceptions): C2 applies "on one-way streets" too; gold adds "UNLESS the road is a one-way road AND no signs say otherwise".
  - gold: WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise.
  - C2 (PARK-GEN-02): WHEN parking a vehicle on a road, the DRIVER MUST park it on the right-hand side of the road in the direction of travel.
- **PARK-SEC-01** (exception; conditions and exceptions): C31 and C33 have no exception; gold adds "UNLESS the stop is a ROADSIDE STOP".
  - gold: WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.
  - C31 (PARK-LEAVE-01): WHEN parking a vehicle, the DRIVER MUST set the parking brake.
  - C33 (PARK-LEAVE-03): WHEN leaving a vehicle parked, the DRIVER MUST place the transmission in park or in reverse or first gear.

## Conflicting extracted rules (1)

- **C2 (PARK-GEN-02): WHEN parking a vehicle on a road, the DRIVER MUST park it on the right-hand side of the road in the direction of travel.** (action; conditions and exceptions): C2 requires the right side "On one-way streets"; gold PAR-03 says on a one-way road the DRIVER "MAY use PARALLEL PARKING on either side".
  - gold PARK-PAR-03: WHEN on a one-way road where parking is allowed, the DRIVER MAY use PARALLEL PARKING on either side of the road, UNLESS signs say otherwise.

## Missing gold rules (75)

- PARK-GEN-01: WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking.
- PARK-GEN-02: WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER has stopped because of vehicle trouble OR the DRIVER is stopped off the road because of fog.
- PARK-GEN-03: WHEN the vehicle has been parked, the DRIVER MUST NOT leave children or animals in the vehicle.
- PARK-LOC-01: WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.
- PARK-LOC-02: WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of fog, blowing snow or a whiteout.
- PARK-LOC-03: WHEN the location is on a curve OR on a hill OR anywhere without a clear view for at least 125 metres in both directions, the DRIVER MUST NOT PARK there.
- PARK-LOC-07: WHEN within 6 metres of a public entrance to a hotel, theatre or public hall AND that building is open to the public, the DRIVER MUST NOT PARK.
- PARK-LOC-08: WHEN within 9 metres of an intersection, the DRIVER MUST NOT PARK.
- PARK-LOC-09: WHEN within 15 metres of an intersection controlled by traffic lights, the DRIVER MUST NOT PARK.
- PARK-LOC-10: WHEN within 15 metres of the nearest rail of a level railway crossing, the DRIVER MUST NOT PARK.
- PARK-LOC-12: WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.
- PARK-LOC-13: WHEN the vehicle has trouble on a freeway, the DRIVER MUST NOT stop in the driving lanes.
- PARK-LOC-14: WHEN the DRIVER misses a freeway exit, the DRIVER MUST NOT stop on the freeway.
- PARK-LOC-15: WHEN driving in fog OR in blowing snow OR in a whiteout, the DRIVER MUST NOT stop on the TRAVELLED PART OF THE ROAD.
- PARK-LOC-16: WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.
- PARK-LOC-18: WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.
- PARK-SIGN-01: WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.
- PARK-ACC-02: WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.
- PARK-ACC-03: WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.
- PARK-DOOR-01: WHEN the vehicle is parked, the DRIVER MUST NOT open a door without first making sure that doing so will not endanger any other person or vehicle or interfere with traffic.
- PARK-DOOR-02: WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.
- PARK-DOOR-03: WHEN a door of the stopped vehicle needs to be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.
- PARK-DOOR-04: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- PARK-PAR-01: WHEN parking on a road where parking is allowed, the DRIVER MUST PARK parallel to the curb, UNLESS signs say that vehicles should be PARKED at an angle.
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

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (16)

- C3 (PARK-GEN-03): WHEN parking a vehicle on a road with a CURB, the DRIVER MUST keep the vehicle within 30 centimetres of the CURB.
- C5 (PARK-LOC-02): WHEN the vehicle is in an INTERSECTION, the DRIVER MUST NOT park, stand or stop it.
- C8 (PARK-LOC-05): WHEN the vehicle is in an ALLEY or a DRIVEWAY AND there is not enough room for other vehicles to pass, the DRIVER MUST NOT park, stand or stop it.
- C9 (PARK-LOC-06): WHEN the vehicle is on a SHOULDER AND the SHOULDER is not wide enough for the vehicle without obstructing traffic, the DRIVER MUST NOT park or stop it.
- C12 (PARK-DIST-01): WHEN the vehicle is within 15 metres of the nearest end of a CROSSWALK, the DRIVER MUST NOT park it, UNLESS there is a MARKED PARKING SPACE or a sign permits parking.
- C13 (PARK-DIST-02): WHEN the vehicle is within 5 metres of the nearest end of a CROSSWALK, the DRIVER MUST NOT stop it, UNLESS the stop is necessary to avoid conflict with moving traffic.
- C14 (PARK-DIST-03): WHEN the vehicle is within 15 metres of the nearest stop line or CROSSWALK at an INTERSECTION, the DRIVER MUST NOT park it, UNLESS there is a MARKED PARKING SPACE or a sign permits parking.
- C15 (PARK-DIST-04): WHEN the vehicle is within 5 metres of the nearest stop line or CROSSWALK at an INTERSECTION, the DRIVER MUST NOT stop it, UNLESS there is a MARKED PARKING SPACE or a sign permits stopping.
- C20 (PARK-MARK-01): WHEN a RED CURB is present, the DRIVER MUST NOT park, stand or stop the vehicle.
- C21 (PARK-MARK-02): WHEN a YELLOW CURB is present, the DRIVER MUST NOT stop, stand or park the vehicle.
- C22 (PARK-MARK-03): WHEN a WHITE CURB is present, the DRIVER MUST NOT park the vehicle.
- C23 (PARK-MARK-04): WHEN a GREEN CURB is present, the DRIVER MUST NOT park the vehicle.
- C24 (PARK-MARK-05): WHEN a GREEN CURB is present, the DRIVER MAY stop to load or unload property or passengers.
- C28 (PARK-SIGN-04): WHEN a NO PARKING SIGN is displayed AND a supplemental plate does not prohibit stopping, the DRIVER MAY stop briefly to pick up or drop off passengers or to load or unload property.
- C29 (PARK-SIGN-05): WHEN a PARKING TIME LIMIT SIGN is displayed, the DRIVER MUST NOT park for longer than the time shown on the sign.
- C34 (PARK-LEAVE-04): WHEN parking a vehicle on a SHOULDER, the DRIVER SHOULD turn on the flashers.

## Covered gold rules (3)

- PARK-HILL-01 ← C17, C19
- PARK-HILL-02 ← C18
- PARK-HILL-03 ← C19

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| MARKED PARKING SPACE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| INTERSECTION | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| CURB | (no gold equivalent) |
| DRIVEWAY | (no gold equivalent) |
| ALLEY | (no gold equivalent) |
| SHOULDER | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
| NO PARKING SIGN | (no gold equivalent) |
| NO STANDING SIGN | (no gold equivalent) |
| NO STOPPING SIGN | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| DOWNHILL GRADE | (no gold equivalent) |
| UPHILL GRADE | (no gold equivalent) |
| HILL | (no gold equivalent) |
| PARKING TIME LIMIT SIGN | (no gold equivalent) |
| DISABLED PARKING SPACE | (no gold equivalent) |
