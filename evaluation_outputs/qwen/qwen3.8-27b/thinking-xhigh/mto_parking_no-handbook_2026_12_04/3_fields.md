# Field agreement: mto_parking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 15 of 90 (3 covered, 12 partial), 19 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.5% |
| | same polarity (positive vs NOT) | 94.7% |
| | same strength (MUST > SHOULD > MAY) | 94.7% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 57.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 21 of 23 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-11 | partial (condition) | C1 (PARK-GEN-01) | MUST NOT | MUST | same |
| PARK-LOC-17 | partial (strength) | C11 (PARK-LOC-08) | SHOULD NOT | MUST NOT | stronger |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-04 | C4 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C7 (PARK-LOC-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C10 (PARK-LOC-07) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C16 (PARK-DIST-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C6 (PARK-LOC-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-17 | C11 (PARK-LOC-08) | ADVICE | REQUIREMENT |
| PARK-PAR-02 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-11 | C1 (PARK-GEN-01) | get in the way of | on the side of the road; without obstructing traffic |
| PARK-SEC-01 | C31 (PARK-LEAVE-01), C33 (PARK-LEAVE-03) | properly | park or in reverse or first gear |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| MARKED PARKING SPACE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| INTERSECTION | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| CURB | (no gold equivalent) |
| DRIVEWAY | (no gold equivalent) |
| ALLEY | (no gold equivalent) |
| SHOULDER | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
| NO PARKING SIGN | (no gold equivalent) |
| NO STANDING SIGN | (no gold equivalent) |
| NO STOPPING SIGN | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| DOWNHILL GRADE | (no gold equivalent) |
| UPHILL GRADE | (no gold equivalent) |
| HILL | (no gold equivalent) |
| PARKING TIME LIMIT SIGN | (no gold equivalent) |
| DISABLED PARKING SPACE | (no gold equivalent) |
