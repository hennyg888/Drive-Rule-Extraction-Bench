# Freeform error check: `gold_set/tx/parking/b3_aggregate.json`

Source: `corpus/tx` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking

Error types are judged against `error_set.md`. Kinds of finding listed in `allow_list.md`, and decisions
from the a0–a3 and b0–b3 triages, are not raised again unless new evidence is given. Both lists include
the round-b decisions.

Handbook quotes are given as `id`: "text". Some are trimmed with "…". Rule ids are as they are in
`b3_aggregate.json`.

This is the final freeform check (§A4). Round b was quiet:
- b0 and b1 found no major error;
- b2 led to fixing 1 major error (S2-045, BIKE-02's uncited 8.12);
- b3 led to no fix;
- every fix was local, and no rule or vocabulary term was added or changed in meaning.

**What was checked**

- **Scripted structure checks.** `check_format.py --handbook tx` runs all 8 checks:
  - the schema;
  - each statement matches its fields word for word;
  - ids and numbering;
  - force agrees with modal;
  - every cited block id, in rules and vocabulary, exists in the corpus;
  - every vague term appears in its statement;
  - every CAPS term is in the vocabulary, and every vocabulary term is used;
  - no vocabulary term is written in lowercase.

  **All pass** (61 rules, 9 vocabulary terms).
- **Scripted note and citation checks.**
  - Every cross-reference between rules in the notes resolves: 26 references in 19 notes. Each uses the
    full rule id and points to an existing rule with the intended content.
  - Every cited list item has its lead-in cited, as at b0. The lists that sit under a heading with no
    lead-in are unchanged (8.22–8.23, 8.45–8.51, 10.51–10.54, 5.65–5.67, 5.45–5.49, 14.43–14.46).
    BIKE-01's note says why 8.25's lead-in does not introduce 8.29.
- **The 4 rules changed in round b, read again against their cited blocks** with the full path of
  headings above each block, and against the rules they link to:
  - PAR-05's note (b0 m1), with PAR-06 and PAR-08;
  - GEN-02's evidence (b2 S2-002), with GEN-03, GEN-04 and HILL-01, which keep 8.43 where they use it;
  - BIKE-01's vague term (b2 S2-044), with BIKE-02;
  - BIKE-02's evidence (b2 S2-045), with the NPSS rules that take the same 8.12 exception.
- **All 61 statements read again as a set**, for conflicts and for the conventions set at triage:
  - "STAND idling" where the handbook says it, and plain STAND where it does not (S2-003, S2-037);
  - the 8.12 exception and its note on NPSS-01 to NPSS-06, NPSS-08 and BIKE-02, and its absence on
    NPSS-07 (a0 G1, S2-085);
  - 6.115 on the rules whose force rests on a regulatory sign, with a note saying so (a0 N1);
  - the links between GEN-02, GEN-03 and HILL-01, and between HILL-01 and HILL-02 to HILL-04 (a0 N2,
    S2-002, S2-004);
  - DIS-01's empty penalty, with the fine in its note (a0 P1);
  - full rule ids in notes.
- **Round b cites no new block.** The 83 cited ids are the same as in `a3_aggregate.json`: BIKE-02's
  8.12 is cited on the NPSS rules, and GEN-02's 8.43 stays cited on GEN-03 and GEN-04. So the b0 search
  of the whole corpus for left-out rules still holds and was not repeated. b3's three coverage findings
  re-raised a0 decisions (b3 S3-001 to S3-003).

**Result: no major problems remain.**
- No rule says something the handbook does not, or misstates its strength.
- No rule breaks the grammar or vocabulary contract.
- Where two rules pull different ways for the same situation, notes say how they relate: DIS-01 and
  DIS-02; HILL-01 and HILL-02.

There are **no minor findings**.

**Triage:** nothing to fix, so this check writes only its report. The gold set is frozen as
`gold_set.json`, an exact copy of `b3_aggregate.json`.

Severity: **Major** means the rule says something the handbook does not, or misstates its strength.
**Minor** covers conflicts and duplicates between rules, coverage gaps, citations, vague terms, notes and
vocabulary.

---

## Major

None found.

---

## Minor

None found.

---

## Checked and not raised

- **NPSS-01 to NPSS-06's MUST NOT** has been raised nine times (a2: S2-007, S2-012, S2-021 major and
  S2-015; b2: S2-005, S2-007, S2-011, S2-014, S2-017, all major). It is the allow list's
  medium-confidence Strength entry, and the user kept it.
- **HWY-02 to HWY-04 say "parked"**, as 8.25's lead-in "If you cannot park off the road:" does. This has
  been raised six times (S2-044, S2-046, S2-048; b2 S2-027, S2-029, S2-030), four of them as major
  (allow list, Conditions and actor).
- **PAR-08 keeps 16.109's "from the curb"** (S2-063). This has been raised three times since (S3-008;
  b2 S2-038, major; b3 S3-007). 8.49's limit from the edge of a one-way road is only in PAR-08's note.
  The user kept PAR-08 at b2 over a separate INSTRUCTION rule for 8.49.
- **BRK-01 says "breaks down", and BRK-02 to BRK-04 say "has broken down".** BRK-01 is the first step,
  moving the car off the pavement (10.52). The others apply where the car is, and S2-078 aligned BRK-02
  with BRK-03 and BRK-04.
- **GEN-02's note still names 8.43**, which it no longer cites (b2 S2-002). Something mentioned only in
  a note needs no citation.
- **HWY-04 and HWY-05 give "headlights on dim" and "low beam headlights".** Each keeps its block's
  words (8.28, 10.11), and their notes link them (a0 N2).
