# Field agreement: mto_parking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_parking_no-images_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 20 of 90 (17 covered, 3 partial), 20 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 35.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.5% · 59.6% · 57.1% |
| | section precision · recall · Jaccard | 100.0% · 86.6% · 86.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-01 | C2 (PARK-PROH-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-03 | C3 (PARK-PROH-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C4 (PARK-PROH-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C5 (PARK-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C5 (PARK-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-07 | C5 (PARK-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C6 (PARK-PROH-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-09 | C6 (PARK-PROH-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C7 (PARK-PROH-06) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C8 (PARK-PROH-07) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-01 | C10 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C11 (PARK-GEN-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C3 (PARK-PROH-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C8 (PARK-PROH-07) | get in the way of | (none) |
| PARK-RS-03 | C17 (PARK-ROAD-01) | not more than about 30 centimetres | (none) |
| PARK-OUT-01 | C16 (PARK-GEN-05) | when it is safe | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
