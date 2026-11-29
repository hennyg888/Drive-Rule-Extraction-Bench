# Freeform error check: `gold_set/tx/parking/a3_aggregate.json`

Source: `corpus/tx` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking

Error types are judged against `error_set.md`. Kinds of finding listed in `allow_list.md`, and earlier
triage decisions (a0, a1, S2, S3), are not raised again unless new evidence is given.

Handbook quotes are given as `id`: "text". Some are trimmed with "…". Rule ids are as they are in
`a3_aggregate.json`.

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

  **All pass.**
- **Scripted note and citation checks.**
  - Every cross-reference between rules in the notes resolves: 26 references in 19 notes. Each uses the
    full rule id and points to an existing rule with the intended content.
  - Every cited list item has its lead-in cited: 8.3, 8.14, 8.25, 8.32, 15.49, 15.132 and 7.3.
  - Some lists sit directly under a heading and have no lead-in: 8.22–8.23, 8.45–8.51, 10.51–10.54,
    5.65–5.67, 5.45–5.49 and 14.43–14.46.
  - The light rail table row 10.171 and the sign-table rows 6.122 and 6.141 are cited without their
    captions.
- **Each rule read against its cited blocks**, with the full path of headings above each block.
- **The fixes of round a, checked for consistency with each other:**
  - "STAND idling" where the handbook says it, and STAND without "idling" where it does not (S2-003,
    S2-037). The rules concerned are NPSS-01 to NPSS-08, NPS-01 to NPS-05 and HWY-01; DIS-01, DIS-02,
    GEN-02 and BIKE-01 keep plain STAND.
  - The 8.12 exception and its note on NPSS-01 to NPSS-06, NPSS-08 and BIKE-02 (a0 G1, S2-085).
  - 6.115 and the regulatory-sign note on NPSS-08, NPSS-09, NPS-06 and NP-02 (a0 N1).
  - The PAR-05, PAR-06 and PAR-08 triangle after S2-059, S2-061 and S2-063 (see m1).
  - The GEN-02, GEN-03 and HILL-01 links (S2-002, S2-004).
  - The new GEN-05 (S3-002) next to LEAVE-03 and PAR-02.
- **The whole corpus, searched for left-out rules.** The search covered "park", "stand", "idl",
  "unattended", "curb", "hydrant", "shoulder", pulling over or off, breakdowns and stalls, stopping on,
  in, at, beside or near a place, leaving the car, hazard or warning lights, and flashers. It found 90
  uncited whole blocks:
  - tables of contents, the driving exam (2.227, 2.229), required and optional equipment (3.9, 3.10,
    3.40) and review questions (18.5, 18.22, 18.43, 18.61, 18.71);
  - stops that traffic control or yielding requires (5.41, 5.45–5.47, 5.63, 5.78, 10.97);
  - the people in a stopped vehicle (10.105, 13.17, 15.61);
  - other topics: passing (7.43, 7.45, 9.29, 9.32), driving and skids (6.103, 10.64), alcohol (11.19),
    crashes (12.19, 12.27–12.29), pedestrians (13.11, 13.13, 13.15) and bicycle riding (14.5–14.18,
    14.45);
  - glossary entries with no rule (16.4 "angle parking", 16.117 "perpendicular parking", 16.154).

  None states a rule this set leaves out (see "Checked and not raised"). A search for stated penalties
  (fines, misdemeanors) found none in scope apart from 8.31, which DIS-01's note gives.

**Result:** 61 rules and 9 vocabulary terms, with no format errors. There are **no major** findings and
**1 minor** finding, below.

**Triage:** the finding was triaged, and its decision is recorded under it as a **Triage** line. The fix
was applied to `b0_freeform.json`, which started as an exact copy of `a3_aggregate.json`. Only PAR-05's
note changed. All 8 format checks pass on `b0_freeform.json` (61 rules, 9 vocabulary terms).

Severity: **Major** means the rule says something the handbook does not, or misstates its strength.
**Minor** covers conflicts and duplicates between rules, coverage gaps, citations, vague terms, notes and
vocabulary.

---

## Major

None found.

---

## Minor

### m1. PARK-PAR-05's note still calls PARK-PAR-08 the rule from "the curb or edge of the road"

*note: out of date after S2-063* · high confidence · rules: PARK-PAR-05, PARK-PAR-08

PAR-05's note: "8.49 also says not to park more than 18 inches from the curb or edge of the road, and the
glossary (16.109) says 6 to 18 inches; that rule for any parallel parking is PARK-PAR-08."

S2-063 (a2) narrowed PAR-08 to the glossary's rule: "WHEN PARALLEL PARKING, the DRIVER MUST PARK the
vehicle 6 to 18 inches from the curb." PAR-08 no longer covers 8.49's "or edge of the road". So "that rule"
now reads as if PAR-08 stated both 8.49's limit and the glossary's range. PAR-08's own note gives 8.49's
wording.

- Fix: PAR-05's note becomes "8.49 also says not to park more than 18 inches from the curb or edge of the
  road, and the glossary (16.109) says 6 to 18 inches from the curb; the glossary's rule for any parallel
  parking is PARK-PAR-08." The statement and evidence are unchanged.
- **Triage: fixed as proposed.** This is a local note fix that follows from S2-063.

---

## Checked and not raised

- **10.42, "Stop often … at least every two hours or every 100 miles".** This is fatigue advice from
  "Fight Highway Hypnosis". It says when to take a break, not where or how the vehicle is stopped. It
  belongs with phone use (10.49) in the all-rules scope (allow list, Scope: a0 M5.10).
- **7.12, "When signaling a stop, pump your brakes a few times to attract attention".** This applies to
  signalling any stop, as 7.7 ("Slow down or stop") does, and stops for traffic are out of scope.
  - GEN-05 takes the item for pulling over (7.9) and the 100 feet (7.13), the minimum the handbook gives
    for a signal before stopping.
  - Low confidence: 7.12 could be added to GEN-05's action.
- **8.1's "An improperly parked vehicle may also cause a crash"** explains why the rules exist. **15.131's
  "Make sure you are getting plenty of fresh air"** is the reason the CO notes give.
- **NPS-06 keeps plain STAND, while NPS-01 to NPS-05 say "STAND idling".** This was decided under S2-037:
  the sign prohibits standing, and the rule's force rests on the sign.
- **HWY-02 to HWY-04 say "parked", while HWY-01 also covers standing idling.** This was decided under
  S2-044 and S2-046 (allow list, Conditions and actor): the lead-in names parking only.
- **GEN-05 and PAR-02 both have a signal before stopping.** PAR-02 is the parallel-parking step "before
  you pass the spot" (8.45), and GEN-05 is the general signal for pulling over. They do not conflict.
- **NPSS-01 to NPSS-06's MUST NOT** was raised four times in a2 and kept by the user (allow list,
  Strength).
