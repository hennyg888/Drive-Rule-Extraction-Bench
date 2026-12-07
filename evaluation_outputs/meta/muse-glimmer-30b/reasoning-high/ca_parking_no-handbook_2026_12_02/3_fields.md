# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 5 of 64 (1 covered, 4 partial), 6 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 100.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | n/a · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 6 (50.0%) |
| | extracted terms with no gold equivalent | 12 of 15 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (0)

None.

## Actor differences (head term) (0)

None.

## Gold vague terms not found (0)

None.

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | (no gold equivalent) |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| INTERSECTION | INTERSECTION |
| DRIVEWAY | (no gold equivalent) |
| TRAFFIC SIGNAL | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| TUNNEL | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
