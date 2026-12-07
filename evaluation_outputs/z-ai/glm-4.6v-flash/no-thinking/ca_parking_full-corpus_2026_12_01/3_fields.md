# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 15 of 64 (11 covered, 4 partial), 15 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 86.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 86.7% · 38.6% · 38.6% |
| | section precision · recall · Jaccard | 86.7% · 80.0% · 80.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 6 (33.3%) |
| | extracted terms with no gold equivalent | 6 of 8 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-CURB-05 | C1 (PARK-ILLEGAL-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C1 (PARK-ILLEGAL-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-CURB-05 | C1 (PARK-ILLEGAL-01) | 11.28, 11.29, 11.33 | 11.41 | 0.0% |
| PARK-CURB-07 | C1 (PARK-ILLEGAL-01) | 11.28, 11.29, 11.33 | 11.41 | 0.0% |

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-PROH-13 | C13 (PARK-ILLEGAL-13) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| NO PARKING ZONE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| FIRE HYDRANT | (no gold equivalent) |
| FIRE STATION DRIVEWAY | (no gold equivalent) |
| BUS LANE | (no gold equivalent) |
| DISABLED PARKING SPACE | (no gold equivalent) |
| ZERO-EMISSION VEHICLE SPOT | (no gold equivalent) |
