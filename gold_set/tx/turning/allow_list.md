# Allow list: reported "errors" that are not errors

Kinds of finding that were rejected or ignored at triage while building the turning gold set (steps
a0–a3 and b0–b3). A future finding of one of these kinds can be rejected by pointing here. Examples
give the step and finding id: a0 = `a0_freeform_report.md` (M = major; V, C, G, P, S, N = minor), a1 =
`a1_format_report.txt`, S2 = `a2_atomic_report.md`, S3 = `a3_aggregate_report.md`; b0 =
`b0_freeform_report.md` (m = minor), b2 S2 = `b2_atomic_report.md`, b3 S3 = `b3_aggregate_report.md`.
Rule ids are as they were at that step, without the TURN- prefix. Until c0, no rule was renumbered: new
rules were added at the end of their groups. c0 X = the human-only scope check in
`c0_freeform_report.md`, run after the freeze (2026-12-05). It removed PROC-11, IND-02, IND-04, IND-05,
IND-09 and IND-10, and renumbered IND-03 → IND-02, IND-06 → IND-03, IND-07 → IND-04 and IND-08 →
IND-05. Examples from earlier steps keep the old ids.

The companion list of confirmed error types is `error_set.md`.

## Writing and grammar

- **A positive and a negated phrase joined in one MUST action**, written positive first and negated
  last ("MUST continue straight ahead, and not make the turn"), in place of a second modal or
  separate MUST and MUST NOT rules. The "not" then clearly covers only the last phrase.
  - a0 M1 (PROC-05); S2-033 (PROC-01 written this way); S2-042 (IND-05, both phrases about holding a
    hand signal for the same turn).
  - b2 S2-023 (PROC-01), b2 S2-031 (IND-05).
- **Two duties for the same situation, at the same strength, kept in one rule.**
  - S2-027: SIGN-10's "turn left or right and be prepared to YIELD …"; the warning-sign violation
    (6.266) makes both requirements (a0 P1).
  - b2 S2-017 (SIGN-10).
- **A referent that is clear from the rule.**
  - S2-022: SIGN-07's "the double white lines" are the ones the sign or marking shows.
  - S2-045: IND-08's "the turn signal" is the one for the right turn the action names.
  - b2 S2-012 (SIGN-07).
- **A sign description set off with commas inside a condition** (a0 G3). The statement is built from
  its fields, which show where the condition ends.
  - b2 S2-011 (SIGN-05).

## Vague terms

- **A measure the handbook gives, with its unit**, is not vague (task.md).
  - S2-036: PROC-05's "one-half block". b2 S2-025 (the same).
- **A fact about the place is not a judgement left to the driver.**
  - S2-002: SIG-01's "UNLESS turning is prohibited by law".
  - b2 S2-008: SIG-10's "a green signal for the left turn" (which signal the intersection shows).
  - b2 S2-047: COND-01's "in winter", 10.77's own scope; a season.
- **A sibling rule's number named in a vague-term explanation** needs no citation.
  - S2-041: IND-03's "in plenty of time", explained against IND-01's 100-foot minimum. b2 S2-030 (the
    same).

## Citations

- **Something mentioned only in a note needs no citation.**
  - S2-031: SIGN-12's note names 6.90, which SIGN-10 cites. b2 S2-020 (the same).
  - b2 S2-003: SIG-03's note gives the Table 14 fine (S2-004).
- **The lead-in to a list stays cited with each list item**, even though it does not state the rule
  (X2).
  - b2 S2-028, S2-032 (7.57 on IND-01 and IND-05); b2 S2-041, S2-042 (10.186 on USER-04 and USER-05,
    added in b0 m1).
- **Sign-table rows are cited without their table captions** (6.116, 6.62); the captions only name the
  table. 5.2 is cited with Table 14's rows because it ties row 5.5 to failure to yield (S2-050).
  - b0 (checked and not raised).
- **A rule resting on a regulatory sign cites 6.115 and names the sign as regulatory**, as in the Texas
  overtaking gold set; it does not cite the sign-shape table. 6.52 itself says vertical rectangles are
  only "Generally for regulatory signs".
  - b2 S2-007 (SIG-10), b2 S2-014 (SIGN-08).
- **A sign image cited with its table row** identifies the sign or lane the condition names.
  - b2 S2-015: SIGN-09's 6.149-f1 (S2-026).
- **A block that gives the reason the note states may stay cited.**
  - b2 S2-039: USER-01's 10.143, the left-turn crash behind 10.156's "particularly when making left
    turns".

## Penalties

- **The penalty is a few words** (task.md); the offence class is not added.
  - S2-028: SIGN-10's "A fine of $1 to $200, doubled in a work zone with workers present."
  - b2 S2-018 (the same; the wording matches the Texas overtaking gold set's SIGN-02).
- **Table 14 is not put back on a rule that also covers yielding to pedestrians.**
  - S3-008 (S2-004): SIG-03. b3 S3-008 (the same).

## Strength

- **A requirement resting on a regulatory sign's legend, next to advice the sign does not show.**
  The CENTER LANE ONLY sign shows that the lane is only for left turns, so SIGN-08 (no passing or
  through traffic) is a REQUIREMENT (6.115); where to enter the lane is not on the sign, so SIGN-09
  keeps the text's "should". Low confidence: the handbook does not say that pavement markings alone
  must be obeyed. The Texas overtaking gold set records the same blocks as a REQUIREMENT (LOC-05).
  - S2-024 (SIGN-08), S3-007 (SIGN-08 vs SIGN-09; SIGN-09's note now explains the difference).
  - b2 S2-013, b3 S3-005 (raised again, with no new evidence).
- **A permission whose condition is yielding stays a permission.** 6.21 says the driver "can
  proceed … after yielding"; a MUST-yield rule would raise its strength.
  - a0 M3; S3-008; b3 S3-001 (SIG-07).
- **The stronger wording is cited on the general rule**, even where signal-specific rules cite the
  same blocks.
  - b3 S3-007: LT-04 cites 6.24 and 6.16 for "must yield" (a0 M4, a0 C3); SIG-05 and SIG-06 name the
    signal.

## Vocabulary

- **"turn" needs no vocabulary entry**, and U-TURN keeps its self-made definition: the glossary
  defines "turn" (16.164) but not a U-turn, and "turnabout" (16.165) is a different manoeuvre.
  - a0 V3; S3-009.
- **"center lane" keeps the handbook's words**, with a vague-term explanation naming both readings.
  - a0 (vague terms); S3-006.
- **A word the cited blocks use needs no vocabulary entry or qualifier.**
  - b2 S2-033: IND-08's "roundabout" (10.92, 10.94, 10.96); the handbook covers only modern
    roundabouts.
- **A vocabulary entry cites only a block that defines the term** (a0 V2, X1).
  - b2 S2-037: ONCOMING TRAFFIC keeps empty evidence; 6.24, 6.16 and 5.18 state rules that use or
    describe it.
- **Timing that a vocabulary term already sets is not added.**
  - b2 S2-036: YIELD means letting the other traffic proceed first, so LT-04 needs no "before
    turning"; 5.18 and 7.75 do not say it.

## Conditions and actor

- **A situation that a sibling rule covers.** The atomic check reads one rule at a time.
  - S2-001, S2-003: the duty to yield when turning on red is SIG-03 (a link was added instead).
  - S2-013: SIG-08's caution is SIG-09.
  - S2-034, S2-035: 7.60's other sentences are PROC-04 and PROC-05; PROC-03 records its command.
  - b2 S2-009 (major): SIG-11's duty to yield is SIG-06, as 6.4's is SIG-03 (b0 m2).
  - b2 S2-005 (SIG-08 → SIG-09), b2 S2-024 (PROC-03 → PROC-04, PROC-05), b2 S2-029 (IND-01 → IND-05).
- **An UNLESS that names the act refers to the act the rule covers.**
  - b2 S2-001, S2-002: SIG-01's and SIG-02's "turning is prohibited by law" is the turn on red they
    permit, as in 6.4's "unless prohibited by law".
- **A condition the handbook's own framing already sets.**
  - S2-038: the seven turning steps describe a turn at an intersection (7.61), so PROC-07's corner
    covers 7.62's slow-down. b2 S2-026 (the same).
  - b2 S2-019: SIGN-11's "preparing to turn", from the heading "Other Turning Procedures" above 7.86.
- **A direction the rule's words already fix.**
  - S2-032: on a divided highway the other side is on the left, which the CROSSOVER sign's arrow
    shows; the note gives it. b2 S2-022 (the same).
  - b2 S2-006: SIG-08's green arrow is the left-turn arrow, from the sign and the action "turn left".

## Notes

- **The note need not point to every rule from the same block.**
  - S2-013 (SIG-08), S2-034 (PROC-03).
  - b2 S2-005 (SIG-08), b2 S2-024 (PROC-03), b2 S2-029 (IND-01).
- **A note that already says what the finding asks for.**
  - S2-002 (SIG-01's glossary wording); S2-067 (USER-08's exception to riding near the right edge).
  - b2 S2-035 (LT-01's two-way street, from diagram 7.78); b2 S2-038 (LT-07's lane); b2 S2-046
    (COND-01's "you should follow").
- **A note that is right about its diagram**, checked at higher resolution.
  - S2-054 (LT-07, diagram 7.81); S2-056 (LT-08, diagram 7.84 shows a left turn into each lane).
- **Minor overlap between a note and a rule.**
  - a0 N1: USER-02's note on 10.158's "Be careful" (ignored; the note was later rewritten under
    S2-057).

## Organisation

- **The group a rule is filed in, and the order of rules within a group.** A rule may be added at the
  end of its group to avoid renumbering.
  - a0 (checked and found correct); S2-030, S3-004 (SIGN-12, a right-of-way rule, under SIGN next to
    SIGN-10).
  - b2 S2-021 (SIGN-12).

## Scope (turning)

- **"Turn" meaning a bend in the road, or steering.**
  - a0 (6.73, 6.95, 6.128, 6.152); a0 M7.6, S3-005 (6.76, 6.86, and 6.96's "sharp or sudden
    movements"); b3 S3-002 (the same).
  - COND-01 stays, with a note that its "turn" may mean a bend (a0 S1); S2-070 (a bend not added to
    its condition).
- **Rules that apply whatever the driver is heading for.**
  - a0 M7.3, S3-003: 10.129, cutting in front of a truck to reach an exit or turn.
  - a0 M7.4, S3-004: 5.21, entering or crossing a road from a driveway or alley. Unlike 5.23 (SIGN-12),
    it covers going straight across. b3 S3-004 (the same).
  - S3-001: 5.87–5.91, pedestrians' right-of-way at crosswalks; and 6.18's "Watch for cars and
    pedestrians in the intersection", which applies to every driver on a green light. b3 S3-001 (the
    same).
  - S3-002: 6.206, stopping behind a stop line. b3 S3-003 (the same).
  - b0 (checked and not raised): 10.95 (bicyclists and pedestrians at roundabout approaches and
    exits), 6.160 (overhead lane signs), 15.78 (the signal after a lane change).
- **Roundabout circulation and entry lane.** IND-08 (IND-05 since c0) covers the exit turn.
  - a0 M7.5 (10.92, 10.96).
- **Out of scope: actions only a human can carry out** (reviewer decision at c0; the test of MTO
  turning a0 S1 and c0 X1, MTO parking c0 X3, and CA turning a0 S1 and S2):
  - both hands on the wheel (7.57, 7.61, 7.70; c0 X1, old PROC-11);
  - the driver's hand-and-arm signals (7.11, 7.14; c0 X2 and X3, old IND-02, IND-04 and IND-05).
    7.11's option to signal by hand is in IND-01's note;
  - cyclists' hand signals (14.11–14.13; c0 X4, old IND-09 and IND-10).
- **Kept by reviewer decision at c0, although close to the human-only test:** PROC-08's "brake or
  clutch". The clutch stays in the action (c0 X5). A finding that asks to move it to the note is
  rejected.
- **Kept at c0, because the model can do them:** IND-04's check that the signal lights work (old
  IND-07); the "look" rules (PROC-02, RT-02, LT-02, USER-01, USER-02, USER-06); and USER-08 and
  USER-09, which tell the model where a turning cyclist will be (as CA turning's BIKE-04 to BIKE-06).

## Tensions the handbook leaves open

- **Two rules that both rest on the handbook and pull different ways**, when the handbook does not
  say which applies. Notes in both rules link them.
  - b3 S3-006: SIG-10 (6.150: under a "Left Turn Signal" sign, a green signal shows when the left turn
    is allowed) and SIG-11 (6.16: a flashing yellow arrow allows a left turn). Adding the flashing
    yellow arrow to SIG-10's exception would state what 6.150 does not.

## Re-raising a settled triage

- **A finding that asks to undo an earlier triage decision** is rejected unless new evidence is given.
  - S2-027 (a0 P1), S2-030 (a0 M7.1), S2-042 (a0 M1), S2-070 (a0 S1).
  - S3-003 (a0 M7.3), S3-004 (a0 M7.4, S2-030), S3-005 (a0 M7.6), S3-007 (S2-024), S3-008 (S2-004,
    a0 M3), S3-009 (a0 V3).
  - b2: S2-004 (a0 M4), S2-009 (b0 m2), S2-011 (a0 G3), S2-013 (S2-024, S3-007), S2-027 (S2-039),
    S2-034 (S2-047, S2-048), S2-040 (S2-059), S2-043 (S2-065).
  - b3: S3-001 to S3-004 (a0 M7.4, M7.6; S3-001, S3-002, S3-004, S3-005 of a3), S3-005 (S2-024, S3-007,
    b2 S2-013), S3-007 (a0 M4), S3-008 (S2-004, S3-008 of a3).
- **New evidence can reopen a decision.** These are findings that did:
  - S2-017 reopened a0 M2 (DRIVER): the judge found the definition failing in three more rules
    (SIGN-04, SIGN-06, LT-06), where it left out the drivers 6.121 and 6.151 bind.
  - S2-004 reopened a0 M4 for SIG-03: the rule also covers pedestrians, whom Table 14 does not.
  - S2-015 replaced a0 G1's MAY ONLY wording on SIG-10, once the sign was found to be regulatory.
  - X1 reopened a0 V2: 16.14 defines a bicycle, not a cyclist.
