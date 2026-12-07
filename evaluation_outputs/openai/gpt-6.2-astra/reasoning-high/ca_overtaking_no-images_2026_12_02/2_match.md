# Semantic match: ca_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 43 covered, 7 partial, 2 missing |
| Extracted rules (61) | 49 match, 0 conflict, 0 duplicate, 3 out of scope, 9 extra |

## Partial gold rules (7)

- **PASS-GEN-05** (strength; strength): C12 says "MUST use the left lane"; gold says "SHOULD use the PASSING LANE to pass".
  - gold: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
  - C12 (PASS-PROC-02): WHEN choosing a lane for a left-side pass, the DRIVER MUST use the left lane, which on a multilane road is the PASSING LANE.
- **PASS-MARK-02** (condition; conditions and exceptions): C2 applies only "WHEN passing a vehicle"; gold requires staying right of double yellow lines whenever "the road has double solid yellow lines", with exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C2 (PASS-MARK-02): WHEN passing a vehicle, the DRIVER MUST NOT cross double solid yellow lines to pass.
- **PASS-SIDE-01** (condition; conditions and exceptions): C15 lists three cases; gold adds "the PASSER is overtaking a LIGHT RAIL VEHICLE" as a case allowing passing on the right.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C15 (PASS-SIDE-01): WHEN considering a pass on the right, the DRIVER MAY ONLY pass on that side if on an open highway with two or more lanes in the DRIVER's direction, if the driver ahead is turning left and the DRIVER can safely pass on the right, or if on a one-way street.
- **PASS-USER-02** (exception; conditions and exceptions): C36 says "MUST pass on its left" without exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C36 (PASS-TRUCK-04): WHEN passing a large vehicle or truck, the DRIVER MUST pass on its left, drive next to it no longer than needed, and move ahead of it after passing.
- **PASS-USER-04** (strength; strength): C38 says "MAY pass it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C38 (PASS-TRANS-02): WHEN a bus, streetcar, or trolley is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY pass it at no more than 10 mph.
- **PASS-USER-13** (condition; conditions and exceptions): C47 applies whenever "following a CYCLIST in a travel lane"; gold limits it to a BICYCLIST "who is not able to be passed".
  - gold: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
  - C47 (PASS-BIKE-03): WHEN following a CYCLIST in a travel lane, the DRIVER SHOULD follow at a safe distance.
- **PASS-BEING-02** (condition; conditions and exceptions): C24 omits the condition; gold requires "the DRIVER is slower than the cars behind" before merging into the TURNOUT.
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C24 (PASS-BEING-01): WHEN on a two-lane road with a TURNOUT available to let cars behind pass, the DRIVER MUST merge into the TURNOUT to allow them to pass.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.

## Duplicates (0)

None.

## Out of scope (3)

- C27 (PASS-BEING-04): WHEN about to exit the vehicle after parallel parking, the DRIVER MUST look carefully for passing vehicles, bicycles, and motorcycles and exit only when safe. — about exiting the vehicle after parking, a task outside the vehicle, not overtaking
- C31 (PASS-BEING-08): WHEN choosing to drive slower than other traffic, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes
- C60 (PASS-EMERG-04): WHEN following the patrol vehicle in a TRAFFIC BREAK, the DRIVER MUST NOT speed up, UNLESS the officer has turned off the emergency lights AND traffic conditions allow a return to normal speed. — about speeding up after a traffic break, a speed rule, not passing

## Extra (no gold equivalent) (9)

- C3 (PASS-MARK-03): WHEN a passing maneuver would take the vehicle onto or over a DOUBLE YELLOW BARRIER, the DRIVER MUST NOT drive on or over the barrier, UNLESS at a designated opening.
- C11 (PASS-PROC-01): WHEN a pass involves changing lanes on a freeway, the DRIVER SHOULD signal at least five seconds before changing lanes.
- C40 (PASS-TRANS-04): WHEN approaching a school bus flashing yellow lights as it prepares to stop to let children off, the DRIVER MUST slow down and prepare to stop.
- C42 (PASS-MOTO-01): WHEN sharing the road with a motorcycle AND giving it the full lane is possible, the DRIVER MUST give the motorcycle the full lane.
- C43 (PASS-MOTO-02): WHEN a motorcyclist shares the lane, the DRIVER MAY share the lane with the motorcyclist.
- C46 (PASS-BIKE-02): WHEN traveling slower than the flow of traffic AND passing a vehicle or another bicycle moving in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road to pass.
- C51 (PASS-BIKE-07): WHEN passing a CYCLIST, the DRIVER MUST NOT merge toward the curb or into the BIKE LANE, UNLESS it is safe to merge.
- C52 (PASS-BIKE-08): WHEN preparing to turn where a CYCLIST is riding along the intended merge path, the DRIVER MUST merge safely behind the CYCLIST.
- C53 (PASS-BIKE-09): WHEN preparing to turn near a CYCLIST, the DRIVER MUST NOT enter a BIKE LANE for the turn more than 200 feet before starting the turn.

## Covered gold rules (43)

- PASS-GEN-01 ← C7
- PASS-GEN-02 ← C8
- PASS-GEN-03 ← C9
- PASS-GEN-04 ← C10
- PASS-MARK-01 ← C1
- PASS-MARK-03 ← C4
- PASS-MARK-04 ← C5
- PASS-LOC-01 ← C17
- PASS-LOC-02 ← C18
- PASS-LOC-03 ← C19
- PASS-LOC-04 ← C22
- PASS-LOC-05 ← C21
- PASS-LOC-06 ← C6
- PASS-PROC-01 ← C14, C13
- PASS-PROC-02 ← C20
- PASS-SIDE-02 ← C16
- PASS-USER-01 ← C34
- PASS-USER-03 ← C36
- PASS-USER-05 ← C39
- PASS-USER-06 ← C44
- PASS-USER-07 ← C48
- PASS-USER-08 ← C49, C45
- PASS-USER-09 ← C50
- PASS-USER-10 ← C54
- PASS-USER-11 ← C55
- PASS-USER-12 ← C56
- PASS-USER-15 ← C61
- PASS-USER-16 ← C58
- PASS-USER-17 ← C59
- PASS-USER-18 ← C37
- PASS-USER-19 ← C45, C48
- PASS-USER-20 ← C41
- PASS-USER-21 ← C33, C35
- PASS-COND-01 ← C23
- PASS-BEING-01 ← C26
- PASS-BEING-03 ← C25
- PASS-BEING-04 ← C30
- PASS-BEING-05 ← C32
- PASS-BEING-06 ← C28
- PASS-BEING-07 ← C29
- PASS-BEING-08 ← C57
- PASS-BEING-09 ← C57
- PASS-BEING-10 ← C26, C28

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| PASSING LANE | PASSING LANE |
| DOUBLE YELLOW BARRIER | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| CROSSWALK | CROSSWALK |
| ROUNDABOUT | ROUNDABOUT |
| SAFETY ZONE | SAFETY ZONE |
| BIKE LANE | (no gold equivalent) |
| TRAFFIC BREAK | TRAFFIC BREAK |
