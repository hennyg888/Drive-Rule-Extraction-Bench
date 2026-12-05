# Error set: confirmed error types

Kinds of error that were confirmed and fixed at triage while building the turning gold set (steps
a0–a3 and b0–b3). Examples give the step and finding id: a0 = `a0_freeform_report.md` (M = major; V,
C, G, P, S, N = minor), a1 = `a1_format_report.txt`, S2 = `a2_atomic_report.md` (X1, X2 = fixes
proposed outside the judge's findings), S3 = `a3_aggregate_report.md`; b0 = `b0_freeform_report.md`
(m = minor), b2 S2 = `b2_atomic_report.md`, b3 S3 = `b3_aggregate_report.md`. Rule ids are as they
were at that step, without the TURN- prefix. Until c0, no rule was renumbered: new rules were added at
the end of their groups. c0 X = the human-only scope check in `c0_freeform_report.md`, run after the
freeze (2026-12-05). It removed PROC-11, IND-02, IND-04, IND-05, IND-09 and IND-10, and renumbered
IND-03 → IND-02, IND-06 → IND-03, IND-07 → IND-04 and IND-08 → IND-05. Examples from earlier steps keep
the old ids.

The companion list of reported errors that were rejected is `allow_list.md`.

## Faithfulness: the rule says something the handbook does not

- **A duty turned into an option.**
  - a0 M3: SIG-07's "MAY YIELD … and then proceed" made yielding optional. 6.21 makes yielding the
    condition of the permission, so it moved into WHEN.
- **Words added that the handbook does not use.**
  - a0 G2: PROC-04's "AND traffic is moving fast", where 7.60 gives a sliding scale.
  - S2-005: SIG-05's "steady" green light (6.24: "a green light").
  - S2-037: PROC-07's "beginning at least 100 feet" (7.67, 7.74: "slow down at least 100 feet").
  - S2-059: USER-03's condition on the DRIVER's intent; now 10.158's "a MOTORCYCLE shows a flashing
    turn signal".
- **A detail inferred from a reason and put in the action.**
  - a0 M6: USER-06's "judge their speed", taken from the crash description in 10.187. It is now the
    reason in the note.
- **A condition narrower than the handbook's.**
  - S2-039: PROC-08's "in the middle of a turn" for 7.62's "while turning".
  - S2-062: USER-06's "at an intersection"; 10.186's "especially at intersections" is emphasis.
  - S2-068: COND-01's "on snow or ice" for 10.77's "during winter".
- **A condition broader than the handbook's context.**
  - S3-006: LT-01's "move into the center lane" applied to left turns from a one-way street, where
    PROC-06 and LT-07 give the lane closest to the turn. Now "from a two-way street", as in diagram
    7.78.
- **A vocabulary definition narrower than the handbook's wording.**
  - S2-006: ONCOMING TRAFFIC said "Vehicles", narrowing 6.24's "all traffic"; now "Traffic".
- **A diagram misdescribed.**
  - S2-047: RT-03's "far lanes"; the incorrect path in 7.71 swings across the dashed line in the
    middle of the cross street. Action and note reworded.

## Strength (force and modal)

- **A plain command recorded as ADVICE.**
  - a0 M5: USER-05; 10.191-c "do not cut across the path of a bicycle" is stronger than 10.179's
    "Avoid". Now INSTRUCTION, and the note says so.
  - a0 M6: USER-06; 10.186 "Be on the lookout for cyclists".
- **The stronger of two wordings not recorded.**
  - a0 M4: LT-04 was INSTRUCTION, but 6.24 and 6.16 say "must yield". Now REQUIREMENT, with both
    blocks cited.
- **A regulatory sign recorded below REQUIREMENT.**
  - S2-015: SIG-10's "Left Turn Signal" sign is a vertical rectangle (6.52), and regulatory signs
    must be obeyed as traffic laws (6.115). PERMISSION / MAY ONLY became REQUIREMENT / MUST NOT turn
    left, UNLESS a green signal for the left turn is shown.
- **A warning-sign rule without the violation that gives it force.**
  - a0 P1: SIGN-10 rests on 6.90, a warning sign; 6.266 makes disobeying one a violation, with the
    fine of 6.267.
- **Advice folded into a permission.**
  - a0 P2: USER-08's "following the same path any other vehicle would take" is 10.178's "should";
    under MAY it read as optional. Split off as USER-09 (ADVICE).

## Penalties

- **A penalty the handbook states for the offence, missing.**
  - a0 M4: Table 14 (failure to yield to another vehicle causing injury) applied to the rules whose
    duty is yielding to another vehicle: SIG-05, SIG-06, LT-04 and the new SIGN-12.
  - a0 P1: SIGN-10's warning-sign fine.
- **A penalty on a rule part of which has no stated penalty.** The penalty stays empty and the note
  gives the fine.
  - S2-004: SIG-03 covers yielding to PEDESTRIANS, which Table 14 does not cover. The penalty and
    5.4, 5.5 were removed (reopening a0 M4 for SIG-03 only).
- **A penalty's source not traced.**
  - S2-008, S2-010: the notes of SIG-05, SIG-06 and SIGN-12 now name Table 14.
  - S2-050: the table caption 5.2 is cited before 5.4 on the four rules with the penalty.

## Granularity

- **Two duties with different scopes under one condition** → split.
  - S2-046: IND-09 gave the right-turn and the left-turn signal under "about to turn". Now IND-09
    (right) and IND-10 (left).

## Grammar and wording

- **A second modal inside an action.**
  - a0 M1: PROC-05's "MUST NOT make the turn, and must continue straight ahead". Reworded to the
    positive-first, negated-last pattern.
- **A ban softened into a comparison.**
  - S2-033: PROC-01's "rather than making a last-minute turn" for 7.58's "Never make a last minute
    turn". Now "…, and not make a last-minute turn".
- **A condition or emphasis written inside the action.**
  - a0 G1: SIG-10's "when the green signal indicates the left turn"; USER-01's "particularly when
    making a left turn" (now in the note).
- **Brackets in a condition.**
  - a0 G3: the sign descriptions in SIGN-02 to SIGN-05, now set off with commas.
- **A handbook word dropped.**
  - a0 G4: SIG-08 dropped 6.140's "safely".
- **A sign legend in CAPS that reads as a keyword.**
  - S2-016, S2-019: SIGN-04 and SIGN-05's "marked ONLY"; now "Only", in quotes, as sign names are
    written.
- **A referent that is unclear or missing.**
  - S2-018: SIGN-05's "the other lane", where the condition had named "the next lane".
  - S2-051, S2-055: "it" in LT-05 and LT-08; now "the DRIVER".
  - S2-052: LT-06's "the left turn" with no antecedent; now "the DRIVER has completed a left turn".
- **A condition that does not fit when the driver acts.**
  - S2-043: IND-07 tied checking the signal lights to the moment of signaling; now "driving during
    non-daylight hours".
- **An action that leaves out what its cited blocks specify.**
  - S2-040: IND-01 did not say which signal (7.61 "proper turn signal", 7.67, 7.74). Now "signal the
    direction of the turn".

## Vocabulary and terminology

- **A definition narrower than the rules that use the term.**
  - S2-017 (reopening a0 M2): DRIVER was "the person … making, or preparing to make, a turn", which
    left out the drivers SIGN-04, SIGN-05, SIGN-06, SIGN-08, LT-06, USER-03 and USER-07 address.
    Now "A person driving a motor vehicle on the road."; each rule's condition says when the DRIVER is
    turning.
- **A definition that builds in a rule or points to a sign.**
  - a0 V1: SHARED LEFT-TURN LANE had SIGN-08's rule and the sign's arrows; now from 16.146.
  - a0 V3: U-TURN pointed to the no-U-turn sign.
- **A definition cited to a block that does not define the term** → self-made, empty evidence.
  - a0 V2: CYCLIST cited 10.176, a statement about bicycles.
  - X1 (reopening a0 V2): CYCLIST also cited 16.14, which defines a bicycle, not a cyclist. Now "A
    person riding a bicycle.", with empty evidence.
- **A defined term not used where its meaning is meant.**
  - a0 V4: SIG-05 and LT-04 said "traffic approaching from the opposite direction"; now ONCOMING
    TRAFFIC.
- **A vocabulary term written in lowercase.**
  - a1: SIGN-03's "no-U-turn sign" → "no-U-TURN sign".

## Citations

- **A list item or table row cited without its lead-in or caption.**
  - X2: 7.57 ("There are seven steps in making a safe turn.") added before the first step cited on
    PROC-01 to PROC-05, PROC-07 to PROC-11, IND-01 and IND-05.
  - S2-050: 5.2, the caption of Table 14.
  - b0 m1: 10.186, the lead-in to the crash list, added before 10.188 on USER-04 and USER-05 (X2 had
    missed this list).
- **A rule resting on a regulatory sign without 6.115.**
  - a0 C1: SIGN-01, SIGN-08; S2-015: SIG-10.
- **A cited block that does not support the rule.**
  - a0 C2: diagram 6.191 on PROC-06 (it shows no turn).
  - S2-012: glossary 16.121 on SIG-08, which does not use PROTECTED LEFT TURN.
- **A supporting block not cited.**
  - a0 C3: 6.24, 6.16 on LT-04; 6.266, 6.267 on SIGN-10.
  - S2-026: the sign 6.149-f1 on SIGN-09, as on SIGN-08.
  - S2-044: 10.96 on IND-08; it applies the single-lane steps, with the exit signal, to multi-lane
    roundabouts.

## Vague terms

- **A vague word or phrase kept in the statement but not listed.**
  - a0 (vague terms): "carefully" (USER-02), "safely" (SIG-08).
  - S2-025: "safe left turn" (SIGN-09). S2-048: "swinging wide" (RT-03). S2-058: "to be sure the
    MOTORCYCLE is going to turn" (USER-03).
  - S2-061: "slow down" and "merge with the bicycle traffic" (USER-04). S2-069: "start slowing down
    before reaching the turn" (COND-01).
- **An explanation that gives only one reading.**
  - a0 (vague terms): LT-01's "center lane" can mean the lane next to the center line or a center
    left-turn lane.

## Notes

- **A rule id in a note written without its topic.**
  - S2-007, S2-009, S2-029, S2-049: the notes of SIG-05, SIG-06, SIGN-10, LT-04, and SIGN-12.
- **An inference or reading not stated in the note.**
  - S2-057: USER-02's left-turn condition is read from the sentence before it in 10.158.
  - S2-063: USER-06 joins 10.186's instruction and 10.187's crash type.
  - S2-065: USER-07's "truck" means a large truck, from the section heading.
  - b2 S2-010: SIGN-01's note said only "Regulatory sign."; it now says that 6.118 is a plain command
    and 6.115 makes the rule a requirement, as SIG-10's and SIGN-08's notes do.
  - b2 S2-044: USER-09's note was empty; it now says that 10.178's advice is read as applying to the
    left turn, and could also be read as covering the one-way-street example before it.
  - b2 S2-045: COND-01's note did not say the rule is combined from two rows (10.83, 10.84) of the
    winter table.
- **A note that claims more than the rule or its block.**
  - S2-011: SIG-07's note said proceeding before yielding "is not permitted"; the rule is a plain MAY.
  - S2-014: SIG-10's "other movements are not restricted" (replaced under S2-015).
  - S3-001: SIG-04's note called 6.18's plain commands "advice".
  - b2 S2-016: SIGN-09's note said 6.149 and 6.193 have "the same wording"; it is nearly the same.
- **A missing link to a related rule.**
  - S2-001, S2-003: SIG-01 and SIG-02 → SIG-03 (the duty to yield when turning on red).
  - S2-066: USER-08 → USER-09.
  - S3-006: LT-01 → PROC-06, LT-07.
  - S3-007: SIGN-09 ↔ SIGN-08, saying why their strengths differ.
  - b0 m2: SIG-06 ↔ SIG-11 (the permission and the duty of 6.16).
- **Two rules that pull different ways, without notes linking them**, where the handbook does not
  say which applies.
  - b3 S3-006: SIG-10 (MUST NOT turn left under a "Left Turn Signal" sign, UNLESS a green signal is
    shown; 6.150) and SIG-11 (MAY turn left on a flashing yellow arrow; 6.16). Notes in both now say
    the handbook does not say which applies where the sign is posted.

## Coverage: rules the set left out

- **A rule stated without the word "turn"**, where every driver it covers must turn.
  - a0 M7.1: stop and yield at a T intersection (5.23). Added as SIGN-12.
- **A sign that permits a turn.**
  - a0 M7.2: the CROSSOVER sign (6.145). Added as SIGN-13.
- **Advice split from a permission.**
  - a0 P2: the cyclist's path for a left turn (10.178). Added as USER-09.
- **A permission stated only in a note.** A block that gives a permission and a duty in two clauses
  gives two rules, as 6.4 gives SIG-01, SIG-02 and SIG-03.
  - b0 m2: 6.16's "A flashing yellow arrow allows a driver to turn left" was only in SIG-06's note.
    Added as SIG-11.

## Scope: rules a driving model cannot act on

Found after the final check (c0), by reviewer instruction. The gold set guides a driving model, so rules
that apply only to a human are out of scope (MTO turning a0 S1 and c0 X1, MTO parking c0 X2 and X3, CA
turning a0 S1 and S2).
- **A rule that prescribes a human body technique.**
  - c0 X1: both hands on the wheel (old PROC-11).
  - c0 X2: the driver's hand-and-arm signals (old IND-04, IND-05).
- **A permission whose only content beyond another rule is a human technique.** Remove the rule and
  record the technique in the other rule's note.
  - c0 X3: "turn signal lights or hand and arm signals" (old IND-02). IND-01 already requires the
    signal; 7.11's option is in IND-01's note.
- **Another road user's hand signals.**
  - c0 X4: cyclists' arm signals (old IND-09, IND-10, which S2-046 had split).
