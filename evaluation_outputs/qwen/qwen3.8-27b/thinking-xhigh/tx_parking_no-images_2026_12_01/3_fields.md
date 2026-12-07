# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 36 of 59 (22 covered, 14 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 62.2% |
| | same polarity (positive vs NOT) | 91.9% |
| | same strength (MUST > SHOULD > MAY) | 70.3% |
| | stronger · weaker · not a valid modal | 0 · 11 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 11 |
| force | exact | 62.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 94.9% · 80.8% · 78.5% |
| | section precision · recall · Jaccard | 98.6% · 91.7% · 90.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 27.3% · 44.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 3 of 9 (33.3%) |
| | extracted terms with no gold equivalent | 2 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C1 (PARK-GEN-01) | MUST NOT | MUST | same |
| PARK-GEN-02 | covered | C28 (PARK-UNAT-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C28 (PARK-UNAT-01) | MUST NOT | MUST | same |
| PARK-NPSS-01 | partial (strength) | C2 (PARK-ALL3-01) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-02 | partial (strength) | C3 (PARK-ALL3-02) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-03 | partial (strength) | C4 (PARK-ALL3-03) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-04 | partial (strength) | C5 (PARK-ALL3-04) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-05 | partial (strength) | C6 (PARK-ALL3-05) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-06 | partial (strength) | C7 (PARK-ALL3-06) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-07 | partial (strength) | C8 (PARK-ALL3-07) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-08 | partial (strength) | C9 (PARK-ALL3-08) | MUST NOT | SHOULD NOT | weaker |
| PARK-LEAVE-01 | partial (strength) | C31 (PARK-LEAV-01) | MUST | SHOULD | weaker |
| PARK-LEAVE-02 | partial (strength) | C31 (PARK-LEAV-01) | MUST | SHOULD | weaker |
| PARK-LEAVE-03 | partial (strength) | C31 (PARK-LEAV-01) | MUST | SHOULD | weaker |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-02 | C1 (PARK-GEN-01) | REQUIREMENT | INSTRUCTION |
| PARK-NPSS-01 | C2 (PARK-ALL3-01) | INSTRUCTION | ADVICE |
| PARK-NPSS-02 | C3 (PARK-ALL3-02) | INSTRUCTION | ADVICE |
| PARK-NPSS-03 | C4 (PARK-ALL3-03) | INSTRUCTION | ADVICE |
| PARK-NPSS-04 | C5 (PARK-ALL3-04) | INSTRUCTION | ADVICE |
| PARK-NPSS-05 | C6 (PARK-ALL3-05) | INSTRUCTION | ADVICE |
| PARK-NPSS-06 | C7 (PARK-ALL3-06) | INSTRUCTION | ADVICE |
| PARK-NPSS-07 | C8 (PARK-ALL3-07) | INSTRUCTION | ADVICE |
| PARK-NPSS-08 | C9 (PARK-ALL3-08) | REQUIREMENT | ADVICE |
| PARK-NPS-06 | C15 (PARK-PARS-06) | REQUIREMENT | INSTRUCTION |
| PARK-NP-02 | C17 (PARK-PARK-02) | REQUIREMENT | INSTRUCTION |
| PARK-LEAVE-01 | C31 (PARK-LEAV-01) | INSTRUCTION | ADVICE |
| PARK-LEAVE-02 | C31 (PARK-LEAV-01) | INSTRUCTION | ADVICE |
| PARK-LEAVE-03 | C31 (PARK-LEAV-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-DIS-02 | C23 (PARK-DISB-01) | 8.38 | 6.122, 8.31, 8.33 | 100.0% |

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C28 (PARK-UNAT-01) | similar device | (none) |
| PARK-NPSS-01 | C2 (PARK-ALL3-01) | or the like | (none) |
| PARK-NPSS-02 | C3 (PARK-ALL3-02) | or the like | (none) |
| PARK-NPSS-03 | C4 (PARK-ALL3-03) | or the like | (none) |
| PARK-NPSS-04 | C5 (PARK-ALL3-04) | or the like | safety zone |
| PARK-NPSS-05 | C6 (PARK-ALL3-05) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C7 (PARK-ALL3-06) | or the like | other elevated structure |
| PARK-NPSS-08 | C9 (PARK-ALL3-08) | or the like | (none) |
| PARK-NP-04 | C32 (PARK-OTHR-01) | interferes with | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| DISABLED LICENSE PLATE | (no gold equivalent) |
| WINDSHIELD IDENTIFICATION CARD | (no gold equivalent) |
