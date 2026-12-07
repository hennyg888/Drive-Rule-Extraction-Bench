# Field agreement: mto_parking_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 31 of 90 (23 covered, 8 partial), 35 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 74.3% |
| | same polarity (positive vs NOT) | 74.3% |
| | same strength (MUST > SHOULD > MAY) | 97.1% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 2 |
| force | exact | 77.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 94.3% |
| | same head term (after vocabulary mapping) | 94.3% |
| | whole actor | 94.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 22.2% · 15.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 11 (45.5%) |
| | extracted terms with no gold equivalent | 4 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-01 | covered | C1 (PARK-SIGN-01) | MUST | MUST NOT | same |
| PARK-GEN-01 | covered | C2 (PARK-SIGN-02) | MUST | MUST NOT | same |
| PARK-GEN-01 | covered | C3 (PARK-SIGN-03) | MUST | MUST NOT | same |
| PARK-GEN-01 | covered | C4 (PARK-SIGN-04) | MUST | MUST NOT | same |
| PARK-LOC-13 | covered | C20 (PARK-LOC-13) | MUST NOT | MUST | same |
| PARK-ACC-03 | partial (condition) | C22 (PARK-RES-01) | MAY | MUST NOT | stronger |
| PARK-DOOR-01 | covered | C36 (PARK-DOOR-01) | MUST NOT | MUST | same |
| PARK-DOOR-03 | covered | C37 (PARK-DOOR-02) | MUST | MUST NOT | same |
| PARK-PAR-07 | partial (action) | C28 (PARK-POS-04) | MUST NOT | MUST | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-SIGN-01) | INSTRUCTION | REQUIREMENT |
| PARK-GEN-01 | C2 (PARK-SIGN-02) | INSTRUCTION | REQUIREMENT |
| PARK-GEN-01 | C3 (PARK-SIGN-03) | INSTRUCTION | REQUIREMENT |
| PARK-GEN-01 | C4 (PARK-SIGN-04) | INSTRUCTION | REQUIREMENT |
| PARK-ACC-03 | C22 (PARK-RES-01) | PERMISSION | REQUIREMENT |
| PARK-DOOR-03 | C37 (PARK-DOOR-02) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-01 | C39 (PARK-EXIT-01) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-01 | C40 (PARK-EXIT-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-DOOR-01 | C36 (PARK-DOOR-01) | DRIVER | person opening a motor vehicle door | no (DRIVER vs PERSON) |
| PARK-DOOR-03 | C37 (PARK-DOOR-02) | DRIVER | person opening a motor vehicle door | no (DRIVER vs PERSON) |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C9 (PARK-LOC-02) | for some reason | available shoulder |
| PARK-LOC-11 | C18 (PARK-LOC-11) | get in the way of | interfere with snow removal or with clearing ice from the road |
| PARK-LOC-13 | C20 (PARK-LOC-13) | has trouble | as far off the ROADWAY as possible |
| PARK-DOOR-01 | C36 (PARK-DOOR-01) | endanger any other person or vehicle; interfere with traffic | due precautions |
| PARK-DOOR-03 | C37 (PARK-DOOR-02) | next to traffic | longer than necessary |
| PARK-SEC-01 | C33 (PARK-SEC-01) | properly | (none) |
| PARK-OUT-01 | C39 (PARK-EXIT-01), C40 (PARK-EXIT-02) | when it is safe | safely; may affect the operation of another vehicle; plainly visible |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-DOOR-01 | C36 (PARK-DOOR-01) | Three demerit points (improper opening of a vehicle door). |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | TRAVELLED PART OF THE ROAD |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
