# Semantic match: ca_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 43 covered, 6 partial, 3 missing |
| Extracted rules (58) | 51 match, 0 conflict, 0 duplicate, 2 out of scope, 5 extra |

## Partial gold rules (6)

- **PASS-MARK-02** (condition; conditions and exceptions): C2 applies only "WHEN passing another vehicle"; gold requires staying right of double solid yellow lines generally, with listed exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C2 (PASS-MARK-02): WHEN passing another vehicle, the DRIVER MUST NOT cross double solid yellow lines.
- **PASS-SIDE-01** (condition; conditions and exceptions): C20 lists three cases; gold adds "the PASSER is overtaking a LIGHT RAIL VEHICLE" as a case allowing passing on the right.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C20 (PASS-SIDE-01): WHEN an open highway has two or more lanes in your direction OR the driver ahead is turning left and you can safely pass on the right OR you are on a one-way street, the DRIVER MAY ONLY pass on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C35 says "MUST pass it on the left side" with no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C35 (PASS-TRUCK-05): WHEN passing a large vehicle, the DRIVER MUST pass it on the left side.
- **PASS-USER-04** (strength; strength): C38 says "MAY pass it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C38 (PASS-TRANS-02): WHEN a bus, streetcar, or trolley is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY pass it at no more than 10 mph.
- **PASS-USER-11** (exception; conditions and exceptions): C54 adds "UNLESS there is a steady flow of oncoming vehicles"; gold has no exception to slowing and letting the oncoming vehicle pass.
  - gold: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
  - C54 (PASS-BIKE-08): WHEN on a two-lane road with an oncoming vehicle to your left AND a BICYCLIST ahead to your right, the DRIVER MUST slow down and let the oncoming vehicle pass before moving left to pass the BICYCLIST with at least three feet of clearance, UNLESS there is a steady flow of oncoming vehicles.
- **PASS-USER-18** (condition; conditions and exceptions): C37 applies "WHEN passing a bus, streetcar, or trolley at a SAFETY ZONE"; gold applies whenever "approaching or passing a SAFETY ZONE".
  - gold: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
  - C37 (PASS-TRANS-01): WHEN passing a bus, streetcar, or trolley at a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.

## Duplicates (0)

None.

## Out of scope (2)

- C28 (PASS-BEING-06): WHEN choosing to drive slower than other traffic on a road with multiple lanes in your direction, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes
- C29 (PASS-BEING-07): WHEN a vehicle that passed you merges in front of you too closely, the DRIVER MUST take your foot off the accelerator to create space. — a vehicle merging in too closely is out of scope per scope notes

## Extra (no gold equivalent) (5)

- C3 (PASS-MARK-03): WHEN passing another vehicle where there is a DOUBLE YELLOW BARRIER, the DRIVER MUST NOT drive on or over the DOUBLE YELLOW BARRIER, UNLESS using a designated opening.
- C40 (PASS-MOTO-01): WHEN preparing to pass a MOTORCYCLIST AND it is possible to give the MOTORCYCLIST the full lane, the DRIVER MUST give the MOTORCYCLIST the full lane.
- C41 (PASS-MOTO-02): WHEN a MOTORCYCLIST passes you within your lane, the DRIVER MAY share the lane with the MOTORCYCLIST.
- C48 (PASS-BIKE-02): WHEN traveling slower than the flow of traffic AND passing a vehicle or another bicycle traveling in the same direction, the BICYCLIST MAY move away from the right curb or edge of the road to make the pass.
- C56 (PASS-BUS-01): WHEN approaching a school bus for a pass AND the bus is flashing yellow lights, the DRIVER MUST slow down and prepare to stop.

## Covered gold rules (43)

- PASS-GEN-01 ← C8
- PASS-GEN-02 ← C9
- PASS-GEN-03 ← C10
- PASS-GEN-04 ← C11
- PASS-GEN-05 ← C7
- PASS-MARK-01 ← C1
- PASS-MARK-03 ← C4
- PASS-MARK-04 ← C5
- PASS-LOC-01 ← C13
- PASS-LOC-02 ← C14
- PASS-LOC-03 ← C15
- PASS-LOC-04 ← C17
- PASS-LOC-05 ← C16
- PASS-LOC-06 ← C6
- PASS-PROC-01 ← C12
- PASS-PROC-02 ← C22
- PASS-SIDE-02 ← C21
- PASS-USER-01 ← C32
- PASS-USER-03 ← C34, C36
- PASS-USER-05 ← C39
- PASS-USER-06 ← C42
- PASS-USER-07 ← C50
- PASS-USER-08 ← C51, C47
- PASS-USER-09 ← C52
- PASS-USER-10 ← C53
- PASS-USER-12 ← C55
- PASS-USER-15 ← C58
- PASS-USER-16 ← C44, C46
- PASS-USER-17 ← C19
- PASS-USER-19 ← C50, C51
- PASS-USER-20 ← C57
- PASS-USER-21 ← C31, C33
- PASS-COND-01 ← C18
- PASS-BEING-01 ← C25
- PASS-BEING-02 ← C23
- PASS-BEING-03 ← C24
- PASS-BEING-04 ← C27
- PASS-BEING-05 ← C30
- PASS-BEING-06 ← C26
- PASS-BEING-07 ← C49
- PASS-BEING-08 ← C43
- PASS-BEING-09 ← C45
- PASS-BEING-10 ← C25, C26

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| PASSING LANE | PASSING LANE |
| DOUBLE YELLOW BARRIER | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| BLIND SPOTS | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
