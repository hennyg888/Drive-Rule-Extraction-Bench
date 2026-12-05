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

**Human-only scope check (2026-12-05, reviewer instruction):** after the freeze, the set was screened for
rules a driving model cannot act on because they apply only to a human (see `human_rule_remove.md` at the
top level, and "Scope: human-only rules" below).
- **Decisions:** X1 and X2 fixed as proposed. X3 (DIS-03) and X4 (BIKE-01) kept by reviewer decision.
- **Removed:** BRK-03 and BRK-04. They were the last BRK rules, so nothing was renumbered. No vocabulary
  term became unused.
- The fixes were applied to a new `c0_freeform.json`, which started as an exact copy of
  `b3_aggregate.json` (left unchanged as the b3 record). `gold_set.json` was refrozen as an exact copy
  of `c0_freeform.json`: 59 rules, 9 vocabulary terms, all 8 format checks pass. sha256
  `9e882cab85f474b2c78fb3577021897a697554a33e372fc718d3098be125304c`.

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

## Scope: human-only rules

Added after the freeze, by reviewer instruction. The test is the one used for MTO parking (c0 X2, X3)
and MTO and CA turning: a rule is out of scope if its trigger is a condition only a human driver has, or
its action is something only a human can do, such as a body technique or a task outside the vehicle.

### X1. White cloth or raised hood (PARK-BRK-04)
"WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST tie a white cloth to the radio antenna,
door handle or some other place where it may be easily seen, or raise the hood if there is no white
cloth."
- `10.54`. Only a person outside the vehicle can do this. MTO parking leaves "do not raise the hood"
  (15.10) in PARK-DOOR-04's note.
- Fix: remove BRK-04. No other note names it.
- **Proposed triage:** fix as proposed.
- **Triage: removed, as proposed** (reviewer decision).

### X2. Portable warning devices (PARK-BRK-03)
"WHEN the vehicle has broken down on a HIGHWAY AND the car cannot be moved off the road, the DRIVER SHOULD
use portable warning devices to warn oncoming traffic."
- `10.51`. Setting out warning devices takes a person walking out on the road. MTO parking leaves "set
  up warning signals or flares" in PARK-COND-09's note.
- Fix: remove BRK-03, and keep it as a mention in BRK-01's note, which named it.
- **Proposed triage:** fix as proposed.
- **Triage: fixed as proposed** (reviewer decision). BRK-03 was removed. BRK-01's note now ends "…10.51
  says to get everyone out of the car and off the road, and to use portable warning devices to warn
  oncoming traffic."

### X3. Use of the disabled windshield card (PARK-DIS-03)
"WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card,
UNLESS the DRIVER is transporting the disabled person to whom it was issued."
- This is about a person's use of a permit. Lending and counterfeiting the card were left out at a0 M5.9.
- Fix: remove DIS-03, and drop its mention from DIS-01's note.
- **Proposed triage:** fix as proposed.
- **Triage: rejected — reviewer decision, kept.** The rule bears on occupancy detection: whether the
  disabled person is in the vehicle decides whether the card may be used. DIS-03 is unchanged.

### X4. A bicycle parked on a sidewalk (PARK-BIKE-01)
"WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the
sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk."
- A cyclist's own conduct, close to CA turning's "a bicyclist's own shoulder check" (a0 S4, old BIKE-06).
- Fix: remove BIKE-01, and drop its mention from BIKE-02's note.
- **Proposed triage:** fix as proposed. Reviewer's call.
- **Triage: rejected — reviewer decision, kept.** BIKE-01 is unchanged.

### Screened and kept
- **The key** (GEN-03, GEN-04): MTO PARK-GEN-02 kept "remove the key", as securing the vehicle.
- **GEN-01, look behind before opening the door:** a perception check.
- **ENF-02 and BRK-02:** vehicle controls (parking position, brake, engine, hazard and interior lights).
- **CO-01 to CO-03:** kept by `allow_list.md` (S2-080, S2-081).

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
