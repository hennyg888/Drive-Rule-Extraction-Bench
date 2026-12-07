# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 14 of 64 (4 covered, 10 partial), 15 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 73.3% |
| | same polarity (positive vs NOT) | 93.3% |
| | same strength (MUST > SHOULD > MAY) | 73.3% |
| | stronger · weaker · not a valid modal | 1 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 4 |
| force | exact | 53.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 33.3% · 50.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 6 (16.7%) |
| | extracted terms with no gold equivalent | 4 of 5 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C2 (PARK-GEN-02) | SHOULD | MUST | stronger |
| PARK-CURB-01 | partial (strength) | C13 (PARK-MARK-03) | MUST | MAY | weaker |
| PARK-CURB-02 | partial (strength) | C14 (PARK-MARK-04) | MUST | MAY | weaker |
| PARK-CURB-06 | partial (condition) | C12 (PARK-MARK-02) | MUST NOT | MAY ONLY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C2 (PARK-GEN-02) | ADVICE | REQUIREMENT |
| PARK-CURB-01 | C13 (PARK-MARK-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C14 (PARK-MARK-04) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C11 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C12 (PARK-MARK-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C11 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-NOSTP-03 | C3 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C8 (PARK-HILL-01) | a few inches | (none) |
| PARK-CURB-01 | C13 (PARK-MARK-03) | only long enough to pick up or drop off passengers | short time |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | (no gold equivalent) |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| CURB | (no gold equivalent) |
