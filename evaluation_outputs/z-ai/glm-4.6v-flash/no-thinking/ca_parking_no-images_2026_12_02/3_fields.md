# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 18 of 64 (15 covered, 3 partial), 18 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 83.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 94.4% |
| evidence | block precision · recall · Jaccard | 88.9% · 41.9% · 41.9% |
| | section precision · recall · Jaccard | 88.9% · 86.1% · 86.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 6 (0.0%) |
| | extracted terms with no gold equivalent | 2 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-CURB-04 | C20 (PARK-ALLOWED-01) | REQUIREMENT | INSTRUCTION |
| PARK-CURB-06 | C17 (PARK-ILLEGAL-17) | INSTRUCTION | REQUIREMENT |
| PARK-NOSTP-03 | C2 (PARK-ILLEGAL-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-GEN-02 | C16 (PARK-ILLEGAL-16) | 10.103 | 13.103 | 0.0% |
| PARK-NOSTP-03 | C2 (PARK-ILLEGAL-02) | 12.140 | 11.42 | 0.0% |

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-CURB-04 | C20 (PARK-ALLOWED-01) | usually | (none) |
| PARK-PROH-13 | C13 (PARK-ILLEGAL-13) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| NO ZONE | (no gold equivalent) |
| SLOW-MOVING VEHICLE | (no gold equivalent) |
