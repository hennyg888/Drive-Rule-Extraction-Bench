# Semantic match: ca_parking_full-corpus_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_parking_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-155318-eval-match-all` |
| Gold rules | 49 covered, 10 partial, 5 missing |
| Extracted rules (53) | 53 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (10)

- **PARK-GEN-03** (strength; strength): C3 says "SHOULD signal"; gold says "MUST signal" when pulling next to or away from the curb.
  - gold: WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.
  - C3 (PARK-GEN-03): WHEN about to pull next to the curb or away from the curb, the DRIVER SHOULD signal.
- **PARK-GEN-06** (action; faithfulness): C6 omits gold's "check the blind spots by looking over the right and left shoulders" before opening the door.
  - gold: WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.
  - C6 (PARK-GEN-06): WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST look carefully for passing vehicles, bicycles and motorcycles and exit only when safe.
- **PARK-PAR-07** (strength; strength): C13 makes "ends parallel to and within 18 inches" a MUST; gold says "SHOULD end with the vehicle parallel".
  - gold: WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb.
  - C13 (PARK-PARK-05): WHEN backing into a space while PARALLEL PARKING AND the rear wheel is within 18 inches of the curb, the DRIVER MUST turn the steering wheel away from the curb and straighten out, pulling forward and backward if needed, so the vehicle ends parallel to and within 18 inches of the curb.
- **PARK-HILL-06** (strength; strength): C18 makes "wheel gently touches the curb" part of a MUST; gold says "SHOULD let the front wheel gently touch".
  - gold: WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.
  - C18 (PARK-HILL-04): WHEN PARKING headed uphill AND there is a curb, the DRIVER MUST turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches so the wheel gently touches the curb.
- **PARK-CURB-07** (exception; conditions and exceptions): C24 extends bus exception to "stand, or PARK"; gold says "MUST NOT stand or park" with no exception.
  - gold: WHEN at a red painted curb, the DRIVER MUST NOT stand or park.
  - C24 (PARK-CURB-05): WHEN at a red painted curb, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.
- **PARK-PROH-10** (condition; conditions and exceptions): C35 bans "within 20 feet" everywhere; gold limits 20 feet to "where no curb extension is present", 15 feet otherwise.
  - gold: WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.
  - C35 (PARK-PROH-10): WHEN within 20 feet of a marked or unmarked CROSSWALK OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT PARK or leave the vehicle.
- **PARK-EMER-01** (exception; conditions and exceptions): C43 has no exception; gold adds "UNLESS the vehicle is on a freeway".
  - gold: WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.
  - C43 (PARK-EMER-01): WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers.
- **PARK-EMER-12** (exception; conditions and exceptions): C49 applies freeway exceptions "not enough space on the shoulder OR guardrail" to roadside stops; gold says simply "stay in the vehicle until help arrives".
  - gold: WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.
  - C49 (PARK-EMER-07): WHEN stopped on a freeway or roadside because of vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
- **PARK-EMER-13** (strength; strength): C53 says "SHOULD consider... activating the emergency flashers"; gold says "MUST activate the emergency flashers and wait".
  - gold: WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve.
  - C53 (PARK-EMER-11): WHEN fog becomes too thick to drive safely, the DRIVER SHOULD consider pulling off the road, activating the emergency flashers and waiting for conditions to improve.
- **PARK-EMER-15** (exception; conditions and exceptions): C50 has no exception; gold adds "UNLESS there is not enough space on the shoulder OR there is a guardrail" etc.
  - gold: WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.
  - C50 (PARK-EMER-08): WHEN the vehicle is disabled on a freeway AND the DRIVER must get out, the DRIVER MUST exit and get back in on the right side, away from traffic, and return to the vehicle as soon as possible.

## Conflicting extracted rules (0)


## Missing gold rules (5)

- PARK-PROH-14: WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.
- PARK-NOSTP-05: WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.
- PARK-NOSTP-06: WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.
- PARK-EMER-14: WHEN driving in high winds, the DRIVER SHOULD pull over and wait for the storm to pass when it is safer to do so.
- PARK-EMER-16: WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (49)

- PARK-GEN-01 ← C1
- PARK-GEN-02 ← C2
- PARK-GEN-04 ← C4
- PARK-GEN-05 ← C5
- PARK-GEN-07 ← C7
- PARK-GEN-08 ← C8
- PARK-PAR-01 ← C9
- PARK-PAR-02 ← C10
- PARK-PAR-03 ← C11
- PARK-PAR-04 ← C12
- PARK-PAR-05 ← C13
- PARK-PAR-06 ← C14
- PARK-HILL-01 ← C15
- PARK-HILL-02 ← C16
- PARK-HILL-03 ← C17
- PARK-HILL-04 ← C18
- PARK-HILL-05 ← C19
- PARK-CURB-01 ← C20
- PARK-CURB-02 ← C21
- PARK-CURB-03 ← C22
- PARK-CURB-04 ← C23
- PARK-CURB-05 ← C24
- PARK-CURB-06 ← C25
- PARK-PROH-01 ← C26
- PARK-PROH-02 ← C27
- PARK-PROH-03 ← C28
- PARK-PROH-04 ← C29
- PARK-PROH-05 ← C30
- PARK-PROH-06 ← C31
- PARK-PROH-07 ← C32
- PARK-PROH-08 ← C33
- PARK-PROH-09 ← C34
- PARK-PROH-11 ← C36
- PARK-PROH-12 ← C37
- PARK-PROH-13 ← C38
- PARK-NOSTP-01 ← C39
- PARK-NOSTP-02 ← C40
- PARK-NOSTP-03 ← C41
- PARK-NOSTP-04 ← C42
- PARK-EMER-02 ← C44
- PARK-EMER-03 ← C45
- PARK-EMER-04 ← C46
- PARK-EMER-05 ← C47
- PARK-EMER-06 ← C48
- PARK-EMER-07 ← C49
- PARK-EMER-08 ← C50
- PARK-EMER-09 ← C51
- PARK-EMER-10 ← C52
- PARK-EMER-11 ← C53

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | (no gold equivalent) |
| PARALLEL PARK | PARALLEL PARK |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
