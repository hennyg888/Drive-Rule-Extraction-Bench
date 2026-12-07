# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 29 of 59 (20 covered, 9 partial), 29 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 96.5% |
| | same polarity (positive vs NOT) | 96.5% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 48.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 94.8% · 63.5% · 61.8% |
| | section precision · recall · Jaccard | 100.0% · 87.9% · 87.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 1 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C1 (PKNG-GEN-01) | MUST NOT | MUST | same |

## Force differences (15)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-02 | C1 (PKNG-GEN-01) | REQUIREMENT | INSTRUCTION |
| PARK-NPSS-01 | C2 (PKNG-PROH-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C3 (PKNG-PROH-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C4 (PKNG-PROH-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C5 (PKNG-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C6 (PKNG-PROH-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C7 (PKNG-PROH-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C8 (PKNG-PROH-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C10 (PKNG-PROH-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C11 (PKNG-PROH-10) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C12 (PKNG-PROH-11) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C13 (PKNG-PROH-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C14 (PKNG-PROH-13) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C16 (PKNG-PROH-15) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C29 (PKNG-DISB-06) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-DIS-02 | C24 (PKNG-DISB-01) | 8.38 | 8.31, 8.33 | 100.0% |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C22 (PKNG-RULE-05) | similar device | (none) |
| PARK-NPSS-01 | C2 (PKNG-PROH-01) | or the like | (none) |
| PARK-NPSS-02 | C3 (PKNG-PROH-02) | or the like | (none) |
| PARK-NPSS-03 | C4 (PKNG-PROH-03) | or the like | (none) |
| PARK-NPSS-04 | C5 (PKNG-PROH-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C6 (PKNG-PROH-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C7 (PKNG-PROH-06) | or the like | (none) |
| PARK-NPSS-08 | C9 (PKNG-PROH-08) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | PARK |
| STOP | STOP |
| STAND | STAND |
| DRIVER | DRIVER |
| URBAN AREA | (no gold equivalent) |
