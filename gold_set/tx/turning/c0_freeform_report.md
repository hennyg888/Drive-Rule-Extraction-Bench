# Freeform error check: `gold_set/tx/turning/b3_aggregate.json`

Source: `corpus/tx` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic:
turning · Error types judged against `error_set.md`. Kinds of finding listed in `allow_list.md`, and
decisions from the a0–a3 and b0–b3 triages, are not raised again unless new evidence is given. Both lists
include the round-b decisions.

Handbook quotes are given as `id`: "text". Some are trimmed with "…". Rule ids are as they are in
`b3_aggregate.json`.

This is the final freeform check (§A4): round b was quiet, with no confirmed major finding in b0, b2 or
b3 and only local fixes.

**What was checked**

- Scripted structure checks: `check_format.py --handbook tx` runs all 8 checks: schema, each statement
  matches its fields word for word, ids and numbering, force agrees with modal, every cited block id
  exists, every vague term appears in its statement, every CAPS term is in the vocabulary and every
  vocabulary term is used, and no vocabulary term is written in lowercase. **All pass** (66 rules, 10
  vocabulary terms).
- Lead-in check: every cited list item has its lead-in cited. The lists under the headings 7.65, 7.72,
  10.177 and 14.4 have none. Sign-table and winter-table rows are cited without their captions (allow
  list, Citations).
- Every cross-reference between rules in the notes (12 notes, naming 12 rules) was resolved. All use the
  full rule id and point to an existing rule with the intended content.
- The 9 rules changed or added in round b were read again against their cited blocks, with the full
  path of headings above each block: SIG-06, SIG-10, SIG-11, SIGN-01, SIGN-09, USER-04, USER-05, USER-09
  and COND-01. Each was read against the rules it overlaps or links to: SIG-04/SIG-05/SIG-06/SIG-11/LT-04
  (left turns on a signal), SIG-10/SIG-11 (b3 S3-006), SIG-01/SIG-02/SIG-03 (the 6.4 split that SIG-11
  follows), SIGN-08/SIGN-09, USER-04/USER-05/USER-06 and USER-08/USER-09.
- All 66 statements were read again as a set, for conflicts and for conventions set at triage:
  - the broader DRIVER, with each condition saying when the DRIVER turns (S2-017);
  - the positive-first, negated-last pattern (a0 M1);
  - the Table 14 penalty, its caption and its note sentence (a0 M4, S2-004, S2-050);
  - 6.115 on the rules whose force rests on a regulatory sign, with a note saying so (a0 C1, b2 S2-010);
  - full rule ids in notes (S2-007).
- Round b cites no new block. The 116 cited ids are the same as in `a3_aggregate.json`: SIG-11 cites
  6.16, and 10.186 was already cited on USER-06. So the b0 search of the whole corpus for left-out
  rules still holds and was not repeated.

**Result: no major problems remain.** No rule says something the handbook does not or misstates its
strength. No rule breaks the grammar or vocabulary contract. Where two rules give different instructions
for the same situation, notes say how they relate (SIG-10 and SIG-11). There is **1 minor finding**
below.

**Triage:** the finding was triaged and fixed in `c0_freeform.json`, which started as an exact copy of
`b3_aggregate.json`. Only SIG-10's note changed. All 8 format checks pass on `c0_freeform.json` (66
rules, 10 vocabulary terms). The gold set is frozen as `gold_set.json`, a copy of `c0_freeform.json`.

Severity: **Major** means the rule says something the handbook does not, or misstates its strength.
**Minor** covers conflicts and duplicates between rules, coverage gaps, citations, vague terms, notes and
vocabulary.

---

## Major

None found.

---

## Minor

### m1. TURN-SIG-10's note says twice that 6.150 names a green signal

*note: wording* · high confidence · rules: TURN-SIG-10

SIG-10's note: "6.150 says a green signal 'will indicate when you may turn left'. The sign is a
regulatory sign, a vertical rectangle (6.52), and regulatory signs must be obeyed as traffic laws
(6.115), so the rule is recorded as a requirement. 6.150 names only a green signal. A flashing yellow
arrow permits a left turn (TURN-SIG-11); the handbook does not say which applies where this sign is
posted."

The sentence "6.150 names only a green signal." was added under b3 S3-006. It repeats the note's first
sentence, which already quotes 6.150.

- Fix: drop "6.150 names only a green signal." The note then ends "…so the rule is recorded as a
  requirement. A flashing yellow arrow permits a left turn (TURN-SIG-11); the handbook does not say which
  applies where this sign is posted." The statement and evidence are unchanged.
- **Triage: fixed as proposed.** SIG-10's note now ends "…so the rule is recorded as a requirement. A
  flashing yellow arrow permits a left turn (TURN-SIG-11); the handbook does not say which applies where
  this sign is posted."

---

## Checked and not raised

- **SIG-11 and SIG-08 have no UNLESS for a sign that prohibits the turn**, where SIG-04 has one.
  6.16 and 6.140 state no exception; 6.18 does ("unless prohibited by another sign or signal"). The
  rules keep the handbook's words.
- **SIG-11 is a permission without its duty to yield**, which is SIG-06. This was raised and rejected in
  b2 S2-009 (allow list, Conditions and actor).
- **IND-07's condition does not mention turning** (S2-043; b0, checked and not raised).
- **SIGN-08's REQUIREMENT** has been raised four times (S2-024, S3-007, b2 S2-013, b3 S3-005). It is
  the allow list's one low-confidence Strength entry, and it matches LOC-05 in the Texas overtaking gold
  set.
