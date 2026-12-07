# Field agreement: tx_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 15 of 59 (7 covered, 8 partial), 18 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 11.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 9 (22.2%) |
| | extracted terms with no gold equivalent | 8 of 10 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (16)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C11 (PARK-PROH-11) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C1 (PARK-PROH-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C5 (PARK-PROH-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C20 (PARK-STOP-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-PROH-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C19 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C12 (PARK-PROH-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C2 (PARK-PROH-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C4 (PARK-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C6 (PARK-PROH-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C7 (PARK-PROH-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C8 (PARK-PROH-08) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C13 (PARK-PROH-13) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-02 | C17 (PARK-HILL-02) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-03 | C16 (PARK-HILL-01) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-04 | C18 (PARK-HILL-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-01 | C11 (PARK-PROH-11) | or the like | (none) |
| PARK-NPSS-02 | C1 (PARK-PROH-01), C5 (PARK-PROH-05), C20 (PARK-STOP-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-PROH-03), C19 (PARK-STOP-01) | or the like | (none) |
| PARK-NPSS-06 | C12 (PARK-PROH-12) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| DRIVEWAY | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| SCHOOL BUS LOADING ZONE | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
