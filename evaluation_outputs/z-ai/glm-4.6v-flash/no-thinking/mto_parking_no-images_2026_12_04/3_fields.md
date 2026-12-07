# Field agreement: mto_parking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 36 of 90 (28 covered, 8 partial), 36 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 97.2% |
| | same polarity (positive vs NOT) | 97.2% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 72.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 65.3% · 35.7% · 34.3% |
| | section precision · recall · Jaccard | 100.0% · 67.3% · 67.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 11 (0.0%) |
| | extracted terms with no gold equivalent | 7 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-ACC-01 | covered | C8 (PARK-ACCES-01) | MUST NOT | MUST | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C1 (PARK-NO-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-03 | C2 (PARK-NO-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C3 (PARK-NO-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C4 (PARK-NO-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C4 (PARK-NO-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-07 | C4 (PARK-NO-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C5 (PARK-NO-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-09 | C5 (PARK-NO-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C5 (PARK-NO-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C6 (PARK-NO-06) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (11)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-RS-02 | C14 (STOP-ROADSIDE-01) | 11.44, 11.46, 29.173 | 11.45 | 50.0% |
| PARK-RS-03 | C14 (STOP-ROADSIDE-01) | 11.44, 11.47, 29.177 | 11.45 | 50.0% |
| PARK-RS-06 | C14 (STOP-ROADSIDE-01) | 11.44, 11.48, 29.181 | 11.45 | 50.0% |
| PARK-RS-07 | C14 (STOP-ROADSIDE-01) | 11.49, 29.183 | 11.45 | 50.0% |
| PARK-RS-08 | C14 (STOP-ROADSIDE-01) | 11.49, 29.183 | 11.45 | 50.0% |
| PARK-RS-09 | C14 (STOP-ROADSIDE-01) | 11.49, 29.183 | 11.45 | 50.0% |
| PARK-RS-12 | C14 (STOP-ROADSIDE-01) | 11.44, 11.47, 29.175 | 11.45 | 50.0% |
| PARK-OUT-03 | C15 (STOP-ROADSIDE-02) | 11.51, 11.53, 29.189 | 11.52 | 50.0% |
| PARK-OUT-04 | C15 (STOP-ROADSIDE-02) | 11.51, 11.54, 29.191 | 11.52 | 50.0% |
| PARK-OUT-05 | C15 (STOP-ROADSIDE-02) | 11.51, 11.55, 29.193, 29.258 | 11.52 | 33.3% |
| PARK-OUT-06 | C15 (STOP-ROADSIDE-02) | 11.51, 11.56, 29.195 | 11.52 | 50.0% |

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-NO-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C6 (PARK-NO-06) | get in the way of | (none) |
| PARK-DOOR-01 | C7 (PARK-NO-07) | endanger any other person or vehicle; interfere with traffic | dangerous |
| PARK-DOOR-02 | C10 (PARK-PARALLEL-01) | extra precautions | (none) |
| PARK-PAR-04 | C10 (PARK-PARALLEL-01) | about | (none) |
| PARK-PAR-06 | C10 (PARK-PARALLEL-01) | about a metre | (none) |
| PARK-PAR-08 | C10 (PARK-PARALLEL-01) | slowly; carefully | (none) |
| PARK-SEC-01 | C10 (PARK-PARALLEL-01) | properly | (none) |
| PARK-RS-01 | C14 (STOP-ROADSIDE-01) | the way is clear | (none) |
| PARK-RS-03 | C14 (STOP-ROADSIDE-01) | not more than about 30 centimetres | (none) |
| PARK-RS-09 | C14 (STOP-ROADSIDE-01) | in the appropriate direction; on a hill | (none) |
| PARK-RS-12 | C14 (STOP-ROADSIDE-01) | steadily | (none) |
| PARK-OUT-05 | C15 (STOP-ROADSIDE-02) | smoothly; moderately; light traffic; normal traffic speed | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-DOOR-01 | C7 (PARK-NO-07) | Three demerit points (improper opening of a vehicle door). |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| PUBLIC ENTRANCE | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| LEVEL RAILWAY CROSSING | (no gold equivalent) |
| BUS BAY | (no gold equivalent) |
