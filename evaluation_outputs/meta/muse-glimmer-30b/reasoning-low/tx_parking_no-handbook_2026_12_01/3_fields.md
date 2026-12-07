# Field agreement: tx_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 10 of 59 (3 covered, 7 partial), 12 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.7% |
| | same polarity (positive vs NOT) | 91.7% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 8.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 9 (55.6%) |
| | extracted terms with no gold equivalent | 3 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C14 (PARK-UNATT-01) | MUST NOT | MUST | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-02 | C3 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C12 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C4 (PARK-LOC-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C13 (PARK-STOP-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARK-DIST-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C5 (PARK-DIST-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C6 (PARK-DIST-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C7 (PARK-DIST-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C10 (PARK-DIST-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C11 (PARK-DIST-07) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C8 (PARK-DIST-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-02 | C3 (PARK-LOC-01), C12 (PARK-STOP-01) | or the like | (none) |
| PARK-NPSS-06 | C4 (PARK-LOC-02) | or the like | except for traffic necessity |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | PARK |
| STOP | STOP |
| STAND | STAND |
| DRIVER | DRIVER |
| FIRE HYDRANT | (no gold equivalent) |
| PEDESTRIAN CROSSING | CROSSWALK |
| RAILROAD GRADE CROSSING | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
