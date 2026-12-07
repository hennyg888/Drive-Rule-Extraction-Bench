# Semantic match: ca_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 42 covered, 4 partial, 6 missing |
| Extracted rules (51) | 46 match, 0 conflict, 0 duplicate, 1 out of scope, 4 extra |

## Partial gold rules (4)

- **PASS-MARK-01** (condition; conditions and exceptions): C6 applies only to "a single solid yellow line"; gold applies to any "solid yellow line is on the DRIVER's side".
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C6 (PASS-MARK-01): WHEN there is only one lane going in the driver's direction AND a single solid yellow line is on the driver's side of the road, the DRIVER MUST NOT PASS a vehicle ahead.
- **PASS-MARK-02** (condition; conditions and exceptions): C7 forbids crossing only "to PASS"; gold requires to "stay to the right of the double solid yellow lines" generally, with listed exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C7 (PASS-MARK-02): WHEN passing or considering a PASS, the DRIVER MUST NOT cross double solid yellow lines to PASS.
- **PASS-SIDE-01** (condition; conditions and exceptions): C20 lists three cases; gold adds "the PASSER is overtaking a LIGHT RAIL VEHICLE" as a fourth case for passing on the right.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C20 (PASS-SIDE-01): WHEN an open highway has two or more lanes in the driver's direction OR the driver ahead is turning left and can be passed safely on the right OR the driver is on a one-way street, the DRIVER MAY ONLY PASS on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C26 says "MUST PASS on the left side" with no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C26 (PASS-USER-05): WHEN passing a large vehicle or truck, the DRIVER MUST PASS on the left side.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-16: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (1)

- C49 (PASS-BEING-07): WHEN choosing to drive slower than other traffic on a road with multiple lanes in the same direction, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes

## Extra (no gold equivalent) (4)

- C1 (PASS-GEN-01): WHEN considering a PASS, the DRIVER MUST NOT PASS, UNLESS it is safe.
- C8 (PASS-MARK-03): WHEN passing or considering a PASS where a DOUBLE-YELLOW BARRIER is present, the DRIVER MUST NOT drive on or over the DOUBLE-YELLOW BARRIER, UNLESS using a designated opening.
- C33 (PASS-USER-12): WHEN traveling slower than the flow of traffic AND passing a vehicle or another bicycle traveling in the same direction, the BICYCLIST MAY ride farther from the right curb or edge of the road.
- C38 (PASS-USER-17): WHEN approaching a school bus that is flashing yellow lights while preparing to stop, the DRIVER MUST slow down and prepare to stop.

## Covered gold rules (42)

- PASS-GEN-01 ← C2
- PASS-GEN-02 ← C3
- PASS-GEN-03 ← C4
- PASS-GEN-04 ← C5
- PASS-GEN-05 ← C12
- PASS-MARK-03 ← C9
- PASS-MARK-04 ← C10
- PASS-LOC-01 ← C14
- PASS-LOC-02 ← C15
- PASS-LOC-03 ← C16
- PASS-LOC-04 ← C22
- PASS-LOC-05 ← C18
- PASS-LOC-06 ← C11
- PASS-PROC-01 ← C13
- PASS-PROC-02 ← C17
- PASS-SIDE-02 ← C21
- PASS-USER-01 ← C24
- PASS-USER-03 ← C27, C28
- PASS-USER-04 ← C30
- PASS-USER-05 ← C31
- PASS-USER-06 ← C32
- PASS-USER-07 ← C34
- PASS-USER-08 ← C35
- PASS-USER-09 ← C36
- PASS-USER-10 ← C37
- PASS-USER-11 ← C40
- PASS-USER-12 ← C41
- PASS-USER-15 ← C42
- PASS-USER-17 ← C51
- PASS-USER-18 ← C29
- PASS-USER-19 ← C34, C35
- PASS-USER-20 ← C39
- PASS-USER-21 ← C23, C25
- PASS-COND-01 ← C19
- PASS-BEING-01 ← C45
- PASS-BEING-02 ← C43
- PASS-BEING-03 ← C44
- PASS-BEING-04 ← C48
- PASS-BEING-05 ← C50
- PASS-BEING-06 ← C46
- PASS-BEING-07 ← C47
- PASS-BEING-10 ← C45, C46

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PASS | PASS |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DOUBLE-YELLOW BARRIER | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ROUNDABOUT | ROUNDABOUT |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
