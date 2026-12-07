# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 16 of 59 (8 covered, 8 partial), 16 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 18.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 43.2% · 43.2% |
| | section precision · recall · Jaccard | 100.0% · 87.5% · 87.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 9 (0.0%) |
| | extracted terms with no gold equivalent | 3 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARKING_GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARKING_GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARKING_GEN-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARKING_GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARKING_GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARKING_GEN-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C7 (PARKING_GEN-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARKING_SPEC-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARKING_SPEC-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARKING_SPEC-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARKING_SPEC-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARKING_SPEC-05) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARKING_SPEC-07) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARKING_GEN-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARKING_GEN-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARKING_GEN-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARKING_GEN-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARKING_GEN-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARKING_GEN-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARKING_GEN-08) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| SAFETY_ZONE | (no gold equivalent) |
| FIRE_HYDRANT | (no gold equivalent) |
| RAILROAD_CROSSING | (no gold equivalent) |
