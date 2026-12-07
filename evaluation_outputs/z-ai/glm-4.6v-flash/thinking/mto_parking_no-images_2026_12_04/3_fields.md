# Field agreement: mto_parking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 26 of 90 (13 covered, 13 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.3% |
| | same polarity (positive vs NOT) | 96.2% |
| | same strength (MUST > SHOULD > MAY) | 96.2% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 61.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.2% |
| evidence | block precision · recall · Jaccard | 23.7% · 18.3% · 12.8% |
| | section precision · recall · Jaccard | 40.4% · 39.7% · 37.8% |
| | cited ids not in the corpus | 16 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 1 of 11 (9.1%) |
| | extracted terms with no gold equivalent | 2 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-ACC-01 | partial (condition) | C6 (PARK-DIS-01) | MUST NOT | MUST | same |
| PARK-PAR-04 | partial (strength) | C7 (PARK-PARALLEL-01) | MUST | MAY | weaker |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-03 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C3 (PARK-GEN-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-07 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C5 (PARK-GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-04 | C7 (PARK-PARALLEL-01) | INSTRUCTION | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (16)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-PAR-04 | C7 (PARK-PARALLEL-01) | 11.30 | 11.28, 11.30-11.36 | 100.0% |
| PARK-SEC-01 | C8 (PARK-HILL-01) | 11.30, 11.35, 11.41, 11.49 | 11.38-11.41 | 0.0% |
| PARK-HILL-01 | C8 (PARK-HILL-01) | 11.38 | 11.38-11.41 | 0.0% |
| PARK-HILL-02 | C8 (PARK-HILL-01) | 11.39 | 11.38-11.41 | 0.0% |
| PARK-HILL-03 | C8 (PARK-HILL-01) | 11.40 | 11.38-11.41 | 0.0% |
| PARK-RS-01 | C9 (PARK-STOP-01) | 11.44, 11.45, 29.171 | 11.44-11.48 | 0.0% |
| PARK-RS-02 | C9 (PARK-STOP-01) | 11.44, 11.46, 29.173 | 11.44-11.48 | 0.0% |
| PARK-RS-03 | C9 (PARK-STOP-01) | 11.44, 11.47, 29.177 | 11.44-11.48 | 0.0% |
| PARK-RS-06 | C9 (PARK-STOP-01) | 11.44, 11.48, 29.181 | 11.44-11.48 | 0.0% |
| PARK-RS-07 | C9 (PARK-STOP-01) | 11.49, 29.183 | 11.44-11.48 | 0.0% |
| PARK-OUT-01 | C10 (PARK-PULLOUT-01) | 11.13, 29.254, 29.256, 5.9 | 11.51-11.56 | 0.0% |
| PARK-OUT-02 | C10 (PARK-PULLOUT-01) | 11.51, 11.52, 29.187 | 11.51-11.56 | 0.0% |
| PARK-OUT-03 | C10 (PARK-PULLOUT-01) | 11.51, 11.53, 29.189 | 11.51-11.56 | 0.0% |
| PARK-OUT-04 | C10 (PARK-PULLOUT-01) | 11.51, 11.54, 29.191 | 11.51-11.56 | 0.0% |
| PARK-OUT-05 | C10 (PARK-PULLOUT-01) | 11.51, 11.55, 29.193, 29.258 | 11.51-11.56 | 0.0% |
| PARK-OUT-06 | C10 (PARK-PULLOUT-01) | 11.51, 11.56, 29.195 | 11.51-11.56 | 0.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-GEN-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C5 (PARK-GEN-05) | get in the way of | (none) |
| PARK-SEC-01 | C8 (PARK-HILL-01) | properly | (none) |
| PARK-RS-01 | C9 (PARK-STOP-01) | the way is clear | (none) |
| PARK-RS-03 | C9 (PARK-STOP-01) | not more than about 30 centimetres | (none) |
| PARK-OUT-01 | C10 (PARK-PULLOUT-01) | when it is safe | (none) |
| PARK-OUT-05 | C10 (PARK-PULLOUT-01) | smoothly; moderately; light traffic; normal traffic speed | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARKING | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| ROADWAY | (no gold equivalent) |
