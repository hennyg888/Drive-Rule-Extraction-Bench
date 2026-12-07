# Field agreement: mto_parking_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 31 of 90 (20 covered, 11 partial), 32 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.8% |
| | same polarity (positive vs NOT) | 93.8% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 65.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 50.9% · 56.7% · 27.5% |
| | section precision · recall · Jaccard | 82.3% · 71.2% · 65.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 11 (9.1%) |
| | extracted terms with no gold equivalent | 7 of 8 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-ACC-01 | partial (exception) | C9 (PARK-PERMITTED-09) | MUST NOT | MUST | same |
| PARK-DOOR-02 | partial (action) | C8 (PARK-PROHIBITED-08) | MUST | MUST NOT | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C1 (PARK-PROHIBITED-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-03 | C2 (PARK-PROHIBITED-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C3 (PARK-PROHIBITED-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C4 (PARK-PROHIBITED-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C4 (PARK-PROHIBITED-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-07 | C4 (PARK-PROHIBITED-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C5 (PARK-PROHIBITED-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-09 | C5 (PARK-PROHIBITED-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C6 (PARK-PROHIBITED-06) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C7 (PARK-PROHIBITED-07) | INSTRUCTION | REQUIREMENT |
| PARK-DOOR-02 | C8 (PARK-PROHIBITED-08) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-PROHIBITED-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C7 (PARK-PROHIBITED-07) | get in the way of | (none) |
| PARK-DOOR-02 | C8 (PARK-PROHIBITED-08) | extra precautions | (none) |
| PARK-PAR-04 | C10 (PARK-PROCEDURE-10) | about | approximately one and one-half times longer |
| PARK-PAR-06 | C10 (PARK-PROCEDURE-10) | about a metre | approximately one and one-half times longer |
| PARK-PAR-08 | C10 (PARK-PROCEDURE-10) | slowly; carefully | approximately one and one-half times longer |
| PARK-SEC-01 | C10 (PARK-PROCEDURE-10), C11 (PARK-PROCEDURE-11) | properly | approximately one and one-half times longer |
| PARK-RS-01 | C12 (STOP-PROCEDURE-12) | the way is clear | (none) |
| PARK-RS-03 | C12 (STOP-PROCEDURE-12) | not more than about 30 centimetres | (none) |
| PARK-RS-12 | C12 (STOP-PROCEDURE-12) | steadily | (none) |
| PARK-OUT-05 | C12 (STOP-PROCEDURE-12) | smoothly; moderately; light traffic; normal traffic speed | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARKING SPACE | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| CURB | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
