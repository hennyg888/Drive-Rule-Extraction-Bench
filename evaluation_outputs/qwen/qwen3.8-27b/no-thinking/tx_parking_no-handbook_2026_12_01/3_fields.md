# Field agreement: tx_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 11 of 59 (4 covered, 7 partial), 11 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.9% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 63.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 2 of 6 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | partial (condition) | C15 (PKNG-HILL-01) | MUST NOT | MUST | same |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-07 | C8 (PKNG-LOC-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C7 (PKNG-LOC-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C3 (PKNG-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-03 | C15 (PKNG-HILL-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-08 | C14 (PKNG-SIGN-02) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARKING | PARK |
| STOPPING | STOP |
| STANDING | STAND |
| CURB | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| PEDESTRIAN CROSSING | CROSSWALK |
