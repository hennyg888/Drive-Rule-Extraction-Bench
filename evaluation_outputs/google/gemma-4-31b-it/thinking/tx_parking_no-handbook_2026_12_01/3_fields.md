# Field agreement: tx_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 12 of 59 (3 covered, 9 partial), 13 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.9% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 76.9% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 3 |
| force | exact | 15.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 9 (55.6%) |
| | extracted terms with no gold equivalent | 2 of 7 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-02 | partial (strength) | C11 (PK-HILL-01) | MUST | SHOULD | weaker |
| PARK-HILL-03 | partial (strength) | C12 (PK-HILL-02) | MUST | SHOULD | weaker |
| PARK-HILL-04 | partial (strength) | C13 (PK-HILL-03) | MUST | SHOULD | weaker |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C9 (PK-PRO-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C5 (PK-PRO-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C6 (PK-PRO-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C5 (PK-PRO-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C10 (PK-PRO-08) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C7 (PK-PRO-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C3 (PK-PRO-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C4 (PK-PRO-02) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-02 | C11 (PK-HILL-01) | INSTRUCTION | ADVICE |
| PARK-HILL-03 | C12 (PK-HILL-02) | INSTRUCTION | ADVICE |
| PARK-HILL-04 | C13 (PK-HILL-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-01 | C9 (PK-PRO-07) | or the like | (none) |
| PARK-NPSS-02 | C5 (PK-PRO-03), C6 (PK-PRO-04) | or the like | block a sidewalk |
| PARK-NPSS-03 | C5 (PK-PRO-03) | or the like | (none) |
| PARK-NPSS-06 | C10 (PK-PRO-08) | or the like | in an emergency |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| STOPPING | STOP |
| STANDING | STAND |
| PARKING | PARK |
| FIRE HYDRANT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| FIRE LANE | (no gold equivalent) |
| DRIVER | DRIVER |
