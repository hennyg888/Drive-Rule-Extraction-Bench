# Final freeform check: `gold_set/ca/parking/b3_aggregate.json`

Source: `corpus/ca` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking · Round c, stage 0 (final check, §A4)

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…".

**What was checked**

- The format check (`check_format.py b3_aggregate.json --handbook ca`) passes with no errors.
- Scripted checks beyond stage 1:
  - every rule id named in a note exists;
  - no condition or exception mixes the AND and OR keywords;
  - no lowercase modal (must, should, may, shall) appears in a condition, action or exception;
  - every vague term appears in its statement.
- The rules changed since the b0 check were read against their cited blocks:
  - GEN-03 (11.15 cited, b2 S2-001), GEN-06 (b0 m1, b2 S2-004), HILL-02 (b2 S2-011) and HILL-06 (b2 S2-014);
  - EMER-08, EMER-15 and EMER-16 (b0 M1, M2), and the notes of EMER-09 (b0 m2, b2 S2-030) and EMER-10 (b2 S2-031);
  - the notes of GEN-04 and PAR-03 (b3 S3-011).
- Their interactions with neighbouring rules were checked: EMER-07, -08, -15 and -16 on a freeway; EMER-01 and EMER-09; GEN-04, GEN-06 and PAR-03; HILL-01, -02, -04 and -06.
- The whole set was checked earlier in this round (b0, then b2 and b3). Findings were weighed only against the CA parking triage records: the a0–a3, b0, b2 and b3 reports, `allow_list.md` and `error_set.md`. Nothing settled there is raised again.

**Result:** 64 rules and 6 vocabulary terms. **No major problems. 2 minor findings.**

**Proposed triage and freeze:** the minor findings are triaged by the rule CA overtaking used at its c0: apply a fix only when it changes just a note and the error is confident; otherwise ignore it as too minor.
- m1 is proposed for a fix (a note only, high confidence). m2 is proposed to be ignored (medium confidence; the rules are correct as they stand).
- The fix would go into `c0_freeform.json`, a copy of `b3_aggregate.json` with the one note edit. That file would then be copied unchanged to `gold_set.json` (§A4).

The triage was accepted as proposed. m1 was applied to `c0_freeform.json` (only EMER-07's note changed), and that file was copied unchanged to **`gold_set.json`**, the frozen CA parking gold set. Stage 1 on it passes all 8 checks with no format errors.

**Human-only scope check (2026-12-05, reviewer instruction):** after the freeze, the set was screened for rules a driving model cannot act on because they apply only to a human (see `human_rule_remove.md` at the top level, and "Scope: human-only rules" below).
- **Decisions:** X1 fixed as proposed. X2 (EMER-12) and X3 (CURB-04) kept by reviewer decision.
- **No rule was removed.** GEN-04's and GEN-06's head-only phrase moved to their notes. No vocabulary term changed.
- The fix was applied to `c0_freeform.json`, and `gold_set.json` was refrozen as an exact copy of it (table below). The sha256 before this check was `a04dcf946878e19414c9f396d73c43fe56b79e30bd10c5622bd13e9d34c4132a`.

| Frozen gold set | |
|---|---|
| File | `gold_set/ca/parking/gold_set.json` (identical to `c0_freeform.json`) |
| SHA-256 | `4d8ff3d6d01b631a2441ec1d37ec942666afdce0e5d20803307cb52fb3d7fc19` |
| Date | 2026-12-01; refrozen 2026-12-05 after the human-only scope check |
| Contents | 64 rules, 6 vocabulary terms; format check passes |
| Raw draft | `00_raw_rules.json`, identical to `extraction_outputs/anthropic/claude-opus-5.5/ca_parking_full-corpus_2026_11_27.json` (53 rules, 7 vocabulary terms; Opus 5.5, medium effort, $0.73) |
| Extraction prompt | `formal-rules`, sha256 `a215f1b78c54…` |
| Atomic judge prompt | sha256 `591c44868d53…` (a2, b2) |
| Aggregate judge prompt | sha256 `e96627bec01a…` (a3, b3) |
| Judge model | `anthropic/claude-opus-5-5`, medium effort; git `40fbfed+changes` in all four judge runs (the tracked changes were outside the pipeline scripts and prompts) |

| Step | Check | Findings (major / minor) | Cost |
|---|---|---|---|
| a0 | freeform | 29 (9 / 20) | — |
| a1 | format | 1 error | — |
| a2 | atomic, 61 rules | 72 (9 / 63) | $1.26 |
| a3 | aggregate | 8 (3 / 5) | $0.57 |
| b0 | freeform | 4 (2 / 2) | — |
| b1 | format | 0 errors | — |
| b2 | atomic, 37 rules (`--previous a1_format.json`) | 38 (3 / 35) | $0.81 |
| b3 | aggregate | 12 (1 / 11) | $0.60 |
| c0 | final freeform | 2 (0 / 2) | — |

Severity: **Major** means the rule says something the handbook does not, misstates its strength, breaks the grammar, or conflicts with another rule. **Minor** covers citation, wording, vague-term and note issues.

---

## Major

None.

---

## Minor

**m1. EMER-07's note does not point to the rules b0 added for 17.49 (PARK-EMER-07).**
- EMER-07's note: "… 17.49 says it is safer to get out and stay away in these situations, and its list begins 'These include', so it may not be complete. PARK-EMER-12 covers stops off the freeway. …"

Since b0, EMER-15 has the same three exceptions and EMER-16 gives 17.49's advice to get out and stay away. Both of their notes name EMER-07, but EMER-07's note names neither (`error_set.md`: "A missing link to a related rule", as at b0 m2).
- Fix: add to EMER-07's note, after the sentence on 17.49: "PARK-EMER-15 has the same exceptions, and PARK-EMER-16 gives 17.49's advice to get out and stay away."
- Confidence: high.
- **Proposed triage: fix as proposed.** A note-only fix and a confident error.

**m2. EMER-16's note does not point to EMER-08.**
- EMER-16: "… the DRIVER SHOULD get out of the vehicle and stay away."
- EMER-08: "WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic."

A driver who gets out as EMER-16 advises falls under EMER-08's condition, so must exit on the right side. The rules apply correctly on their own, but EMER-16's note links EMER-07 and EMER-15, not EMER-08.
- Fix: add to EMER-16's note: "PARK-EMER-08 says to exit on the right side."
- Confidence: medium.
- **Proposed triage: ignore as too minor.** The fix is a note only, but the finding is medium confidence and the rules are correct as they stand: EMER-08's condition already covers a driver who gets out as EMER-16 advises.

---

## Scope: human-only rules

Added after the freeze, by reviewer instruction. The test is the one used for MTO parking (c0 X2, X3, X6) and CA turning (a0 S1–S4): a rule is out of scope if its trigger is a condition only a human driver has, or its action is a human body technique. A human-only step inside a rule that is otherwise kept goes into the note.

**X1. Head-only movement in the blind-spot check (PARK-GEN-04, PARK-GEN-06)**
- GEN-04: "…the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel."
- GEN-06: "…the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe."
- "Turning only the head and not the whole body or the steering wheel" (`15.25`) is a body technique. CA turning moved the same phrase into TURN-GEN-03's note (a0 S3). The shoulder check itself stays, as in CA TURN-GEN-03.
- Fix: drop the phrase from both actions and statements, and add to both notes: "15.25 adds to turn only the head when looking, not the whole body or the steering wheel." The evidence is unchanged.
- **Proposed triage: fix as proposed.**
- **Triage: fixed as proposed** (reviewer decision). GEN-04 now ends "…check the blind spots by looking over the right and left shoulders out of the side windows." GEN-06 now reads "…out of the side windows, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe." Both notes end with the 15.25 sentence.

**X2. Stay in the vehicle until help arrives (PARK-EMER-12)**
- "WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway."
- MTO parking left out "stay in the vehicle" (a0 M10.3) as something a driving model cannot act on. `allow_list.md` keeps the freeway rules (EMER-07, -08, -15, -16) by reviewer decision but does not list EMER-12.
- Fix: remove EMER-12, and reword EMER-07's note, which names it.
- **Proposed triage: fix as proposed.** Reviewer's call.
- **Triage: rejected — reviewer decision, kept.** EMER-12 is unchanged.

**X3. Staying with the vehicle at a yellow curb (PARK-CURB-04)**
- "WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle."
- Read literally, an occupant action; for a driving model it amounts to not leaving the vehicle unattended at a yellow curb.
- Fix: none; keep, and record it in `allow_list.md` as close to the human-only test.
- **Proposed triage: keep.** Reviewer's call.
- **Triage: kept — reviewer decision.** CURB-04 is unchanged.

**Screened and kept**
- GEN-07 and GEN-08 (children and animals) and EMER-07, -08, -15, -16: ruled in by reviewer decision (`allow_list.md`).
- GEN-05 ("turning the head") and PAR-03 ("over the shoulder"): kept, like CA TURN-GEN-04.
- HILL-01 and HILL-02, "in gear for a manual transmission": selecting a gear when parked, not shifting while driving.
- PAR-06 and EMER-10: vehicle controls.

---

## Considered and not raised

- **EMER-08, EMER-15 and EMER-16 (b0 M1, M2):** the exit, the return and the advice each have one strength and their own condition. EMER-15's exceptions and EMER-16's condition are the same three situations as EMER-07's exceptions, and the notes say that 17.49's list may not be complete. A driver who follows EMER-16 breaks neither EMER-07 nor EMER-15. The b0 M1 conflict is resolved.
- **EMER-16 and a stop for an emergency other than a breakdown:** EMER-16 applies only to a disabled vehicle, as 17.41–17.49 do. EMER-07's exceptions still lift staying inside in those situations. No conflict.
- **EMER-15 and the call box (17.45):** a driver who got out to call for help must return as soon as the DRIVER can, as 17.46 says.
- **EMER-01 and EMER-09:** EMER-01's exception and EMER-09's reworded note (b2 S2-030) now say the same thing: the flashers are at the driver's discretion on a freeway.
- **GEN-04, GEN-06 and PAR-03:** GEN-06 now describes the blind-spot check in GEN-04's words. GEN-04 and PAR-03 link each other (b3 S3-011).
- **HILL-02, HILL-04 and HILL-06:** HILL-02's brackets keep the manual-transmission alternative to "park" (b2 S2-011). HILL-06 cites only 11.22 and 11.25 (b2 S2-014), and its note still links HILL-04.
- **Settled decisions, not re-raised:**
  - the force of the colored-curb and PROH rules (a0 M4, b3 S3-010);
  - CURB-03's "only" (a0 M5, a2 S2-029, b2 S2-016);
  - PROH-10's curb-extension reading (a0 G1, b2 S2-020);
  - EMER-01's and EMER-12's inferred exceptions (a0 M8, a3 S3-005, b2 S2-025);
  - the four-hour removal in EMER-06's note (a0 P1, b3 S3-005);
  - scope: stops required by right of way or traffic control, crash duties and phone use stay out (a3 S3-001, b3 S3-001, S3-003, S3-004, S3-008).
