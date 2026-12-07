# Field agreement: mto_parking_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_parking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 26 of 90 (16 covered, 10 partial), 29 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.3% |
| | same polarity (positive vs NOT) | 82.8% |
| | same strength (MUST > SHOULD > MAY) | 93.1% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 4 |
| force | exact | 82.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 93.1% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 8.3% · 16.7% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 4 |
| vocabulary | gold terms mapped | 6 of 11 (54.5%) |
| | extracted terms with no gold equivalent | 5 of 11 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-02 | partial (exception) | C3 (PARK-GEN-03) | MUST | MUST NOT | same |
| PARK-LOC-13 | partial (condition) | C33 (PARK-EMER-01) | MUST NOT | MUST | same |
| PARK-SIGN-01 | partial (strength) | C22 (PARK-SIGN-04) | MAY | MUST NOT | stronger |
| PARK-ACC-01 | covered | C23 (PARK-SIGN-05) | MUST NOT | MAY ONLY | weaker |
| PARK-ACC-03 | partial (action) | C23 (PARK-SIGN-05) | MAY | MAY ONLY | same |
| PARK-DOOR-03 | covered | C29 (PARK-LEAVE-02) | MUST | MUST NOT | same |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-11 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-SIGN-01 | C22 (PARK-SIGN-04) | PERMISSION | REQUIREMENT |
| PARK-ACC-03 | C23 (PARK-SIGN-05) | PERMISSION | REQUIREMENT |
| PARK-DOOR-03 | C29 (PARK-LEAVE-02) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-01 | C31 (PARK-LEAVE-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C3 (PARK-GEN-03) | for some reason | (none) |
| PARK-LOC-03 | C7 (PARK-LOC-02), C8 (PARK-LOC-03) | clear view | a curve; near the top of a hill |
| PARK-LOC-11 | C4 (PARK-GEN-04) | get in the way of | interferes with |
| PARK-LOC-13 | C33 (PARK-EMER-01) | has trouble | as far as possible |
| PARK-DOOR-01 | C28 (PARK-LEAVE-01) | endanger any other person or vehicle; interfere with traffic | due precautions |
| PARK-DOOR-02 | C30 (PARK-LEAVE-03) | extra precautions | (none) |
| PARK-DOOR-03 | C29 (PARK-LEAVE-02) | next to traffic | longer than necessary |
| PARK-OUT-01 | C31 (PARK-LEAVE-04) | when it is safe | can be made safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | TRAVELLED PART OF THE ROAD |
| SHOULDER | (no gold equivalent) |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| FREEWAY | (no gold equivalent) |
