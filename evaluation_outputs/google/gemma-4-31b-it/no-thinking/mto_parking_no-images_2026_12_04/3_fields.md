# Field agreement: mto_parking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 19 of 90 (16 covered, 3 partial), 19 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 31.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.4% · 58.8% · 57.9% |
| | section precision · recall · Jaccard | 100.0% · 87.7% · 87.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 25.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 3 of 11 (27.3%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-03 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C3 (PARK-GEN-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C5 (PARK-GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-07 | C6 (PARK-GEN-06) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C7 (PARK-GEN-07) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-09 | C8 (PARK-GEN-08) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C9 (PARK-GEN-09) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C10 (PARK-GEN-10) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C12 (PARK-PARA-01) | INSTRUCTION | REQUIREMENT |
| PARK-SEC-01 | C17 (PARK-HILL-04) | INSTRUCTION | REQUIREMENT |
| PARK-RS-05 | C19 (PARK-STOP-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-GEN-02) | clear view; on a curve; on a hill | (none) |
| PARK-SEC-01 | C17 (PARK-HILL-04) | properly | (none) |
| PARK-RS-03 | C18 (PARK-STOP-01) | not more than about 30 centimetres | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TRAVELLED PART OF THE ROAD | TRAVELLED PART OF THE ROAD |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
