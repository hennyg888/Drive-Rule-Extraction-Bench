# Field agreement: tx_parking_full-corpus_2026_11_30

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_parking_full-corpus_2026_11_30.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 36 of 59 (32 covered, 4 partial), 44 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 72.7% |
| | same polarity (positive vs NOT) | 77.3% |
| | same strength (MUST > SHOULD > MAY) | 79.5% |
| | stronger · weaker · not a valid modal | 0 · 9 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 2 |
| force | exact | 45.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.7% · 84.2% · 81.9% |
| | section precision · recall · Jaccard | 100.0% · 90.3% · 90.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 11.1% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 1 of 9 (11.1%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-01 | partial (strength) | C2 (PARK-GEN-02) | MUST | SHOULD | weaker |
| PARK-GEN-02 | covered | C1 (PARK-GEN-01) | MUST NOT | MUST | same |
| PARK-NPSS-01 | covered | C11 (PARK-NOPRS-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-02 | covered | C11 (PARK-NOPRS-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-03 | covered | C11 (PARK-NOPRS-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-04 | covered | C11 (PARK-NOPRS-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-05 | covered | C11 (PARK-NOPRS-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-06 | covered | C11 (PARK-NOPRS-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-08 | covered | C11 (PARK-NOPRS-09) | MUST NOT | MAY | weaker |
| PARK-PAR-05 | covered | C32 (PARK-PARL-01) | MUST | MUST NOT | same |
| PARK-HILL-01 | covered | C31 (PARK-UNATT-02) | MUST | MUST NOT | same |
| PARK-LEAVE-01 | partial (strength) | C37 (PARK-LEAVE-01) | MUST | SHOULD | weaker |

## Force differences (24)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C2 (PARK-GEN-02) | INSTRUCTION | ADVICE |
| PARK-GEN-02 | C1 (PARK-GEN-01) | REQUIREMENT | INSTRUCTION |
| PARK-NPSS-01 | C3 (PARK-NOPRS-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-01 | C11 (PARK-NOPRS-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-02 | C4 (PARK-NOPRS-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C11 (PARK-NOPRS-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-03 | C5 (PARK-NOPRS-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C11 (PARK-NOPRS-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-04 | C6 (PARK-NOPRS-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C11 (PARK-NOPRS-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-05 | C7 (PARK-NOPRS-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C11 (PARK-NOPRS-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-06 | C8 (PARK-NOPRS-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C11 (PARK-NOPRS-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-07 | C9 (PARK-NOPRS-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-08 | C11 (PARK-NOPRS-09) | REQUIREMENT | PERMISSION |
| PARK-NPS-01 | C12 (PARK-NOPST-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C13 (PARK-NOPST-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C14 (PARK-NOPST-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C15 (PARK-NOPST-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C16 (PARK-NOPST-05) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C18 (PARK-NOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C29 (PARK-DIS-06) | INSTRUCTION | REQUIREMENT |
| PARK-LEAVE-01 | C37 (PARK-LEAVE-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C30 (PARK-UNATT-01) | similar device | (none) |
| PARK-NPSS-01 | C3 (PARK-NOPRS-01), C11 (PARK-NOPRS-09) | or the like | (none) |
| PARK-NPSS-02 | C4 (PARK-NOPRS-02), C11 (PARK-NOPRS-09) | or the like | (none) |
| PARK-NPSS-03 | C5 (PARK-NOPRS-03), C11 (PARK-NOPRS-09) | or the like | (none) |
| PARK-NPSS-04 | C6 (PARK-NOPRS-04), C11 (PARK-NOPRS-09) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C7 (PARK-NOPRS-05), C11 (PARK-NOPRS-09) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C8 (PARK-NOPRS-06), C11 (PARK-NOPRS-09) | or the like | (none) |
| PARK-NPSS-08 | C10 (PARK-NOPRS-08), C11 (PARK-NOPRS-09) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
