# Field agreement: mto_parking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 8 of 90 (2 covered, 6 partial), 12 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 8.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 11 (27.3%) |
| | extracted terms with no gold equivalent | 8 of 11 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-04 | C5 (PARK-LOC-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C6 (PARK-LOC-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C11 (PARK-LOC-09) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C12 (PARK-LOC-10) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C15 (STOP-GEN-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C3 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C10 (PARK-LOC-08) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-09 | C7 (PARK-LOC-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-01 | C18 (PARK-VEH-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C18 (PARK-VEH-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-11 | C2 (PARK-GEN-02) | get in the way of | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | PARK |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| DRIVER | DRIVER |
| FIRE HYDRANT | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| INTERSECTION | (no gold equivalent) |
| BUS STOP | (no gold equivalent) |
| NO PARKING ZONE | (no gold equivalent) |
| DOUBLE PARK | (no gold equivalent) |
