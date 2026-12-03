# Freeform error check (final): `gold_set/mto/turning/b3_aggregate.json`

Source: `corpus/mto` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: turning

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…".

**What was checked**

- The 16 rules whose statements changed in round b (b0, b2, b3) were read against their cited blocks, and against every rule they interact with:
  - GEN-08, GEN-15, GEN-16, GEN-17;
  - RT-02, RT-04, RT-07, RT-10;
  - LT-02, LT-04, LT-16;
  - LTL-04, LTL-05;
  - USER-01, UT-05, UT-08.
- The whole set of 99 rules was read again for conflicts, duplicates and anything still major. Round b's merge (LTL-05 into LTL-06, b3 S3-009) and its new exceptions (RT-02, RT-07, LT-02) were checked in particular.
- Every rule was screened for the human-only test that the reviewer applied to parking at c0 and to turning at a0 S1. A rule is out of scope when its trigger affects only a human driver, or its action is a human body technique.
- The new LTL-05 was compared with the overtaking gold set's PASS-LOC-05 (the plan's consistency check).
- Past triages were applied: this scope's a0–b3 reports, the overtaking and parking `allow_list.md` and `error_set.md`, and the reviewer's principles (add as few rules as possible; one concept stated in two places is one rule, at the stronger wording).
- The stage-1 format check passes on the input.

**Result:** 99 rules and 15 vocabulary terms. **1 major finding**, introduced by a round b fix and local to one rule. Also 1 scope finding and 2 minor findings.

**Triage:** every finding was triaged. Fixes were applied to `c0_freeform.json`, which started as an exact copy of `b3_aggregate.json`, and `gold_set.json` was frozen as an exact copy of it.
- **M1 fixed. X1 removed.** m1 and m2 were ignored.
- GEN-03 was removed, so the GEN group was renumbered: old GEN-04 to GEN-27 are now GEN-03 to GEN-26. The notes that named GEN rules were updated: GEN-08 and GEN-25 (old GEN-09 and GEN-26) now name each other, and RT-07 and RT-14 name GEN-21 (old GEN-22).
- The gold set has 98 rules and 15 vocabulary terms. The stage-1 format check passes with no errors, and every rule id named in a note exists.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, contradicts another rule, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term, title or note issues.

---

## Major

### M1. The new UNLESS on LT-02 also excuses the traffic checks (TURN-LT-02)
b3 S3-008 gave LT-02 RT-01's and LT-01's exception, so the rule now reads:
> WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS, UNLESS signs or pavement markings indicate otherwise.

The UNLESS covers the whole action. Where signs or markings send left turns from another lane, the rule no longer requires looking around or checking the blind spots. The handbook makes no such exception. The signs change only *which lane* to use:
- `9.15`: "To make a left turn, signal well before the turn and move into the far left lane when the way is clear. Look ahead, behind, left, right and left again and check your blind spots."
- `9.14`: "Unless signs or pavement markings tell you not to, always begin and end a left turn in the far left lane in your direction."

This is the kind of error that parking a0 M5 found in PAR-05, where an UNLESS on a combined rule would have excused its mirror and blind-spot checks. RT-02 is not affected, because its action is only the lane position.
- Fix, without a new rule: move the exception into the lane part of the action, and drop the UNLESS: "WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS." The evidence (`9.15`, `9.3`, `29.24`, `9.14`) and the vague term "the way is clear" stay.
- **Triage: fixed as proposed.** LT-02 now reads "WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS." It has no UNLESS.

---

## Scope: rules out of scope

### X1. Hand and arm signals (TURN-GEN-03)
> WHEN intending to turn AND the turn signals are not working, the DRIVER MUST use hand and arm signals: for a left turn the left arm extended straight out, for a right turn the left arm extended out and bent up at a right angle.

The action is a human body technique: extending the left arm in set positions. A driving model cannot carry it out. This is the test the reviewer applied at a0 S1 (hand-over-hand steering, both hands on the wheel) and at parking c0 X3 (the Dutch reach). Earlier checks did not raise it.
- `5.10`: "If your turn signals and brake lights are not working, use hand and arm signals."
- Fix: remove GEN-03. No other rule or note names it. The GEN group would be renumbered (GEN-04 to GEN-27 become GEN-03 to GEN-26), and the notes that name GEN-09, GEN-22 and GEN-26 would be updated to the new ids.
- **Triage: removed, as proposed** (reviewer decision; a0 S1, parking c0 X3). The GEN group was renumbered (see the top).

### Screened and kept
These involve the driver's body or a manual step, but a driving model can do the equivalent, so they stay (as parking c0 "Screened and kept"):
- **Mirror, shoulder and blind-spot checks:** GEN-01, GEN-08, LT-02, RT-04, UT-06, UT-12, TOW-01. These are perception actions.
- **Wheel position and steering:** LT-05 (wheels not turned left while waiting), RT-11 (wheels straight), RT-12 (angle along the curb), UT-07, UT-10. These are vehicle control.
- **Gear selection in the three-point turn** (UT-10: "shift into reverse", "shift to forward gear"). This is vehicle control, not manual-transmission technique.
- **LT-18** has a cyclist as its actor. It was kept at a0 S3.

---

## Minor

### m1. LTL-05's title still names the sign after the b3 merge (TURN-LTL-05)
The merged rule's title is old LTL-06's "Two-way left-turn lane sign". The statement now covers any road with a TWO-WAY LEFT-TURN LANE, and its main source is 9.36. The parking error set lists "a title that does not match the statement" (a2 S2-040).
- Fix: title "Two-way left-turn lane: left turns only".
- **Triage: ignored** (reviewer decision: minor findings not acted on).

### m2. GEN-17's condition starts "WHEN just before" (TURN-GEN-17)
"WHEN just before entering an intersection to turn…" has the same awkward form that a0 G4 fixed in UT-02 ("WHEN before making a U-TURN"). But "just before" is listed as a vague term (a2 S2-027), and rewording it would mean changing that entry too.
- **Triage: ignored.**

---

## Checked and found correct
- **The LTL merge (b3 S3-009):** LTL-05 covers what PASS-LOC-05 in the overtaking gold set says ("MUST NOT use the TWO-WAY LEFT-TURN LANE for passing"), at the same strength (REQUIREMENT), and more broadly. Both cite 9.36. The two gold sets are consistent here.
- **The RT-07 exception:**
  - With "signs or pavement markings indicate otherwise", RT-07, GEN-22 and RT-14 agree: a right turn from a sign-designated lane ends in the corresponding lane, and a blocked right lane sends the driver to the next available lane.
  - RT-07's action is only the lane, so its UNLESS excuses nothing else (unlike M1).
- **The turns on a red light:** RT-09 and LT-15 grant the turns (MAY), and RT-10 and LT-16 require the stop, the wait and the yield. Their notes point to each other, and no "then" ordering is left.
- **Notes:** every rule id named in a note exists, no note names the removed LTL-05 or the renumbered LTL-06, every vocabulary term is used, and no condition mixes AND and OR.
- **Stopping condition (plan §A4):**
  - Round b fixed 1 major error in b0, none in b1, 1 in b2 and none in b3.
  - This final check finds 1, caused by a round b fix, with a one-rule local fix and no new rules or vocabulary changes.
  - If M1 is fixed (and X1 decided), the result can be written as `c0_freeform.json` and frozen as `gold_set.json`, as the Texas overtaking gold set was frozen from its `c0_freeform.json`.
