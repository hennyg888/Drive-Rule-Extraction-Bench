# Semantic match: ca_overtaking_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 44 covered, 6 partial, 2 missing |
| Extracted rules (52) | 48 match, 0 conflict, 0 duplicate, 1 out of scope, 3 extra |

## Partial gold rules (6)

- **PASS-SIDE-01** (condition; conditions and exceptions): C20 omits the case "overtaking a LIGHT RAIL VEHICLE" that gold lists among the cases allowing a pass on the right.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C20 (PASS-SIDE-01): WHEN an open highway has two or more lanes in the driver's direction OR the vehicle ahead is turning left and the driver can safely pass on the right OR the street is one-way, the DRIVER MAY ONLY pass on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C33 says "MUST pass on its left" with no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C33 (PASS-LARGE-04): WHEN passing a large vehicle or truck, the DRIVER MUST pass on its left, stay alongside no longer than needed, and move ahead of it after passing.
- **PASS-USER-04** (strength; strength): C35 says "MAY pass it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C35 (PASS-TRANS-02): WHEN a bus, streetcar, or trolley is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY pass it at no more than 10 mph.
- **PASS-USER-17** (strength; strength): C51 says "MUST NOT drive past the patrol vehicle"; gold says "SHOULD NOT drive past the patrol vehicle".
  - gold: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
  - C51 (PASS-EMER-03): WHEN following the patrol vehicle conducting a TRAFFIC BREAK, the DRIVER MUST NOT drive past the patrol vehicle or speed up before the officer turns off the emergency lights and traffic conditions allow normal speed.
- **PASS-USER-18** (condition; conditions and exceptions): C34 applies only "when passing a transit vehicle beside a SAFETY ZONE"; gold applies "when approaching or passing a SAFETY ZONE".
  - gold: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
  - C34 (PASS-TRANS-01): WHEN passing a transit vehicle beside a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- **PASS-BEING-02** (condition; conditions and exceptions): C22 lacks gold's condition that "the DRIVER is slower than the cars behind"; it applies to any driver with cars behind.
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C22 (PASS-BEING-01): WHEN on a two-lane road with a turnout area or lane for letting cars behind pass, the DRIVER MUST merge into the turnout to allow those cars to pass.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.

## Duplicates (0)

None.

## Out of scope (1)

- C28 (PASS-BEING-07): WHEN choosing to drive slower than other traffic, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes

## Extra (no gold equivalent) (3)

- C37 (PASS-TRANS-04): WHEN a school bus flashes yellow lights in preparation to stop for children, the DRIVER MUST slow down and prepare to stop.
- C41 (PASS-BIKE-03): WHEN riding slower than the flow of traffic and passing a vehicle or bicycle traveling in the same direction, the CYCLIST MAY move away from the right curb or edge of the road to pass.
- C45 (PASS-BIKE-07): WHEN preparing to turn across a CYCLIST's path, the DRIVER MUST merge safely behind the CYCLIST rather than overtaking and cutting in front.

## Covered gold rules (44)

- PASS-GEN-01 ← C8
- PASS-GEN-02 ← C9
- PASS-GEN-03 ← C10
- PASS-GEN-04 ← C11
- PASS-GEN-05 ← C7
- PASS-MARK-01 ← C1
- PASS-MARK-02 ← C2
- PASS-MARK-03 ← C3
- PASS-MARK-04 ← C4
- PASS-LOC-01 ← C13
- PASS-LOC-02 ← C14
- PASS-LOC-03 ← C15
- PASS-LOC-04 ← C18
- PASS-LOC-05 ← C17
- PASS-LOC-06 ← C5
- PASS-LOC-07 ← C6
- PASS-PROC-01 ← C12
- PASS-PROC-02 ← C16
- PASS-SIDE-02 ← C21
- PASS-USER-01 ← C31
- PASS-USER-03 ← C33
- PASS-USER-05 ← C36
- PASS-USER-06 ← C40
- PASS-USER-07 ← C42
- PASS-USER-08 ← C43, C39
- PASS-USER-09 ← C44
- PASS-USER-10 ← C46
- PASS-USER-11 ← C47
- PASS-USER-12 ← C48
- PASS-USER-15 ← C52
- PASS-USER-16 ← C50
- PASS-USER-19 ← C39, C42
- PASS-USER-20 ← C38
- PASS-USER-21 ← C30, C32
- PASS-COND-01 ← C19
- PASS-BEING-01 ← C24
- PASS-BEING-03 ← C23
- PASS-BEING-04 ← C27
- PASS-BEING-05 ← C29
- PASS-BEING-06 ← C25
- PASS-BEING-07 ← C26
- PASS-BEING-08 ← C49
- PASS-BEING-09 ← C49
- PASS-BEING-10 ← C24, C25

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BLIND SPOT | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| CROSSWALK | CROSSWALK |
| ROUNDABOUT | ROUNDABOUT |
| TRAFFIC BREAK | TRAFFIC BREAK |
