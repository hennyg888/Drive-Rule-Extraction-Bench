# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 38 of 64 (21 covered, 17 partial), 46 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.8% |
| | same polarity (positive vs NOT) | 93.5% |
| | same strength (MUST > SHOULD > MAY) | 91.3% |
| | stronger · weaker · not a valid modal | 2 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 5 |
| force | exact | 78.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 97.8% |
| | whole actor | 89.1% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 31.2% · 20.8% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 6 (66.7%) |
| | extracted terms with no gold equivalent | 10 of 14 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-06 | covered | C62 (PARK-LEAV-03) | MUST | MUST NOT | same |
| PARK-PAR-07 | partial (strength) | C39 (PARK-POS-01) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C51 (PARK-HILL-03) | SHOULD | MUST | stronger |
| PARK-CURB-01 | partial (condition) | C23 (PARK-CURB-05) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (exception) | C24 (PARK-CURB-06) | MUST | MUST NOT | same |
| PARK-CURB-03 | partial (condition) | C25 (PARK-CURB-07) | MUST | MAY ONLY | weaker |
| PARK-PROH-13 | covered | C39 (PARK-POS-01) | MUST NOT | MUST | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-06 | C62 (PARK-LEAV-03) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-07 | C39 (PARK-POS-01) | ADVICE | REQUIREMENT |
| PARK-HILL-06 | C51 (PARK-HILL-03) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C23 (PARK-CURB-05) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C24 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C25 (PARK-CURB-07) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C22 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C29 (PARK-RES-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C22 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-PROH-04 | C8 (PARK-LOC-08) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-GEN-06 | C62 (PARK-LEAV-03) | DRIVER | OCCUPANT | yes (DRIVER) |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C61 (PARK-LEAV-02), C62 (PARK-LEAV-03) | look carefully | reasonably safe |
| PARK-GEN-08 | C65 (PARK-LEAV-06), C66 (PARK-LEAV-07) | hot | significant risk; could reasonably be expected |
| PARK-PAR-05 | C47 (PARK-MAN-04) | if needed | slowly; about a 45-degree angle |
| PARK-CURB-02 | C24 (PARK-CURB-06) | a limited time | (none) |
| PARK-CURB-04 | C26 (PARK-CURB-08) | usually | (none) |
| PARK-PROH-13 | C39 (PARK-POS-01), C56 (PARK-ROAD-03) | emergency; specifically permitted | necessary to avoid injury or property damage |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OCCUPANT | (no gold equivalent) |
| PARK | (no gold equivalent) |
| STAND | (no gold equivalent) |
| STOP | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| CURB EXTENSION | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| FIRE LANE | (no gold equivalent) |
| DISABLED PARKING CREDENTIAL | (no gold equivalent) |
| ACCESS AISLE | (no gold equivalent) |
