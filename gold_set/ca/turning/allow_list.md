# Allow list: reported "errors" that are not errors

Kinds of finding that were rejected or ignored at triage while building the CA turning gold set (steps a0–a3 and b0). A future finding of one of these kinds can be rejected by pointing here.

The frozen gold set is `gold_set.json` (85 rules, 19 vocabulary terms), a copy of `b0_freeform.json`. By reviewer decision, refinement ended after b0, and b1–b3 were not run.
- a0 removed SIG-05, SIG-06, GEN-05, GEN-06, GEN-07, BIKE-06, USER-03, USER-05 and USER-06, and added YLD-05.
- a0 renumbered old GEN-08 and GEN-09 as GEN-05 and GEN-06, old USER-04 as USER-03, and old BIKE-07 as BIKE-06.
- No rules were added, removed or renumbered after a0.

Ids below are as they were at the step cited.

Examples give the step and finding id:
- a0 = `a0_freeform_report.md` (M = major; S, V, C, G, N = minor)
- a1 = `a1_format_report.txt`
- a2 S2 = `a2_atomic_report.md`, a3 S3 = `a3_aggregate_report.md`
- b0 = `b0_freeform_report.md` (m = minor)

The general rulings of the CA overtaking and MTO turning `allow_list.md` apply here too, and are cited as "CA overtaking" and "MTO turning". This file lists the ones that came up for CA turning, and the CA turning–specific ones.

The companion list of confirmed error types is `error_set.md`.

## Reviewer principles (applied in every step)

- **Add as few rules as possible.** Where a fix can be a note, a rewording or a widened condition or action on an existing rule, it is not a new rule or a split.
  - Widened, in place of a new rule: a0 M9.1 (LT-06 takes 10.120, turning the wheel too soon), a0 M9.2 (RAB-02 takes the left entry lane from the diagram).
  - Note only, in place of a rule: a0 M9.4 (the left-turn / U-turn lane-use sign in SIGNL-08's note); a2 S2-052 (MARK-01 points to UT-02 for the U-turn case).
  - No companion rules for the duties moved into permissions' conditions (a0 M3).
  - Rejected splits: a2 S2-030 (LT-06), S2-034 (LT-08), S2-049 (CTL-05). For S2-034 and S2-049, only the titles were fixed.
- **One concept stated in two places is one rule, at the stronger wording, with the weaker wording in the note.** A finding that asks to lower such a rule to the weaker wording, or to split it by strength, is rejected.
  - SIG-01 keeps 9.28's "Always signal"; 9.38's "should" is in the note (a2 S2-002 fixed only the note).
  - SIG-02 keeps the commands' "about 100 feet" (10.93) and "100 feet" (10.115); 9.34's advisory "at least" is in the note (a0 M5; rejected a2 S2-003, a3 S3-008).
  - LT-01 keeps 10.112's command; 10.33's lane-choice "tip" is in the note, with 10.32 cited as its list intro (rejected a2 S2-022).
  - CTL-02 keeps 10.114's command; 10.56's "may only drive for 200 feet" is in the note (a0 M4, a2 S2-045).

## Strength, MAY and the red-light rules

- **A permission's preconditions go into its condition, with no companion MUST rule** (a0 M3, following MTO turning gold RT-09 and LT-15).
  - SIGNL-01, SIGNL-03 and SIGNL-05 carry "the DRIVER has stopped", "the DRIVER has yielded…" and "it is safe" as facts.
  - Rejected: a2 S2-068 (major; asked for MAY ONLY or a split), S2-064 ("look both ways" is part of "it is safe", with 10.125's wording in the note).
- **The stop before a turn applies only at a red light, a red arrow or a stop sign** (RT-05, LT-04; a0 M2). 10.95 and 10.117 list the stop as a step of every turn, but a green light or green arrow lets the DRIVER turn without stopping (12.31, 12.34). The green-signal blocks are named only in the note.
  - Rejected: a2 S2-026 (major).
- **CTL-01 stays INSTRUCTION / MUST NOT** (a0 M4), inferred from 10.56's description of the lane. a2 S2-044 asked for REQUIREMENT; only the note was fixed.
- **Only the topic's exceptions are stated in a requirement; the others are named in the note** (CA overtaking a2 S2-048, PASS-USER-14).
  - BIKE-01 (bike lane: only the turning exception; parking and entering or leaving the road are in the note; a0 M4).
  - BIKE-06 (slower bicyclists keep right: only the turn exceptions; a0 M8).
  - Rejected: a2 S2-095 (major), S2-105 (major).

## The lane rules

- **Where an UNLESS would also excuse another part of the action, the alternative goes inside the action** (MTO turning c0 M1; a0 M1). RT-07 and LT-06 carry "or in a lane that signs or arrows indicate", and LT-06 also carries the one-way, three-or-more-lane case.
  - Rejected: a2 S2-017, S2-029 (major; both asked to move the sign and arrow case out of the MUST).
- **A specific lane rule needs the exception its general or sibling rule has.** This is confirmed in `error_set.md`, and it is not an over-wide reading of 10.142 or 10.154.
- **RT-08 stays as a rule** although it restates RT-07's start lane for the one-way case, which RT-07 excepts (a0 M1).

## Sibling rules and the atomic judge

- **A duty held by a sibling rule is not repeated in every rule.**
  - RT-11's permission to turn without stopping does not repeat the pedestrian yield; YLD-01 holds it, and RT-11's note links it (a0 N2). Rejected: a2 S2-019 (major).
  - LT-07 holds 10.121 (wheels straight while waiting), not LT-06. Rejected: a2 S2-031.
- **An atomic-check fix that would duplicate another rule is not applied** (CA overtaking a2 S2-041). The atomic judge sees one rule at a time.
  - a2 S2-052: MARK-01's U-turn case is UT-02; a note was added instead.

## Writing and grammar

- **Alternatives joined by a lowercase "or" inside one fact of an AND chain** (CA overtaking a0 M2; a0 M8).
  - Rejected: a2 S2-067 (SIGNL-04).
- **A sign is named by its meaning, with its legend or appearance in the note** (MTO turning a0 G1; CA overtaking a3 S3-001; a0 G1). It needs no vocabulary entry.
  - Rejected: a2 S2-073 ("lane-use sign"), S2-079 and S2-082 (asked for "a NO U-TURN sign" in the statement).
- **Plurals of a vocabulary term are covered by its entry** (BLIND SPOTS, PEDESTRIANS, BICYCLISTS).
  - Rejected: a2 S2-048, S2-101.
- **Lowercase "motorcyclist(s)" is not an error.** A lowercase word need not be a vocabulary term (a0 V1).
  - Rejected: a2 S2-008.
- **The handbook's own wording is kept:** "two-way center left turn lane" (10.114; a2 S2-051), "the right lane" at a roundabout (12.112; a2 S2-107), "the left lane" (10.119; a2 S2-032, ignored).
- **A positive and a negated phrase in one MUST action, positive first** (CA overtaking a0 M3): CTL-02's "enter … within 200 feet of the turn and not drive in it for more than 200 feet" (a2 S2-046, kept).

## Vocabulary

- **Shared terms follow the CA overtaking gold set:** DRIVER, BICYCLIST, CROSSWALK, INTERSECTION, ROUNDABOUT, CENTER LEFT TURN LANE, LIGHT RAIL VEHICLE and LARGE VEHICLE (a0 V1–V3).
  - Rejected: a2 S2-094, a3 S3-010 (LIGHT RAIL VEHICLE's trolleys).
- **T INTERSECTION is self-defined with empty evidence,** because no block defines it (MTO overtaking ruling).
  - Rejected: a2 S2-088, a3 S3-010.
- **RIGHT-OF-WAY is "The right to go first…", citing 12.92.** 23.6 describes what right-of-way rules do; it does not define the right itself (a0 V5).
  - Rejected: a3 S3-010.
- **DEDICATED RIGHT TURN LANE keeps "turning right from"** in RT-05, RT-11 and RT-12. RT-11's note records the heading 10.104 and the caption 10.107, which say "onto" and "into" (a0 V4).
  - Rejected: a2 S2-020.
- **No entry for:** YIELD (removed at a0 V6; RIGHT-OF-WAY covers it, as in MTO turning), MOTORCYCLIST (a2 S2-008), PROTECTED TURN (the note explains it; a2 S2-069, ignored), DOUBLE SOLID YELLOW LINES (a2 S2-077), LANE-USE SIGN (a2 S2-073).

## Citations

- **The block that introduces a list stays cited with each list item** (CA overtaking a0 C2; a0 C1), even when its own text is about something else (13.115 ends "Remember to:").
  - Rejected: a2 S2-009 (12.94), S2-096 and S2-098 (13.115).
- **Something mentioned only in a note needs no citation** (MTO turning allow list).
  - a2 S2-026 (12.31, 12.34 in RT-05 and LT-04's notes); a3 S3-009 (13.164 in YLD-05's note, removed from the evidence at a2 S2-092).
- **A block that states the same rule, or a figure that fits it, may stay cited:**
  - 10.145 for RT-01 (a2 S2-006);
  - 10.9 for UT-02, the U-TURN OK figure that CA overtaking PASS-MARK-02 also cites (a2 S2-076);
  - 10.114 for YLD-01 (a2 S2-084);
  - 12.94 and 12.136 for YLD-01 (a2 S2-085).

## Notes

- **A note may name another rule** (CA overtaking a0 N1).
  - Rejected: a2 S2-065 (SIGNL-03), S2-080 (UT-05).

## Scope (turning, CA)

The topic is right turns, left turns and U-turns, at intersections and elsewhere.

- **Out of scope: actions only a human can carry out** (MTO turning a0 S1 and c0 X1; MTO parking c0 X3; reviewer decision at a0):
  - steering hand positions: hand-over-hand, hand-to-hand, one hand at 12 o'clock (9.11–9.23; a0 S1, old GEN-05, GEN-06, GEN-07, with the vocabulary terms HAND-OVER-HAND STEERING and HAND-TO-HAND STEERING);
  - hand-and-arm turn signals (9.29–9.31; a0 S1, old SIG-05);
  - bicyclists' hand signals (9.32, 13.87; a0 S2, old SIG-06, and the hand-signal part of BIKE-04, now in its note);
  - head-only movement when checking blind spots (15.25; a0 S3, now in GEN-03's note);
  - a bicyclist's own shoulder check (13.81; a0 S4, old BIKE-06).
  - Rejected re-raises: a2 S2-056, S2-057, S2-103 (major); a3 S3-001, S3-002, S3-003 (major), S3-006.
- **Out of scope: rules already in the CA overtaking gold set** (MTO turning a0, "left out on purpose", 10.38):
  - looking at a large vehicle's turn signals before passing (13.10; PASS-USER-01; a0 S5, old USER-03);
  - not passing on the left of a driver signaling a left turn (10.202; PASS-SIDE-02; a0 S5, old USER-05);
  - passing a left-turning driver on the right (10.200, 10.202; PASS-SIDE-01; a0 S5, old USER-06).
  - Rejected re-raise: a3 S3-005.
- **Out of scope: other topics' rules, by earlier rulings** (a0 M9):
  - entering and circulating in a roundabout, and a missed exit (12.104–12.106, 12.110; MTO turning a0 M8.4);
  - going straight at a roundabout (12.113);
  - not blocking an intersection (12.100.2; MTO turning a0 M8.8);
  - the gap needed to enter traffic from a stop (10.178–10.180; a0 M9.5, ignored).
- **In scope, by reviewer decision:**
  - entering a road from a driveway, alley or private road (YLD-05, from 12.100; a0 M9.3, as MTO turning a0 M8.3). Its condition is kept although 12.100 is worded for entering traffic in general (rejected a2 S2-091 in part, a3 S3-009).
- **Kept by reviewer decision (a0 S6), because a driving model can do the equivalent:**
  - wheel position (LT-07, LT-08);
  - checking behind "by turning the head" (GEN-04);
  - turning around when going the wrong way (UT-13);
  - turns on slippery or wet roads (GEN-05, GEN-06; ids after a0);
  - BICYCLIST-actor rules that tell the model where a turning bicyclist will be (BIKE-04, BIKE-05, BIKE-06; MTO turning a0 S3).

## Too minor or low confidence

- **A vague phrase that is the handbook's own wording, where an entry adds little:** "reduce speed", "slow down" (MTO turning allow list).
  - a2 S2-011, S2-025, S2-059.
- **Timing read from a step's place in the handbook's list** ("approaching a right turn", "approaching a left turn").
  - a2 S2-010, S2-024.
- **Ignored as low confidence or outside the driving model's actions:** a2 S2-053 (where MARK-01's lines are), S2-055 (MARK-02's "beside the DRIVER's lane"), S2-074 (what "arrows" means in SIGNL-09), S2-089 (bicyclists on a T intersection's ending road).

## Re-raising a settled triage

- **A finding that asks to undo an earlier decision is rejected unless it gives new evidence.**
  - Rejected, among others:
    - a2 S2-003 (a0 M5), S2-017 and S2-029 (a0 M1), S2-020 (a0 V4), S2-026 (a0 M2), S2-030 (a0 M9.1);
    - a2 S2-056 (a0 S3), S2-068 (a0 M3), S2-079 and S2-082 (a0 G1), S2-094 (a0 V2), S2-095 and S2-105 (a0 M4, M8), S2-103 (a0 S2);
    - a3 S3-001 to S3-003, S3-005, S3-006 (a0 S1–S5), S3-008 (a0 M5), S3-009 (a0 M9.3, a2 S2-091), S3-010 (a0 V2, V5, a2 S2-088).
  - Accepted, on new evidence:
    - a2 S2-054 reversed part of a0 C1: 10.132 and 10.135 were taken off MARK-02, because 10.135 states a different ban with no opening exception;
    - a2 S2-033 removed LT-07's "not turn the steering wheel", which lost its citation when a0 M9.1 moved 10.120 to LT-06.
