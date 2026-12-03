# Allow list: reported "errors" that are not errors

Kinds of finding that were rejected or ignored at triage while building the turning gold set (steps a0–a3, b0–b3 and the final check c0). A future finding of one of these kinds can be rejected by pointing here.

The frozen gold set is `gold_set.json` (98 rules, 15 vocabulary terms), a copy of `c0_freeform.json`.
- a0 removed GEN-08 to GEN-12 and GEN-23, and merged SIGN-05 into SIGN-04. It renumbered GEN.
- b3 merged LTL-05 into LTL-06, which became LTL-05.
- c0 removed GEN-03 and renumbered GEN again (old GEN-04 to GEN-27 are now GEN-03 to GEN-26).

Ids below are as they were at the step cited.

Examples give the step and finding id: a0 = `a0_freeform_report.md` (M = major; V, C, G, S, N, D = minor), a1 = `a1_format_report.txt`, S2 = `a2_atomic_report.md`, S3 = `a3_aggregate_report.md`. The b steps (b0 … b3) and c0 use the same naming.

The general rulings of the overtaking and parking `allow_list.md` apply here too and are cited as "overtaking" and "parking". This file lists the ones that came up for turning, and the turning-specific ones.

The companion list of confirmed error types is `error_set.md`.

## Reviewer principles (set at a0 triage, applied in every later step)

- **Add as few rules as possible.** Where a fix can be a note, a rewording, or a widened condition on an existing rule, it is not a new rule or a split. A finding whose only fix is a new rule or a split is rejected or turned into a note. A new rule is added only where the behaviour would otherwise be lost, such as the companion rule for an action that sat inside an UNLESS (a0 M2).
  - Note only, in place of a proposed rule: a0 M5 (GEN-06's "the sharper the turn, the slower"), M8.5 (14.48, gentle turns on slippery roads), M8.6 (9.62, large vehicles at roundabouts), M8.7 (29.34, moving forward when traffic allows).
  - Rejected splits: a2 S2-043 (GEN-24 light traffic), S2-123, S2-124 (RBT-03, RBT-04), S2-137 (UT-09 curb/no curb), S2-147 (TOW-01); b2 S2-020, S2-023 (RT-02), S2-070, S2-072, S2-078 (UT-07). a0 G6 kept TOW-01 as one rule.
  - Rejected merge: UT-06 and UT-07 stay two rules (a note links them), so ids stay stable (a2 S2-133, b2 S2-077).
- **One concept stated in two places is one rule, at the stronger wording, with the weaker wording in the note.** A finding that asks to split such a rule by strength, or to lower it to the weaker wording, is rejected (parking allow list, "Strength").
  - SIGN-04 keeps 18.34's "must"; 21.14's "may move only" is in the note (a0 M4; b2 S2-116 fixed only the note's wording).
  - RT-04 keeps the plain command of 6.35 and 9.10; 7.20's "should" (bike lane, sidewalk, trail) is in the note (a2 S2-051; b2 S2-025 rejected).
  - The intersection-turn approach (29.22–29.28) and the three-point-turn approach (29.266–29.270) state the same steps, so GEN-08, GEN-09, GEN-10 and GEN-26 (ids at b3) each cover both (a0 M8.1).

## The merged approach rules

- **One rule for the intersection-turn and three-point-turn approaches.** Findings that ask to split them, or that point out the small wording differences, are rejected; the notes record where 29.266–29.270 differ.
  - a2 S2-010 (major), S2-012, S2-013, S2-015, S2-046; b2 S2-005 (major), S2-008, S2-009.
- **GEN-23 and GEN-24 (ids at b3) cover resuming speed after a three-point turn** (29.284, 29.286), and their notes say so.
  - a2 S2-040 (major), S2-041; b2 S2-021.

## Strength

- **"Try to …" and "try not to …" are plain commands** (parking a2 S2-101).
  - a0 N2 (GEN-07's note); b2 S2-004.
- **"Take extra care" is a plain command** ("take"), not the table's "be careful".
  - b2 S2-030 (RT-08).
- **GEN-19 (id at b3) stays INSTRUCTION.** It was inferred from 29.44's grading statement and sits among that block's plain commands, and its note says it is inferred.
  - a0 S5 (kept), a2 S2-030 (major), b2 S2-017 (major), S2-018.
- **UT-04 is REQUIREMENT** from 9.81's "you must be able to see well in both directions". The note says the 150-metre threshold comes from the "Never…" sentence.
  - a2 S2-132 (note fixed), b2 S2-075.

## MAY and MAY ONLY

- **No MAY ONLY where the condition includes the situation itself.** Under task.md's definition ("allowed when the condition holds, and not otherwise"), MAY ONLY on "facing a red light" or "the light is green after the arrow" forbids the turn in every other situation. RT-09, LT-15 and SIG-07 therefore use MAY. The "only after the stop" restriction is required by the companion rules RT-10 and LT-16, and SIG-07's "only when the way is clear" by LT-03 and SIG-02. A finding asking for MAY ONLY back is rejected.
  - Settled at a2 S2-061, S2-082, S2-103 (reversing a0 G7) and b0 M1.
  - Rejected: b2 S2-032 (major), S2-049, S2-061 (major).
- **LT-15 has no sign exception.** 19.11 states it only in the right-turn sentence, and a sign overrides the permission anyway.
  - a2 S2-084 (ignored), b2 S2-048 (major).
- **RT-10 has no sign exception.** SIGN-03 covers the sign.
  - b2 S2-035.

## Writing and grammar

- **A positive and a negated phrase in one MUST action, positive first** (overtaking a0 M3; parking allow list).
  - a2 S2-020 (GEN-12), S2-065 (RT-13), S2-087 (LT-17), S2-143 (UT-11); b2 S2-052.
- **Alternatives joined by a lowercase "or" inside one fact** (overtaking a0 G1).
  - a2 S2-019; b2 S2-006, S2-010, S2-037.
- **Two cases as alternatives inside one action** (RT-02's lane or road edge, UT-09's curb or no curb, RBT-04's left or right lane, UT-07's steps in 9.82's order). They are not split (see "Add as few rules as possible").
  - a2 S2-124, S2-137; b2 S2-023, S2-072, S2-078.
- **"When possible" for the handbook's "when you can"** is an accepted close paraphrase (overtaking a0 G5).
  - a2 S2-079.
- **The verb "pass" stays lowercase** (overtaking allow list).
  - b2 S2-045.
- **Plurals of a vocabulary term are covered by its entry** (PEDESTRIANS, CYCLISTS; stage 1 accepts them).
  - a2 S2-096, b2 S2-036.
- **A note may use a defined term in capitals**, such as THREE-POINT TURN, even if the rule's statement does not use it. The atomic judge sees only the entries a statement uses.
  - a2 S2-042, S2-044; b2 S2-021.

## Vocabulary

- **Shared terms follow the overtaking and parking gold sets.** These are DRIVER ("A person driving a motor vehicle on the road."), CYCLIST, BLIND SPOT, TWO-WAY LEFT-TURN LANE, LARGE VEHICLE and EMERGENCY VEHICLE. They are not widened to cover cyclists as drivers, or narrowed to turning drivers. Rules about cyclists use CYCLIST.
  - a0 M1, V1–V3; b3 S3-011.
- **A sign may be named by its meaning, with its appearance in the note.** It needs no vocabulary entry (overtaking S2-036; parking allow list).
  - a2 S2-094, S2-110, S2-113, S2-114.
- **No entry for everyday handbook words or lane names:** YIELD (RIGHT-OF-WAY covers it), ROUNDABOUT, CURB LANE, PASS.
  - a2 S2-086, S2-122; b2 S2-045, S2-046.
- **PEDESTRIAN's definition** has a self-made core plus 6.17's wheelchair and scooter inclusion, and is left as is.
  - b2 S2-058 (ignored).

## Citations

- **The block that introduces a list stays cited with each list item.** This includes the heading 16.31 for 16.41, as overtaking PASS-PROC-01 cites it (overtaking a0 C1).
  - a0 C1; a2 S2-028, b2 S2-014.
- **Road-test blocks (29.x) are cited as the source without a note saying they come from the road test.** The citation shows where the rule comes from (parking allow list).
  - a2 S2-017, S2-022, S2-033, S2-039, S2-081, S2-136, S2-142, S2-144, S2-146; b2 S2-019, S2-038, S2-047.
- **A diagram named only in the note needs no caption citation** (overtaking a0 C2).
  - a2 S2-055, S2-060, S2-120, S2-138; b2 S2-022, S2-029, S2-031, S2-033, S2-067, S2-080.
- **Something mentioned only in a note needs no citation** (overtaking a0 C2).
  - a2 S2-064 (RT-13's note on 9.62), a3 S3-005 (GEN-21's note on 14.48), a2 S2-129 and b2 S2-074 (UT-02's sample-test note, a0 C3).
- **A caption that is only a label, cited next to its figure, is harmless.**
  - a0 C4, a2 S2-004, S2-090, b2 S2-054.
- **A section intro or a diagram that fits the rule may stay cited:** 19.14 for SIG-03, 29.18 for SIGN-04, 9.42 for RBT-02, 18.37 for LTL-02, and 7.19 for LT-03 (it shows the left-turn case).
  - a2 S2-072, S2-098, S2-118; b2 S2-042, S2-055, S2-060, S2-065, S2-068.

## Penalties

- **A penalty from a table entry that names the rule's offence stands**: "Prohibited turns", "Improper right turn", "Improper left turn", "Failing to signal", "Failing to yield the right-of-way". A finding that calls it inferred is rejected (parking a0 M10.5, 22.99).
  - a0 M3; a3 S3-008, b0 m2.
  - Rejected: a2 S2-067, S2-115, S2-130; b2 S2-028, S2-059.
- **No penalty from the general "Failing to obey signs" entry** (overtaking a0 C6).
  - a3 S3-008 (the SIGN-04 part).

## Conditions, notes and sibling rules

- **A rule whose scope is completed by sibling rules** (overtaking b2 S2-010):
  - signalling is GEN-02, not part of LT-02;
  - whom to yield to is LT-03 and RT-06, not GEN-04;
  - the three-point-turn start is UT-09, not UT-10.
  - a2 S2-007, S2-069, S2-139; b2 S2-039, S2-079.
- **The note need not list other rules from the same block** (overtaking S2-002).
  - a2 S2-021, b2 S2-011.
- **A note that already says what the finding asks for.**
  - a2 S2-037.
- **A note may name another rule** (parking allow list).
  - b2 S2-109.
- **Every sign rule applies where the sign is posted;** this is not spelled out in each rule.
  - a2 S2-111, b2 S2-063.

## Scope (turning)

The topic is right turns, left turns and U-turns, at intersections and elsewhere.

- **Out of scope: human body techniques** that a driving model cannot carry out (parking c0 X3; reviewer decision at a0 S1 and c0 X1):
  - hand-over-hand steering, and no one-finger or flat-palm steering (9.5; a0 S1, old GEN-08, GEN-09);
  - relaxing the grip and letting the wheel slip (9.5; a0 S1, old GEN-10);
  - both hands on the wheel (29.46; a0 S1, old GEN-11);
  - no manual gear shifting during the turn, and no coasting on the clutch (29.48, 29.28; a0 S1, old GEN-12 and GEN-15's clutch step, now in GEN-10's note at b3);
  - hand and arm signals when the turn signals don't work (5.10; c0 X1, old GEN-03).
  - Rejected re-raises: a3 S3-001, S3-002, S3-003; b3 S3-001, S3-002, S3-003 (all major).
- **Out of scope: eye contact** when the right-of-way is in doubt (29.44). A driving model cannot make eye contact.
  - a0 S2 (old GEN-23 removed); b3 S3-005.
- **Out of scope: other topics' rules.**
  - The turning exception to the blocked-intersection rule (7.8; a0 M8.8, a3 S3-004, b3 S3-006).
  - Recognising cyclists' right-turn hand signals (5.10, 6.41; a0 M8.9).
  - Passing a left-turning vehicle on the shoulder (10.38, overtaking).
  - Pulling over for an emergency vehicle in a roundabout (9.64, parking).
  - Pedestrians not crossing on a left-turn arrow (19.27, 20.6).
  - Entering and circulating in a roundabout (9.47–9.51; a0 M8.4).
- **In scope, by reviewer decision:**
  - entering a road from a driveway (a0 M8.3);
  - roundabout lane choice and exits (a0 M8.4, a3 S3-006);
  - the three-point-turn approach (a0 M8.1);
  - not moving up beside a turning large vehicle (RT-13, LT-17), although overtaking ruled it out of its own scope (overtaking S3-004).
- **Kept by reviewer decision:**
  - LT-18, with a CYCLIST as actor (a0 S3);
  - general intersection rules stated in the road-test turn task, such as where to stop and the following distance (a0 S4);
  - GEN-19, inferred from a grading statement (a0 S5).
- **Screened and kept at c0, because a driving model can do the equivalent:**
  - mirror, shoulder and blind-spot checks (GEN-01, GEN-08, LT-02, RT-04, UT-06, UT-12, TOW-01);
  - wheel position and steering (LT-05, RT-11, RT-12, UT-07, UT-10);
  - gear selection in the three-point turn (UT-10).

## Too minor to act on

- **A vague phrase or condition that is the handbook's own wording, where an entry adds little:** "slow down", "bicycles are oncoming", "corresponds to the lane turned from", "has moved right" (kept as in the overtaking gold PASS-USER-06), "approaching traffic".
  - a2 S2-008, S2-038, S2-073, S2-078; b2 S2-043, S2-044.
- **A number range is not vague** (task.md: "Numbers the handbook gives … are not vague").
  - a2 S2-016.
- **Wording kept from the caption or handbook:** "above the road or on the ground" (18.37-c), "turn right" at a roundabout (9.43).
  - b2 S2-057, S2-069.
- **Ignored at c0 by reviewer decision:**
  - LTL-05's title still names the sign after the b3 merge (c0 m1);
  - GEN-17's "WHEN just before…" (c0 m2).

## Re-raising a settled triage

- **A finding that asks to undo an earlier decision is rejected unless it gives new evidence.**
  - Rejected, among others: a2 S2-004 (a0 C4), S2-028 (a0 C1), S2-064 (a0 M8.6), S2-067 (a0 M3); a3 S3-001 to S3-005 (a0 S1, M8.5); b2 S2-005, S2-017, S2-025, S2-032, S2-048, S2-061 (round a decisions); b3 S3-001 to S3-006, S3-011.
  - Accepted, on new evidence:
    - a2 S2-061, S2-082, S2-103 reversed a0 G7 (task.md's definition of MAY ONLY);
    - a2 S2-002 reversed a0 G3's "other road users" (DRIVER now covers any driver, a0 M1);
    - b3 S3-010 reversed a2 S2-097 (9.3 does say which lane is proper for a turn).
