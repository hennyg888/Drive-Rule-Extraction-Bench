# Field agreement: mto_parking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 10 of 90 (4 covered, 6 partial), 14 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 7.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | n/a · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 13 of 15 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-04 | C1 (PARK-PROH-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C2 (PARK-PROH-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C12 (PARK-PROH-12) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C13 (PARK-PROH-13) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C4 (PARK-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C8 (PARK-PROH-08) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C3 (PARK-PROH-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C7 (PARK-PROH-07) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-01 | C28 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-01 | C24 (PARK-HILL-01) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-01 | C26 (PARK-HILL-03) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-02 | C25 (PARK-HILL-02) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-03 | C26 (PARK-HILL-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (0)

None.

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| OVERPASS | (no gold equivalent) |
| TUNNEL | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| DRIVEWAY | (no gold equivalent) |
| FIRE STATION | (no gold equivalent) |
| CURB | (no gold equivalent) |
| HILL | (no gold equivalent) |
