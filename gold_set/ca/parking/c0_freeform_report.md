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

| Frozen gold set | |
|---|---|
| File | `gold_set/ca/parking/gold_set.json` (identical to `c0_freeform.json`) |
| SHA-256 | `a04dcf946878e19414c9f396d73c43fe56b79e30bd10c5622bd13e9d34c4132a` |
| Date | 2026-12-01 |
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
