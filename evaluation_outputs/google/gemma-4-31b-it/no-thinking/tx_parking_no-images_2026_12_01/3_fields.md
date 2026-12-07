# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 29 of 59 (27 covered, 2 partial), 36 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.0% |
| | same polarity (positive vs NOT) | 75.0% |
| | same strength (MUST > SHOULD > MAY) | 80.6% |
| | stronger · weaker · not a valid modal | 0 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 1 |
| force | exact | 30.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 96.5% · 78.5% · 78.5% |
| | section precision · recall · Jaccard | 100.0% · 87.9% · 87.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 11.1% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-03 | covered | C26 (PARK-UNAT-01) | MUST NOT | MUST | same |
| PARK-NPSS-01 | covered | C30 (PARK-GEN-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-02 | covered | C30 (PARK-GEN-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-03 | covered | C30 (PARK-GEN-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-04 | covered | C30 (PARK-GEN-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-05 | covered | C30 (PARK-GEN-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-06 | covered | C30 (PARK-GEN-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-08 | covered | C30 (PARK-GEN-01) | MUST NOT | MAY | weaker |
| PARK-PAR-08 | partial (action) | C28 (PARK-PARA-01) | MUST | MUST NOT | same |

## Force differences (25)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROH-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-01 | C30 (PARK-GEN-01) | INSTRUCTION | PERMISSION |
| PARK-NPSS-02 | C2 (PARK-PROH-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C30 (PARK-GEN-01) | INSTRUCTION | PERMISSION |
| PARK-NPSS-03 | C3 (PARK-PROH-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C30 (PARK-GEN-01) | INSTRUCTION | PERMISSION |
| PARK-NPSS-04 | C4 (PARK-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C30 (PARK-GEN-01) | INSTRUCTION | PERMISSION |
| PARK-NPSS-05 | C5 (PARK-PROH-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C30 (PARK-GEN-01) | INSTRUCTION | PERMISSION |
| PARK-NPSS-06 | C6 (PARK-PROH-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C30 (PARK-GEN-01) | INSTRUCTION | PERMISSION |
| PARK-NPSS-07 | C7 (PARK-PROH-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-08 | C30 (PARK-GEN-01) | REQUIREMENT | PERMISSION |
| PARK-NPS-01 | C9 (PARK-PROH-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARK-PROH-10) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARK-PROH-11) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-PROH-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARK-PROH-13) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARK-PROH-15) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C17 (PARK-HIGH-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C18 (PARK-HIGH-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C19 (PARK-HIGH-03) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C20 (PARK-HIGH-04) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C25 (PARK-DISA-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-DIS-02 | C21 (PARK-DISA-01) | 8.38 | 8.31, 8.33 | 100.0% |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C26 (PARK-UNAT-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-PROH-01), C30 (PARK-GEN-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-PROH-02), C30 (PARK-GEN-01) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-PROH-03), C30 (PARK-GEN-01) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-PROH-04), C30 (PARK-GEN-01) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-PROH-05), C30 (PARK-GEN-01) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-PROH-06), C30 (PARK-GEN-01) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-PROH-08), C30 (PARK-GEN-01) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | PARK |
| STOP | STOP |
| STAND | STAND |
