# Freeform error check: `gold_set/tx/turning/a3_aggregate.json`

Source: `corpus/tx` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic:
turning · Error types judged against `error_set.md`; kinds of finding listed in `allow_list.md` and
earlier triage decisions (a0, a1, S2, S3) are not raised again unless new evidence is given.

Handbook quotes are given as `id`: "text". Some are trimmed with "…". Rule ids are as they are in
`a3_aggregate.json`.

**What was checked**

- Scripted structure checks: `check_format.py --handbook tx` runs all 8 checks: schema, each statement
  matches its fields word for word, ids and numbering, force agrees with modal, every cited block id
  (rules and vocabulary) exists in the corpus, every vague term appears in its statement, every CAPS term
  is in the vocabulary and every vocabulary term is used, and no vocabulary term is written in lowercase.
  **All pass.**
- Scripts also listed: rule ids in notes written without their topic (none); cited list items and table
  rows whose lead-in or caption is not cited (see m1, and "Checked and not raised").
- Each rule was read against the text of its cited blocks, with the full path of headings above each
  block. The sign images 6.140-f1, 6.150-f1, 6.151-f1, 6.139-f1, 6.145-f1, 6.121-f1 and 6.149-f1, and
  the figure 6.25, were viewed. The sign names in SIG-08, SIG-10, SIGN-06, SIGN-07 and SIGN-13, and the
  LEFT TURN YIELD ON GREEN sign in SIG-05's note, match them.
- The fixes of round a were checked for consistency with each other:
  - the broader DRIVER (S2-017): every rule's condition or action still says when the DRIVER turns;
  - full rule ids in notes (S2-007);
  - the Table 14 penalty, its caption 5.2 and the note sentence (a0 M4, S2-004, S2-008, S2-050);
  - 6.115 on rules whose force rests on a regulatory sign (a0 C1, S2-015);
  - the lead-in 7.57 before the seven steps (X2, see m1);
  - the positive-first, negated-last pattern (a0 M1, S2-033);
  - LT-01 narrowed to a two-way street, with links to PROC-06 and LT-07 (S3-006).
- The whole corpus was searched for "turn", "turns", "turning" and "U-turn" (223 blocks and sentences,
  69 whole blocks of them not cited; most are headings, licence exams, inspections, parking, skids, a bend
  in the road, or sentences inside cited blocks). It was also searched for turning described in other words: arrow, corner, cross over,
  driveway, alley, left, right and center lane. A search for stated penalties (fines, misdemeanors,
  violations) found none that the set leaves out.

**Result:** 65 rules and 10 vocabulary terms, with no format errors. There are **no major** and **2
minor** findings below.

**Triage:** both findings were triaged, and fixes were applied to `b0_freeform.json`, which started as
an exact copy of `a3_aggregate.json`. Each decision is recorded under its finding as a **Triage** line.
- One rule was added: TURN-SIG-11, at the end of its group, so no ids changed. The vocabulary is
  unchanged.
- Rules changed: USER-04 and USER-05 in their evidence only (m1), and SIG-06's note (m2). Every
  statement a fix touched was rebuilt from its fields.
- After all fixes there are 66 rules and 10 vocabulary terms. All 8 format checks pass on
  `b0_freeform.json`: schema, statements match their fields, ids and numbering are valid, force agrees
  with modal, every cited id exists, every vague term appears in its statement, every CAPS term is in the
  vocabulary, and no vocabulary term is written in lowercase.

Severity: **Major** means the rule says something the handbook does not, or misstates its strength.
**Minor** covers conflicts and duplicates between rules, coverage gaps, citations, vague terms, notes and
vocabulary.

---

## Major

None found.

---

## Minor

### m1. TURN-USER-04 and TURN-USER-05 cite the list item 10.188 without its lead-in 10.186

*citation: triage convention not applied everywhere* · high confidence · rules: TURN-USER-04,
TURN-USER-05

- `10.186`: "Be on the lookout for cyclists on the road, especially at intersections. The most common
  car-bicycle crashes caused by a motorist are:"
- `10.188`: "A motorist turns right across the path of the bicycle. The motorist should slow down and
  merge with the bicycle traffic for a safe right turn."

X2 cited the lead-in 7.57 before the first item cited from the seven turning steps. It also said that the
other lists in the set are introduced only by headings. That holds for the lists under 7.65 ("How to Make
a Right Turn"), 7.72 ("How to Make a Left Turn"), 10.177 ("Rules for Motorists and Bicyclists") and 14.4
("Do's"). But the crash list 10.187–10.189 has the paragraph 10.186 as its lead-in. USER-06 cites 10.186
with 10.187; USER-04 and USER-05 cite 10.188 without it. This is the error type "A list item or table row
cited without its lead-in or caption" (X2).

- Fix: insert 10.186 just before 10.188. USER-04 evidence `["10.179", "10.186", "10.188", "10.190",
  "10.190-c"]`; USER-05 evidence `["10.179", "10.186", "10.188", "10.191", "10.191-c"]`. Statements and
  notes unchanged.
- **Triage: fixed as proposed.** USER-04 and USER-05 now cite 10.186 just before 10.188.

### m2. No rule records that a flashing yellow arrow permits a left turn

*coverage: a permission stated only in a note* · medium confidence · rules: TURN-SIG-06 (related:
TURN-SIG-01, TURN-SIG-02, TURN-SIG-03)

- `6.16`: "A flashing yellow arrow allows a driver to turn left, but the driver must yield the
  right-of-way to oncoming traffic."
- `6.4`: "… You may turn right unless prohibited by law. You may also turn left if both streets are one
  way, unless prohibited by law. You must yield to all pedestrians and other traffic lawfully using the
  intersection."

SIG-06: "WHEN turning left on a flashing yellow arrow, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING
TRAFFIC." It records 6.16's duty. 6.16's permission is only in SIG-06's note: "The flashing yellow arrow
permits the left turn; the obligation is to yield to oncoming traffic."

Every other signal that permits a turn has a PERMISSION rule:
- SIG-01 and SIG-02: a steady red light;
- SIG-04: a steady green light. It also covers 6.24's "You can turn left on a green light", whose duty
  to yield is SIG-05;
- SIG-07: a green arrow with a red light;
- SIG-08: the protected green arrow.

6.4 has the same shape as 6.16: permissions and a duty to yield, in one block. It is split into two
permissions (SIG-01, SIG-02) and a duty (SIG-03). 6.16 is not split the same way.

The SIG-07 form, with yielding in the condition, does not fit here (a0 M3). 6.21 makes yielding the
condition of the permission ("can proceed … after yielding"). 6.16 gives the permission and the duty in
two clauses ("allows … but … must yield"), as 6.4 does.

- Fix: add TURN-SIG-11 at the end of SIG, so no ids change:
  - title "Left turn on a flashing yellow arrow"; force PERMISSION, modal MAY, actor DRIVER;
  - when "facing a flashing yellow arrow"; action "turn left"; no unless, penalty or vague terms;
  - statement "WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.";
  - evidence `["6.16"]`;
  - note "The duty to yield to oncoming traffic on this turn is TURN-SIG-06.".

  SIG-06's note: its first sentence becomes "The permission to turn left on a flashing yellow arrow is
  TURN-SIG-11." The rest is kept.
- Or reject it, and keep the permission in SIG-06's note only. The set would then split 6.4 but not
  6.16.
- **Triage: fixed as proposed.** TURN-SIG-11 reads "WHEN facing a flashing yellow arrow, the DRIVER
  MAY turn left.", with evidence `["6.16"]`. SIG-06's note now begins "The permission to turn left on a
  flashing yellow arrow is TURN-SIG-11." The rule set has 66 rules.

---

## Checked and not raised

These looked like possible findings but are settled by `allow_list.md` or earlier triage, or are not
errors:

- **Sign-table and winter-table rows are cited without their table captions** (6.116, 6.62, 10.78).
  - These captions only name the table, as in the Texas overtaking gold set.
  - 5.2 is cited with Table 14's rows because it ties row 5.5 to failure to yield (S2-050).
  - COND-01 cites 10.77, the lead-in to the winter table.
- **IND-07's condition no longer mentions turning**, now that DRIVER covers every driver. S2-043 chose to
  keep the handbook's "signal lights", and 7.11 names them as the turn signal lights.
- **LT-04's note words the Table 14 sentence differently** from SIG-05, SIG-06 and SIGN-12. It already
  names Table 14 (S2-008).
- **SIGN-07's note gives the sign's regulatory status without citing 6.115.** Its REQUIREMENT rests on
  6.211's "Crossing is prohibited" (a0, "Checked and found correct"), and a note-only mention needs no
  citation.
- **6.221 doubles traffic fines in construction zones with workers present.** It is a general note,
  not stated with Table 14, and the Texas overtaking gold set does not apply it either. SIGN-10's doubled
  fine comes from 6.267 itself.
- **6.268** (a Class B misdemeanor for a warning sign or barricade placed where water is over the road)
  applies only to flooded roads, so SIGN-10's penalty stays the 6.267 fine.
- **SHARED LEFT-TURN LANE's "drivers in either direction"** is a0 V1's accepted wording.
- **7.2** ("A good driver always lets others know if he/she is going to turn or stop") is covered by
  IND-01 (7.3, 7.5).
- **16.170 (unprotected left turn) and 16.151 (staggered stop)** are glossary entries that state no
  rule.
- **10.95** (look for bicyclists and pedestrians at roundabout approaches and exits) and **6.160**
  (overhead lane signs for following a route) apply whatever the driver is heading for. They are the same
  kind as S3-001 and S3-002.
- **15.78** (turn the signal off after a lane change) is about lane changes, not turns.
