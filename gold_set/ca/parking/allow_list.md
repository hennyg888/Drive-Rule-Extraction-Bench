# Allow list: reported "errors" that are not errors

Kinds of finding that were rejected or ignored at triage while building the CA parking gold set (steps a0–b3). A future finding of one of these kinds can be rejected by pointing here.

Examples give the step and finding id:
- a0 = `a0_freeform_report.md` (M = major; C, V, G, P, VT, N = minor)
- a1 = `a1_format_report.txt`
- a2 S2 = `a2_atomic_report.md`, a3 S3 = `a3_aggregate_report.md`
- b0 = `b0_freeform_report.md` (M = major, m = minor)
- b2 S2 = `b2_atomic_report.md`, b3 S3 = `b3_aggregate_report.md`
- c0 X = the human-only scope check in `c0_freeform_report.md`, run after the freeze (2026-12-05)

Rule ids are as they were at that step. The parallel-parking rules were PARK-PAR-01 and PARK-PARK-02 to -06 in the raw draft; a0 M1 gave them all the group PAR, and the a0 report calls them PAR-01 to PAR-06 throughout. Apart from that, no rules were renumbered: new rules were always added at the end of their group.

Where the same kind of finding came up in the finished CA overtaking gold set, its ruling was followed (`gold_set/ca/overtaking/allow_list.md`, `error_set.md`). They are listed here with CA parking examples, so this file stands on its own. The companion list of confirmed error types is `error_set.md`.

## Writing and grammar

- **A positive and a negated phrase in one MUST action**, written positive first and negated last, in place of separate MUST and MUST NOT rules. CURB-03: "MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted" (a0 M5).
  - a2 S2-030; b2 S2-016, S2-017.
- **The parts of one case joined by a lowercase "or" inside one fact, with the facts joined by the keyword AND.** In CURB-06's exception, "the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate", the placard applies to both cases. EMER-16's condition lists its three situations the same way (b0 M2).
  - a2 S2-036; b2 S2-019, S2-036.
- **A PROH condition that names the place with no subject**, as in "WHEN on a sidewalk, …, the DRIVER MUST NOT park or leave the vehicle." It follows 11.40's "Never park or leave your vehicle:" and the place, and its meaning is clear.
  - a2 S2-041 (PROH-03), S2-042 (PROH-06).
- **"Diagram" for a cited figure in a note.** task.md itself uses the word.
  - a2 S2-013 (PAR-02), S2-018 (PAR-04), S2-023 (HILL-03); b2 S2-008 (PAR-02).
- **The handbook's own name for the same place kept inside one rule**, such as CURB-05's "red zone marked for buses only" (11.33) beside "red painted curb".
  - a2 S2-034.
- **A sign named by its meaning, with a vocabulary term inside the name**: "a do-not-block-INTERSECTION sign" (a1). A legend in capitals fails the vocabulary check.
  - a2 S2-057 (the name was kept; only "at an INTERSECTION" was added); b2 S2-023.
- **The handbook's own words for the signal**: "signal" (9.28, 9.37) and "keep the signal on" (11.5), without naming the turn signal. PAR-02's note names the rule that turns it on.
  - b2 S2-003 (GEN-03), S2-007 (PAR-02).
- **PAR-06's "has finished the steps to PARALLEL PARK".** 11.12 follows the numbered steps 1 to 5 (11.4 to 11.10) and is not one of them.
  - b2 S2-010.
- **15.134's "the storm" kept in EMER-14**, tied to 15.129's high winds in the note (a2 S2-071), and **"when it is safer to do so" in the action** with its vague term (a2 S2-072).
  - b2 S2-032, S2-033.

## Vocabulary

- **park, stop and stand stay lowercase, with no vocabulary entries.** The handbook defines none of them, and names them side by side (11.33, 11.57). a0 M3 removed PARK.
  - a2 S2-039 (CURB-07).
- **No entry for a term the rule already explains, or the handbook names without defining:**
  - "blind spots" (a2 S2-007). The rule says how to check them, and the finished CA overtaking gold set writes it in lowercase.
  - "curb extension" (a2 S2-047).
  - "double park" (a2 S2-048, re-raising a0 N3).
- **SAFETY ZONE's definition leaves out the markings**, because the handbook gives them two ways (a0 V1: 13.18, 13.21). PROH-11's note gives both.
  - b3 S3-012.

## Vague terms

- **A measure with its unit is not vague** (a0 VT1; task.md: "Numbers the handbook gives … are not vague").
  - a2 S2-017 (PAR-04's "about a 45-degree angle").
- **A fact about the vehicle or the place is not a vague term.**
  - a2 S2-044 (whether a vehicle is zero-emission).
- **An action that gives a test the driver can apply is not vague**: HILL-02's "turn the wheels so the vehicle will not roll into the street".
  - b2 S2-012.
- **Low-confidence vague terms where the handbook's wording is kept and clear.**
  - a2 S2-049 ("wrong side of the street"), S2-054 ("in the middle of the CROSSWALK").
  - a2 S2-040, S2-050: the area a sign covers ("there"). The sign applies where it is posted (11.41).
- **"safely stay away" keeps the same entry in every rule that uses it** (EMER-07, EMER-15, EMER-16).
  - b2 S2-038.
- **EMER-09's "at the DRIVER's discretion" is not listed**: it is the wording that makes the rule a PERMISSION (17.48).
  - a2 S2-065; b2 S2-029.

## Strength

- **The colored-curb rules are INSTRUCTIONs, and the Illegal Parking rules are REQUIREMENTs** (a0 M4, M5).
  - The curb items are plain commands, and 11.28 says only that painted curbs have "special parking rules". The handbook does not call them regulatory.
  - The PROH rules are listed under the heading "Illegal Parking", which their notes give (a0 N1).
  - CURB-04 is a REQUIREMENT because 11.32 says "required" (a0).
  - a2 S2-033 (CURB-05), S2-037 (CURB-06); a3 S3-007; b2 S2-018 (CURB-06); b3 S3-010.
- **GEN-03 keeps MUST for pulling away from the curb** (a0 M7.1). The straight-line backing list's first two items are the traffic check (11.15) and the signal (11.16). So 11.19's "Repeat steps 1 and 2 to pull away from the curb" includes signalling. The note says so since a2, and 11.15 is cited since b2 S2-001.
  - a2 S2-004, S2-005 (fixed as a note only); b2 S2-002.

## Citations

- **The block that introduces a list stays cited with each list item** (a0 C1), even when it adds nothing by itself.
  - a2 S2-051 (NOSTP-01 keeps 12.94); b2 S2-021.
- **11.59 and 11.60 (electric vehicle charging) are not cited for PROH-07.** The handbook does not say those spaces are the zero-emission spaces of 11.47 (a2 S2-043).
  - a3 S3-003; b3 S3-006.
- **12.31 is not cited for NOSTP-01.** Its "Do not enter" is a different rule from 12.100's ban on stopping in or blocking the intersection; the note names it (a0 M7.3).
  - b3 S3-007.
- **Figure 11.6 stays on PAR-02.** It shows the car stopped alongside the parked car ahead of the space, which is all the note claims.
  - a2 S2-013; b2 S2-008.
- **Figure 11.11 stays on PAR-05.** It shows the straightened-out position that PAR-05's "straighten out" ends in.
  - b2 S2-009.
- **An inferred exception does not bring the other rule's blocks into the evidence.** EMER-01 does not cite 17.48 (PARK-EMER-09's block), as EMER-12 does not cite 11.57 or 17.47.
  - b2 S2-025.

## Conditions and exceptions

- **An exception inferred so that two rules do not contradict each other**, stated in the note: EMER-12's "UNLESS the vehicle is on a freeway" (a0 M8), and EMER-01's since a3 S3-005. The finished CA overtaking gold set did the same at its b3 S3-005.
  - a2 S2-068 (the atomic judge cannot see PARK-EMER-07); b2 S2-025 (it cannot see PARK-EMER-09).
- **An open list written as the listed cases**, with the note saying the list may not be complete: 17.49's "These include" in EMER-07's and EMER-15's exceptions and EMER-16's condition (a0 M8, b0 M1, b0 M2). An exception worded "it is safer …, such as" would make the rule's scope vague.
  - b2 S2-026, S2-037.
- **EMER-07's condition needs an emergency or vehicle trouble** (a3 S3-006), so that a law enforcement stop is not covered.
  - b2 S2-027.
- **A handbook word that only introduces the occasions of a list.** 15.37's "often … when you:" adds nothing to a rule whose condition is one of the occasions.
  - a2 S2-008 (GEN-05).
- **A condition that is already clear from the rest of the set, at low confidence.**
  - a2 S2-011 (GEN-08's "parked"), S2-032 (CURB-04's loading purpose, which CURB-03 states).
- **A reading stated in the note is not raised again**: PROH-12's usual meaning of double parking (a0 N3), PROH-10's curb-extension reading (a0 G1, a2 S2-046), HILL-03's two cases (a2 S2-022) and NOSTP-06's "stop in" (a2 S2-058).
  - a2 S2-048; b2 S2-013, S2-020, S2-024.

## Granularity

- **Splits the reviewer accepted are not merged back.** CURB-05 holds the stopping ban for every driver, with the bus exception, and CURB-07 holds standing and parking (a0 M6).
  - a2 S2-038.
- **One handbook step or block at one strength stays one rule**, with its parts in the handbook's order.
  - a2 S2-012 (PAR-01: finding the space and signalling, 11.4). The action was reworded instead. b2 S2-006.
  - a2 S2-053 (NOSTP-02: 13.172's two sentences). The rule was retitled instead. b2 S2-022: "without enough room to completely cross the tracks" can only qualify "begin crossing".
  - a2 S2-062 kept EMER-08's exiting and returning as one rule. b0 M1 reversed this, because 17.49 showed that the two parts need different exceptions.
- **An atomic-check fix that needs a rule the judge cannot see.**
  - a2 S2-038 (CURB-05), S2-068 (EMER-07).
- **Two rules that overlap but agree are linked by notes, not merged.** GEN-04 (15.25, 15.31) and PAR-03 (11.7) both check the blind spots before parallel parking; each is the handbook's own rule.
  - b3 S3-011 (fixed as notes only).

## Notes

- **A note addition that fixes no confident error.**
  - a2 S2-056 (NOSTP-05's kind of stop, settled at a0 M9.2).
  - b2 S2-028 and S2-035: the notes of EMER-07 and EMER-15 already give the sources and say the list may not be complete.
  - b2 S2-005: 11.12's motorcycle check before every exit contains 13.40's narrower case (next to traffic). b2 S2-015: HILL-06's note ties the touch to HILL-04's turn and roll back.

## Penalty

- **The four-hour removal on a freeway stays in EMER-06's note** (a0 P1). The removal follows from staying more than four hours, not from breaking EMER-06 or PROH-13.
  - a3 S3-008; b3 S3-005.

## Scope (parking, CA)

Decided by the reviewer.

- **In scope** (a finding that one of these is out of scope is rejected):
  - how and where to pull over for a law enforcement stop (EMER-10, 11.69–11.70);
  - staying with a vehicle stopped on a freeway, getting out on the side away from traffic, returning to it, and getting out and staying away where it is safer (EMER-07, EMER-08, EMER-15, EMER-16; 11.57 is in the parking chapter; b2 S2-034);
  - leaving children or animals in a parked vehicle (GEN-07, GEN-08);
  - driving in a bicycle lane to park (GEN-01, 10.73);
  - not stopping while merging onto a highway (NOSTP-05, a0 M9.2; a2 S2-056);
  - pulling off the road in fog or high winds (EMER-11, EMER-13, EMER-14);
  - staying in the vehicle until help arrives after a breakdown off the freeway (EMER-12; c0 X2, reviewer decision, although MTO parking a0 M10.3 left out "stay in the vehicle");
  - a noncommercial driver staying with the vehicle at a yellow curb (CURB-04; c0 X3, reviewer decision, close to the human-only test).
- **Out of scope: human-only steps inside a kept rule.** They are moved to the note, and the rule stays (CA turning a0 S3; MTO parking c0 X6).
  - Turning only the head, not the whole body or the steering wheel, when checking the blind spots (15.25; c0 X1, GEN-04 and GEN-06). The shoulder check itself stays, as in CA TURN-GEN-03.
- **Kept at c0, because the model can do them:** GEN-05's "turning the head" and PAR-03's "over the shoulder" (as CA TURN-GEN-04); HILL-01's and HILL-02's "in gear for a manual transmission" (selecting a gear when parked, not shifting while driving); PAR-06 and EMER-10.
- **Out of scope: stops that traffic control or right of way requires.**
  - Pulling over for emergency vehicles, 13.44 and 13.48 (a3 S3-001, b3 S3-001). The finished CA overtaking gold set has it as PASS-BEING-08 and PASS-BEING-09.
  - Signals (12.17) and railroad crossing signals (13.167, 13.168), including stopping 15 feet from the nearest track when warned of a train (b3 S3-004).
- **Out of scope: rules about the people rather than the stopped vehicle.**
  - Leaving a vehicle stalled on the tracks, 17.68–17.71 (a0 M9.6).
  - Dealing with the officer during a law enforcement stop, 11.71–11.74 and 11.78 (a0 M9.7).
  - Calling for roadside assistance, 9.65 (a2 S2-069). It is in EMER-12's note.
- **Out of scope: other driving rules.**
  - Starting the engine in a closed garage, 17.91 (a0 M9.8).
  - The straight-line backing exercise, 11.13–11.19 (a0 M9.9). GEN-03 takes only its signal step; cancelling the signal stays out (b2 S2-003).
  - Hand-over-hand steering, 9.16 (a3 S3-002). In parking it would also need 9.22–9.23's one-hand steering when backing.
  - Crash duties, 19.29, 19.31 and 19.34 (a0; b3 S3-003), driving with parking lights (9.46, 15.52, 15.139), and the traffic break (15.152).
  - Pulling off the road to make a phone call, 17.81 (b3 S3-008). It is a phone-use rule under "Cell Phones and Texting"; in the fog and wind rules, the stop itself is the safety measure.
- **Covered by another rule:**
  - Pulling off after a tire blowout, 17.23 (a0 M9.5; a3 S3-004; b3 S3-002). EMER-02 covers vehicle trouble.
- **Not a conflict:** GEN-02 (no stopping in a bus-only area) and CURB-05's bus exception. The exception only lifts CURB-05's own ban and permits nothing (b0, "Considered and not raised").

## Re-raising a settled triage

- **A finding that asks to undo an earlier triage decision** is rejected unless new evidence is given. Examples:
  - a2 S2-017 (a0 VT1), S2-033 and a3 S3-007 (a0 M4), S2-037 (a0 M5), S2-039 (a0 M3)
  - a2 S2-048 (a0 N3), S2-068 (a0 M8), S2-069 (a0 M8)
  - a3 S3-003 (a2 S2-043), S3-004 (a0 M9.5), S3-008 (a0 P1)
  - b2 S2-002 (a0 M7.1), S2-006 (a2 S2-012), S2-008 (a2 S2-013), S2-013 (a2 S2-022), S2-016 and S2-017 (a0 M5, a2 S2-029, S2-030)
  - b2 S2-018 (a0 M4), S2-019 (a2 S2-036), S2-020 (a0 G1, a2 S2-046), S2-021 (a2 S2-051), S2-022 (a2 S2-053), S2-023 (a1, a2 S2-057), S2-024 (a2 S2-058)
  - b2 S2-025 (a3 S3-005), S2-026 and S2-037 (a0 M8), S2-027 (a3 S3-006), S2-029 (a2 S2-065), S2-032 (a2 S2-071), S2-033 (a2 S2-072), S2-036 (a2 S2-036, b0 M2)
  - b3 S3-001 (a3 S3-001), S3-002 (a0 M9.5), S3-005 (a0 P1), S3-006 (a2 S2-043), S3-007 (a0 M7.3), S3-009 (a3 S3-006), S3-010 (a0 M4), S3-012 (a0 V1)
- **New evidence can reopen a decision.** These findings reversed earlier decisions:
  - a2 S2-031: CURB-04 now keeps 11.32's "usually" in the statement, as task.md asks (a0 had it as "Checked and found correct").
  - a2 S2-043: PROH-07 no longer cites 11.59 and 11.60. Electric vehicle charging spaces are not said to be the zero-emission spaces of 11.47 (a0 had it as correct).
  - a3 S3-005: EMER-01 got an exception for the freeway. Without it, a driver who does not use the flashers on a freeway breaks EMER-01 but not EMER-09 (a0 had it as correct).
  - b0 M1: EMER-08 was split (reversing a2 S2-062). 17.49 lifts the duty to return to the vehicle but not the duty to exit on the right side.
