# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 39 of 64 (27 covered, 12 partial), 48 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 93.8% |
| | same strength (MUST > SHOULD > MAY) | 89.6% |
| | stronger · weaker · not a valid modal | 3 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 5 |
| force | exact | 75.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 93.8% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 14.3% · 4.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 6 (66.7%) |
| | extracted terms with no gold equivalent | 9 of 13 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C41 (PARK-POS-01) | SHOULD | MUST | stronger |
| PARK-PAR-07 | partial (strength) | C50 (PARK-MAN-05) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C55 (PARK-HILL-03) | SHOULD | MUST | stronger |
| PARK-CURB-01 | partial (exception) | C28 (PARK-MARK-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (exception) | C29 (PARK-MARK-04) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C27 (PARK-MARK-02) | MUST | MAY ONLY | weaker |
| PARK-PROH-13 | covered | C41 (PARK-POS-01) | MUST NOT | MUST | same |
| PARK-PROH-13 | covered | C42 (PARK-POS-02) | MUST NOT | MUST | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-03 | C52 (PARK-MAN-07) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-06 | C59 (PARK-LEAV-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-07 | C41 (PARK-POS-01) | ADVICE | REQUIREMENT |
| PARK-PAR-07 | C50 (PARK-MAN-05) | ADVICE | INSTRUCTION |
| PARK-HILL-06 | C55 (PARK-HILL-03) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C28 (PARK-MARK-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C29 (PARK-MARK-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C27 (PARK-MARK-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C26 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C35 (PARK-ACC-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C26 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-NOSTP-03 | C2 (PARK-LOC-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C60 (PARK-LEAV-02) | look carefully | safe to exit |
| PARK-PAR-05 | C50 (PARK-MAN-05) | if needed | can be made safely |
| PARK-HILL-04 | C55 (PARK-HILL-03) | a few inches | slowly; gently touches |
| PARK-CURB-01 | C28 (PARK-MARK-03) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C29 (PARK-MARK-04) | a limited time | (none) |
| PARK-PROH-13 | C22 (PARK-RD-03), C41 (PARK-POS-01), C42 (PARK-POS-02) | specifically permitted | necessary to avoid injury or damage to persons or property; cannot avoid a temporary stop; necessary to report a collision or other emergency; as little as possible; requires a different position |
| PARK-EMER-07 | C25 (PARK-RD-06) | emergency; not enough space; safely stay away | safe to remain inside |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| PARK | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| CURB EXTENSION | (no gold equivalent) |
| ACCESSIBLE PARKING CREDENTIAL | (no gold equivalent) |
| ACCESSIBLE SPACE | (no gold equivalent) |
| ACCESS AISLE | (no gold equivalent) |
