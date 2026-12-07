# Field agreement: ca_parking_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_parking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 36 of 64 (21 covered, 15 partial), 48 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.1% |
| | same polarity (positive vs NOT) | 83.3% |
| | same strength (MUST > SHOULD > MAY) | 89.6% |
| | stronger · weaker · not a valid modal | 2 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 8 |
| force | exact | 64.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 6.2% · 14.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 4 |
| vocabulary | gold terms mapped | 4 of 6 (66.7%) |
| | extracted terms with no gold equivalent | 24 of 28 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-01 | partial (exception) | C55 (PARK-PROC-03) | MUST NOT | MAY ONLY | weaker |
| PARK-GEN-06 | partial (action) | C50 (PARK-LEAVE-06) | MUST | MUST NOT | same |
| PARK-PAR-01 | partial (strength) | C53 (PARK-PROC-01) | MUST | SHOULD | weaker |
| PARK-PAR-07 | partial (strength) | C3 (PARK-GEN-03) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C41 (PARK-HILL-02) | SHOULD | MUST | stronger |
| PARK-CURB-01 | partial (exception) | C31 (PARK-CURB-04) | MUST | MUST NOT | same |
| PARK-CURB-02 | partial (exception) | C32 (PARK-CURB-05) | MUST | MUST NOT | same |
| PARK-CURB-02 | partial (exception) | C2 (PARK-GEN-02) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C29 (PARK-CURB-02) | MUST | MUST NOT | same |
| PARK-CURB-06 | covered | C33 (PARK-CURB-06) | MUST NOT | MAY ONLY | weaker |
| PARK-PROH-13 | covered | C3 (PARK-GEN-03) | MUST NOT | MUST | same |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C55 (PARK-PROC-03) | REQUIREMENT | PERMISSION |
| PARK-GEN-03 | C57 (PARK-PROC-05) | INSTRUCTION | REQUIREMENT |
| PARK-GEN-06 | C50 (PARK-LEAVE-06) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-01 | C53 (PARK-PROC-01) | INSTRUCTION | ADVICE |
| PARK-PAR-06 | C45 (PARK-LEAVE-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-07 | C3 (PARK-GEN-03) | ADVICE | REQUIREMENT |
| PARK-HILL-06 | C41 (PARK-HILL-02) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C31 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C32 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C29 (PARK-CURB-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C28 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C34 (PARK-DIS-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C33 (PARK-CURB-06) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C28 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-PROH-04 | C24 (PARK-LOC-14) | REQUIREMENT | INSTRUCTION |
| PARK-NOSTP-03 | C12 (PARK-LOC-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-01 | C55 (PARK-PROC-03) | where permitted | (none) |
| PARK-GEN-06 | C50 (PARK-LEAVE-06), C52 (PARK-LEAVE-08) | look carefully | reasonably safe |
| PARK-GEN-08 | C47 (PARK-LEAVE-03), C48 (PARK-LEAVE-04) | hot | significant risk; endanger |
| PARK-HILL-04 | C41 (PARK-HILL-02) | a few inches | slightly |
| PARK-CURB-01 | C31 (PARK-CURB-04) | only long enough to pick up or drop off passengers | longer than needed |
| PARK-CURB-02 | C32 (PARK-CURB-05), C2 (PARK-GEN-02) | a limited time | (none) |
| PARK-CURB-04 | C30 (PARK-CURB-03) | usually | (none) |
| PARK-PROH-13 | C3 (PARK-GEN-03), C8 (PARK-GEN-08) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | (no gold equivalent) |
| STAND | (no gold equivalent) |
| STOP | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| CURB EXTENSION | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| PEACE OFFICER | (no gold equivalent) |
| OFFICIAL TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| BLUE CURB | (no gold equivalent) |
| DISABLED PLACARD | (no gold equivalent) |
| DISABLED PARKING SPACE | (no gold equivalent) |
| ACCESS AISLE | (no gold equivalent) |
| FIRE LANE | (no gold equivalent) |
| BIKE LANE | (no gold equivalent) |
| CYCLIST | (no gold equivalent) |
| UNATTENDED | (no gold equivalent) |
