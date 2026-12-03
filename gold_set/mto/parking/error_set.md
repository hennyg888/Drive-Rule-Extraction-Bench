# Error set: confirmed error types

Kinds of error that were confirmed and fixed at triage while building the parking gold set (steps a0–a3, b0–b3 and the final check c0; the frozen set is `gold_set.json`, 90 rules). Examples give the step and finding id: a0 = `a0_freeform_report.md` (M = major, other letters minor), a1 = `a1_format_report.txt`, S2 = `a2_atomic_report.md`, S3 = `a3_aggregate_report.md`; the b steps use the same naming. Rule ids are as they were at that step.

The overtaking `gold_set/mto/overtaking/error_set.md` lists the same kinds of error for that topic.

The companion list of reported errors that were rejected is `allow_list.md`.

## Faithfulness: the rule says something the handbook does not

- **Words added that the handbook does not use.**
  - a0 M1: PARK's definition had "stop **and leave**".
- **A statement of awareness or information made into a rule.**
  - a0 M8: GEN-02 "SHOULD be aware that not all parking by-laws are posted"; removed, the sentence moved to GEN-01's note.
- **A "may have to" or an example made into a duty.**
  - a0 M7: OUT-05 "more quickly in heavier traffic" moved to the note.
  - b2 S2-012: 8.16's "make sure", only an example under "Avoid stopping", had been made INSTRUCTION.
- **MAY ONLY reading in a prohibition the handbook does not state.**
  - a2 S2-016: SIGN-01 went from MAY ONLY to MAY.
- **Part of a handbook sentence or qualifier left out.**
  - a0 G7 ("carefully", "as soon as"); a2 S2-023 ("valid" permit); S2-052 ("as you continue to reverse"); S2-055 ("or" became "and"); S2-064 (front-and-rear scan); S2-108 ("from any direction"); S2-110 ("as near as is practical").
  - b2 S2-063: "or other enforcement officers".
  - a2 S2-119, b2 S2-059: 13.97's side-street alternative and "where possible".
- **A road-test detail merged into a general rule when it differs from the general text.** Keep the general text and record the road-test version in the note.
  - a0 M6 (29.248 on SEC-01), a2 S2-043 and S2-044 (29.240 on PAR-06).
  - b2 S2-037, S2-039: OUT-02 and OUT-04 split into roadside stop vs parallel-parking space.
- **Possibility wording dropped.**
  - a2 S2-081: "there is a chance of traffic or pedestrians overtaking".

## Strength (force and modal)

- **A stated penalty with INSTRUCTION force.**
  - a0 M4: DOOR-01 (22.133) is now REQUIREMENT.
- **A "required" sentence's second half given a weaker force.**
  - b3 S3-009: PULL-02 is now REQUIREMENT.
- **The same rule split by strength.** Merge it back into one rule with the stronger wording, and record the weaker passage in the note.
  - Reviewer decision after b3: COND-08 into COND-02, COND-09 into COND-05, LOC-18 into LOC-17.
- **A requirement and advised wording sharing one modal**, within one sentence.
  - a2 S2-104: COND-06's "preferably off the road" became the ADVICE rule COND-10 (now COND-08).

## Conditions and exceptions

- **A condition broader than the handbook's context.**
  - a2 S2-007: LOC-02 covered stops at signals; now "pull over and stop".
  - a2 S2-085: "a parking space", where the source is parallel parking only.
  - a2 S2-116: PULL-05's condition was not in the cited text.
  - b0 m2: PULL-11's "has not yet entered a roundabout" held almost everywhere.
- **A condition that repeats the action.**
  - a2 S2-006: LOC-01 "WHEN stopping to PARK".
- **An exception that lifts a duty the handbook only delays.**
  - a0 M5 (RS-02, an action inside UNLESS), a2 S2-056 (PAR-10): add a companion rule for the exception case (RS-11, PAR-11).
- **An exception not supported by the cited blocks.** Cite the blocks it rests on and say in the note that it is inferred.
  - b2 S2-003, S2-005, S2-006, S2-007, S2-055.
- **An exception wider than its support.**
  - b2 S2-005: GEN-04's fog case; lights on in fog do not need the engine.

## Conflicts between rules

- **Two rules give the same DRIVER opposite duties in the same situation.** Add an exception to the general rule, cite its source, and link the rules in the notes.
  - a0 M3: ACC-01 windshield vs ACC-03 dashboard; one display condition.
  - a3 S3-007, b0 M1: LOC-02's shoulder vs the emergency-vehicle, animal, drowsiness and poor-visibility rules.
  - a3 S3-008: LOC-01 vs parking at a curb.
  - a3 S3-009, b3 S3-006: GEN-02 and GEN-04's shut-down vs roadside stops, fog, vehicle trouble, being stranded, and snowmobiles.
  - a3 S3-010: PULL-04 (no shoulder) vs a police pull-over (shoulder).
- **A vocabulary definition that makes rules forbid stops other rules require.**
  - b3 S3-011: PARK and STAND now exclude stops required by traffic, a traffic control device or a police officer.

## Granularity

- **Two actions or situations under one rule.** Split it; this is not to be confused with a split by strength (see `allow_list.md`).
  - a0 M5 (PAR-05 checks vs signalling), a2 S2-068 (RS-03 curb stop vs RS-12 steer and slow), a2 S2-092 (OUT-06/07), a2 S2-113 (PULL-04 vs freeway-only PULL-08), b2 S2-037 and S2-039.

## Grammar and wording

- **A CAPS term with no vocabulary entry.**
  - a0 M2: NO STANDING.
- **A lowercase vocabulary term where its defined meaning is intended.**
  - a1: "driver's door" became "DRIVER's door"; "park" became "PARK" in COND-01 and SNOW-02.
- **A lowercase look-alike that trips stage 1 and means something else.** Reword it.
  - a1: "into park" became "to P".
- **Lowercase "must" inside a condition.**
  - a2 S2-008, S2-123; b0 m1.
- **A referent that is unclear.**
  - a2 S2-030 ("it"), S2-046 ("the rear bumper"), S2-073 ("the signal"); b2 S2-026 ("the vehicle in front"), S2-042, S2-064 ("the traffic island").
- **A title that does not match the statement.**
  - a2 S2-040, b2 S2-047.

## Vocabulary and terminology

- **A definition that builds in usage, an entitlement or a condition of use.** Define the thing itself.
  - a0 V2, b2 S2-019: ACCESSIBLE PARKING PERMIT.
- **A defined term never used.**
  - a0 V1: PEDESTRIAN CROSSOVER, removed.
- **A key handbook term left lowercase and undefined.**
  - a2 S2-014: BIKE BOX.
  - a2 S2-109: EMERGENCY VEHICLE.
  - b2 S2-043: WARNING SIGN OF SERIOUS DROWSINESS, for a condition that pointed to a list.
- **A definition too narrow for the rules that use it.**
  - a2 S2-118, a3 S3-012: DRIVER was widened to "…on a road or trail" for the snowmobile rules. It went back to "A person driving a motor vehicle on the road." when those rules were ruled out at c0 X1.

## Citations

- **A list item cited without the line that introduces it.**
  - a0 C1, applied to every rule.
- **A cited block that does not support the rule, or belongs to another situation.**
  - a0 C2 (29.272, three-point turn), a0 C3 (11.24, permit misuse), a0 M5 (29.236, 29.268 on RS-02).
- **A supporting block not cited.**
  - a0 C4 (13.27), a2 S2-028 (11.26), S2-094 (13.28–13.35), b3 S3-004 (18.133, the bilingual sign).
- **Penalty parts not traced to their sources.**
  - a3 S3-006 (23.36), b0 m3 (30.70's condition).

## Vague terms

- **A vague word kept in the statement but not listed.** As in overtaking, this is the most common error.
  - a0 ("slowly", "smoothly", "has trouble", "about", "steadily", …); a2 S2-009 ("on a curve", "on a hill"), S2-033, S2-060, S2-077, S2-091, S2-096, S2-103, S2-122; b2 S2-020.
- **A vague-term entry narrower than the phrase.**
  - a2 S2-069, b2 S2-029.

## Notes

- **A wrong cross-reference.**
  - a0 N1: LOC-13 pointed to COND-03 for COND-04.
- **A vague-term explanation that contradicts the evidence.**
  - a0 N3: the 150 m gap is in the handbook.
- **An inference not stated in the note.**
  - a2 S2-011 ("it" read as the building), S2-061 (generalised from two contexts), b2 S2-014 (time limit from the sign image).
- **The stronger of two wordings recorded without saying so.**
  - b2 S2-046: COND-02.
- **A missing link to a related rule.**
  - a2 S2-005, S2-012, S2-025, S2-031, S2-099; b2 S2-033, S2-052.

## Coverage: rules the set left out

- **"Where not to stop" rules outside the parking page.**
  - a0 M10.1 (bike box), a3 S3-001 (railway tracks), b0 m4 (roundabout).
- **Where to pull over for emergency vehicles and police.**
  - a0 M10.2, M10.5; a3 S3-002 (roundabout, intersection).
- **Stopping off the road after a vehicle failure.**
  - a0 M10.4 (stuck pedal, headlights), a3 S3-003 (blowout), b3 S3-003 (minor collision).
- **Door-opening rules outside the parking page.**
  - b3 S3-002: 15.10.

## Scope: rules a driving model cannot act on

Found at the final check (c0), by reviewer instruction. The gold set guides a driving model, so rules that apply only to a human driver are out of scope.
- **A rule from a vehicle type outside the topic.**
  - c0 X1: snowmobile trail stops (SNOW-01, SNOW-02) were removed, along with their knock-on edits: the GEN-02 and GEN-04 exceptions, and DRIVER's definition.
- **A rule triggered by a human driver's condition.**
  - c0 X2: drowsiness (COND-01) and its vocabulary term were removed, and LOC-02's exception was narrowed.
- **A rule that prescribes a human body technique.**
  - c0 X3: the Dutch reach (DOOR-02) and its vocabulary term were removed.
- **A human-only step written into the condition of a rule about a vehicle failure.** Keep the rule, drop the step from the condition, and record it in the note.
  - c0 X6: "AND lifting it with the foot has not worked" (stuck pedal).
  - c0 X7: "after the switch is checked" (headlights).
