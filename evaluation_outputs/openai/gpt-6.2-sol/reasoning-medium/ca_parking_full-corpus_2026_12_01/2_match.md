# Semantic match: ca_parking_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 54 covered, 4 partial, 6 missing |
| Extracted rules (62) | 53 match, 0 conflict, 0 duplicate, 6 out of scope, 3 extra |

## Partial gold rules (4)

- **PARK-GEN-01** (condition; conditions and exceptions): C23 applies only "when entering a BICYCLE LANE for parking"; gold bans driving in bicycle lanes generally, with entering/leaving road and turning exceptions.
  - gold: WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION.
  - C23 (PARK-LOC-01): WHEN entering a BICYCLE LANE for parking, the DRIVER MUST NOT drive in the BICYCLE LANE, UNLESS parking there is permitted.
- **PARK-CURB-06** (condition; conditions and exceptions): C22 covers only "at a blue curb"; gold also includes "a space marked with the disabled person parking sign".
  - gold: WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.
  - C22 (PARK-CURB-06): WHEN at a blue curb, the DRIVER MUST NOT park, UNLESS the driver is a disabled person or is transporting a disabled person AND the vehicle displays a special disabled parking placard or license plate.
- **PARK-EMER-01** (exception; conditions and exceptions): C46 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C46 (PARK-ROAD-01): WHEN needing to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers or use the turn signals if the vehicle has no emergency flashers.
- **PARK-EMER-07** (action; faithfulness): C49 says "stay in the vehicle with the doors locked"; gold also requires "the seat belt on until help arrives".
  - gold: WHEN the vehicle is stopped on a freeway because of an emergency or vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C49 (PARK-ROAD-04): WHEN a stop on a freeway is necessary, the DRIVER MUST park completely off the pavement and stay in the vehicle with the doors locked until help arrives, UNLESS remaining inside a disabled vehicle is less safe than getting out and staying away from freeway traffic.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-08: WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic.
- PARK-EMER-09: WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.
- PARK-EMER-12: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
- PARK-EMER-15: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (6)

- C40 (PARK-STOP-01): WHEN stopping at a LIMIT LINE, the DRIVER MUST NOT cross over the line while coming to a stop. — about stopping position at a limit line, a traffic-control stop
- C51 (PARK-ROAD-06): WHEN an emergency vehicle is using a siren and red lights, the DRIVER MUST drive to the right edge of the road and stop until the emergency vehicles have passed, first clearing the INTERSECTION if already in it and pulling right as soon as it is safe. — pulling over for emergency vehicles is out of scope per scope notes
- C52 (PARK-ROAD-07): WHEN a law enforcement officer or firefighter directs the driver where to stop, the DRIVER MUST stop as directed even if the direction conflicts with an existing sign, signal, or law. — stops required by officers' traffic direction are out of scope
- C58 (PARK-ROAD-13): WHEN driving and needing to place or return a phone call, the DRIVER MUST pull safely off the road before making the call. — pulling off to use a phone is out of scope per scope notes
- C59 (PARK-ROAD-14): WHEN involved in a collision, the DRIVER MUST stop and not leave the scene. — crash duties are out of scope per scope notes
- C60 (PARK-ROAD-15): WHEN involved in a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic and then call 911. — crash duties are out of scope per scope notes

## Extra (no gold equivalent) (3)

- C2 (PARK-MOVE-02): WHEN entering the road from a curb OR a shoulder, the DRIVER SHOULD use the right lane.
- C38 (PARK-LOC-16): WHEN designating parking spaces on public streets, the LOCAL AUTHORITY MAY reserve spaces for electric vehicle charging.
- C56 (PARK-ROAD-11): WHEN the vehicle has stabilized after a tire blowout, the DRIVER SHOULD continue slowing down and pull off the road where and when it is safe.

## Covered gold rules (54)

- PARK-GEN-02 ← C24
- PARK-GEN-03 ← C1
- PARK-GEN-04 ← C5
- PARK-GEN-05 ← C11
- PARK-GEN-06 ← C10
- PARK-GEN-07 ← C61
- PARK-GEN-08 ← C62
- PARK-PAR-01 ← C3
- PARK-PAR-02 ← C4
- PARK-PAR-03 ← C5, C11
- PARK-PAR-04 ← C6
- PARK-PAR-05 ← C7
- PARK-PAR-06 ← C9
- PARK-PAR-07 ← C8
- PARK-HILL-01 ← C12
- PARK-HILL-02 ← C13, C12
- PARK-HILL-03 ← C14, C16
- PARK-HILL-04 ← C15
- PARK-HILL-05 ← C16
- PARK-HILL-06 ← C15
- PARK-CURB-01 ← C17
- PARK-CURB-02 ← C18
- PARK-CURB-03 ← C19
- PARK-CURB-04 ← C20
- PARK-CURB-05 ← C21
- PARK-CURB-07 ← C21
- PARK-PROH-01 ← C25
- PARK-PROH-02 ← C26
- PARK-PROH-03 ← C27
- PARK-PROH-04 ← C28
- PARK-PROH-05 ← C29
- PARK-PROH-06 ← C30
- PARK-PROH-07 ← C31
- PARK-PROH-08 ← C32
- PARK-PROH-09 ← C33
- PARK-PROH-10 ← C34
- PARK-PROH-11 ← C35
- PARK-PROH-12 ← C36
- PARK-PROH-13 ← C37
- PARK-PROH-14 ← C39
- PARK-NOSTP-01 ← C42
- PARK-NOSTP-02 ← C45
- PARK-NOSTP-03 ← C44
- PARK-NOSTP-04 ← C43
- PARK-NOSTP-05 ← C41
- PARK-EMER-02 ← C47
- PARK-EMER-03 ← C47
- PARK-EMER-04 ← C48
- PARK-EMER-05 ← C57
- PARK-EMER-06 ← C49
- PARK-EMER-10 ← C50
- PARK-EMER-11 ← C54
- PARK-EMER-13 ← C55
- PARK-EMER-14 ← C53

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARKER | DRIVER |
| BICYCLE LANE | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| PARALLEL PARKING | PARALLEL PARK |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
| LOCAL AUTHORITY | (no gold equivalent) |
