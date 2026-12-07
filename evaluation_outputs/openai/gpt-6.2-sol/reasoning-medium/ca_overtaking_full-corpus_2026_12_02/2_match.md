# Semantic match: ca_overtaking_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 40 covered, 8 partial, 4 missing |
| Extracted rules (63) | 49 match, 0 conflict, 0 duplicate, 2 out of scope, 12 extra |

## Partial gold rules (8)

- **PASS-MARK-02** (condition; conditions and exceptions): C2 only forbids crossing "to PASS"; gold requires staying right and "not pass over them" in all cases except listed exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C2 (PASS-MARK-02): WHEN a proposed PASS would take the vehicle across double solid yellow lines, the DRIVER MUST NOT cross the lines to PASS.
- **PASS-MARK-03** (strength; strength): C4 says "MAY ONLY PASS across the broken yellow line"; gold is a plain permission "MAY pass" that restricts nothing elsewhere.
  - gold: WHEN a broken yellow line is next to the PASSER's driving lane AND it is safe, the PASSER MAY pass.
  - C4 (PASS-MARK-04): WHEN a broken yellow line is next to the DRIVER's lane AND it is safe to pass, the DRIVER MAY ONLY PASS across the broken yellow line.
- **PASS-SIDE-01** (condition; conditions and exceptions): C25 omits the case "overtaking a LIGHT RAIL VEHICLE" from the list where passing on the right is allowed.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C25 (PASS-SIDE-01): WHEN an open highway has at least two lanes in the DRIVER's direction OR the vehicle ahead is turning left and can safely be passed on the right OR the DRIVER is on a one-way street, the DRIVER MAY ONLY PASS on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C31 says "MUST PASS on the left" with no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C31 (PASS-LARGE-04): WHEN passing a large vehicle or truck, the DRIVER MUST PASS on the left, spend no more time beside it than necessary, and move ahead after passing.
- **PASS-USER-11** (exception; conditions and exceptions): C48 adds "UNLESS there is a steady flow of oncoming vehicles"; gold rule has no exception.
  - gold: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
  - C48 (PASS-BIKE-10): WHEN on a two-lane road with an oncoming vehicle to the left and a CYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, and then move left to PASS the CYCLIST with at least 3 feet of clearance, UNLESS there is a steady flow of oncoming vehicles.
- **PASS-USER-18** (condition; conditions and exceptions): C32 applies only "passing a bus, streetcar, or trolley beside a SAFETY ZONE"; gold applies whenever "approaching or passing a SAFETY ZONE".
  - gold: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
  - C32 (PASS-TRANS-01): WHEN passing a bus, streetcar, or trolley beside a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- **PASS-USER-19** (condition; conditions and exceptions): C39 applies only "on a shared roadway"; gold requires leaving space "WHEN passing a BICYCLIST" in every case.
  - gold: WHEN passing a BICYCLIST, the PASSER MUST leave space between the vehicle and the BICYCLIST.
  - C39 (PASS-BIKE-01): WHEN passing a CYCLIST on a shared roadway, the DRIVER MUST maintain at least 3 feet of clearance between the vehicle and the CYCLIST.
- **PASS-BEING-10** (exception; conditions and exceptions): C59 says "maintaining lane position" with no exception; gold adds "UNLESS the passing vehicle is a motorcycle".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C59 (PASS-BEING-04): WHEN another vehicle is passing the DRIVER's vehicle OR another vehicle signals an intent to pass the DRIVER's vehicle, the DRIVER MUST allow the vehicle to PASS while maintaining lane position and speed.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PASS-LOC-06: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE to pass.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (2)

- C60 (PASS-BEING-05): WHEN traveling slower than other traffic AND a sign reading “Slower traffic keep right” applies, the DRIVER MUST keep right. — slower traffic keeping right is out of scope per scope notes
- C62 (PASS-BEING-07): WHEN choosing to drive slower than other traffic on a road with multiple lanes in the same direction, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes

## Extra (no gold equivalent) (12)

- C3 (PASS-MARK-03): WHEN a proposed passing path would go onto or across two sets of solid double yellow lines spaced at least 2 feet apart, the DRIVER MUST NOT drive on or over the barrier, UNLESS the path uses a designated opening.
- C6 (PASS-MARK-06): WHEN using a carpool lane to PASS, the DRIVER MUST enter and exit only at designated openings without crossing double solid lines.
- C9 (PASS-PROC-02): WHEN about to change lanes to begin or finish a PASS, the DRIVER MUST signal, check mirrors and traffic behind and beside the vehicle, look over the shoulder toward the intended lane to check the BLIND SPOT for vehicles, motorcyclists, and bicyclists, verify the lane is clear and has enough space, and avoid drifting into another lane during the check.
- C10 (PASS-PROC-03): WHEN planning to change lanes on a freeway to begin or finish a PASS, the DRIVER SHOULD signal at least 5 seconds before changing lanes.
- C15 (PASS-PROC-08): WHEN accelerating to PASS or otherwise carrying out a PASS, the DRIVER MUST NOT drive faster than is safe for the current road conditions.
- C21 (PASS-LOC-06): WHEN the intended passing path would use a bicycle lane, the DRIVER MUST NOT drive in the bicycle lane merely to PASS.
- C35 (PASS-MOTO-01): WHEN sharing the road with a motorcycle AND it is possible to give the motorcycle the full lane, the DRIVER SHOULD give the motorcycle the full lane.
- C36 (PASS-MOTO-02): WHEN passing traffic by sharing a lane with another vehicle, the DRIVER of a motorcycle MAY share the lane to PASS.
- C40 (PASS-BIKE-02): WHEN traveling slower than the flow of traffic AND passing a vehicle or bicycle traveling in the same direction, the CYCLIST MAY move away from the right curb or edge of the road to PASS.
- C46 (PASS-BIKE-08): WHEN preparing to turn near a CYCLIST traveling in the same direction, the DRIVER MUST merge safely behind the CYCLIST.
- C52 (PASS-HAZ-03): WHEN approaching a school bus flashing yellow lights in preparation to stop, the DRIVER MUST slow down and prepare to stop.
- C55 (PASS-HAZ-06): WHEN a proposed passing path would take the vehicle near a collision, the DRIVER SHOULD NOT drive near the collision, UNLESS it is not possible to avoid it.

## Covered gold rules (40)

- PASS-GEN-01 ← C11
- PASS-GEN-02 ← C12
- PASS-GEN-03 ← C13
- PASS-GEN-04 ← C19
- PASS-GEN-05 ← C8
- PASS-MARK-01 ← C1
- PASS-MARK-04 ← C5
- PASS-LOC-01 ← C16
- PASS-LOC-02 ← C17
- PASS-LOC-03 ← C18
- PASS-LOC-04 ← C27
- PASS-LOC-05 ← C22
- PASS-LOC-07 ← C7
- PASS-PROC-01 ← C14
- PASS-PROC-02 ← C20
- PASS-SIDE-02 ← C26
- PASS-USER-01 ← C29
- PASS-USER-03 ← C31
- PASS-USER-04 ← C33
- PASS-USER-05 ← C34
- PASS-USER-06 ← C37
- PASS-USER-07 ← C43
- PASS-USER-08 ← C44
- PASS-USER-09 ← C45
- PASS-USER-10 ← C47
- PASS-USER-12 ← C49
- PASS-USER-13 ← C41
- PASS-USER-15 ← C54
- PASS-USER-16 ← C50, C51
- PASS-USER-17 ← C24
- PASS-USER-20 ← C53
- PASS-USER-21 ← C28, C30
- PASS-COND-01 ← C23
- PASS-BEING-01 ← C59
- PASS-BEING-02 ← C56, C57
- PASS-BEING-03 ← C58
- PASS-BEING-04 ← C61
- PASS-BEING-05 ← C63
- PASS-BEING-06 ← C38
- PASS-BEING-07 ← C42

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PASS | PASS |
| PASSING LANE | PASSING LANE |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
