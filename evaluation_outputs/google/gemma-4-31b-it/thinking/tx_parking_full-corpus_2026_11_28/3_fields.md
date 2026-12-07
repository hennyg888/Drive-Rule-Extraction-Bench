# Field agreement: tx_parking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 35 of 59 (23 covered, 12 partial), 42 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 59.5% |
| | same polarity (positive vs NOT) | 73.8% |
| | same strength (MUST > SHOULD > MAY) | 69.0% |
| | stronger · weaker · not a valid modal | 0 · 13 · 0 |
| | differing pairs that stage 2 judged covered · partial | 9 · 8 |
| force | exact | 26.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 95.7% · 64.0% · 60.7% |
| | section precision · recall · Jaccard | 100.0% · 88.6% · 88.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 11.1% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 3 of 9 (33.3%) |
| | extracted terms with no gold equivalent | 13 of 16 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (17)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | partial (condition) | C30 (PARK-PROC-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C30 (PARK-PROC-01) | MUST NOT | MUST | same |
| PARK-NPSS-01 | covered | C9 (PARK-STOP-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-02 | covered | C9 (PARK-STOP-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-03 | covered | C9 (PARK-STOP-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-04 | covered | C9 (PARK-STOP-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-05 | covered | C9 (PARK-STOP-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-06 | covered | C9 (PARK-STOP-09) | MUST NOT | MAY | weaker |
| PARK-NPSS-08 | covered | C9 (PARK-STOP-09) | MUST NOT | MAY | weaker |
| PARK-HWY-02 | partial (strength) | C25 (PARK-COND-02) | MUST | SHOULD | weaker |
| PARK-HWY-03 | partial (strength) | C26 (PARK-COND-03) | MUST | SHOULD | weaker |
| PARK-HWY-04 | partial (strength) | C27 (PARK-COND-04) | MUST | SHOULD | weaker |
| PARK-HWY-05 | partial (strength) | C28 (PARK-COND-05) | MUST | SHOULD | weaker |
| PARK-DIS-01 | partial (action) | C18 (PARK-DISA-01) | MUST NOT | MUST | same |
| PARK-DIS-03 | covered | C19 (PARK-DISA-02) | MUST NOT | MUST | same |
| PARK-LEAVE-01 | partial (strength) | C36 (PARK-PROC-07) | MUST | SHOULD | weaker |
| PARK-LEAVE-03 | partial (strength) | C36 (PARK-PROC-07) | MUST | SHOULD | weaker |

## Force differences (31)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-01 | C9 (PARK-STOP-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-02 | C2 (PARK-STOP-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C9 (PARK-STOP-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-03 | C3 (PARK-STOP-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C9 (PARK-STOP-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-04 | C4 (PARK-STOP-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C9 (PARK-STOP-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-05 | C5 (PARK-STOP-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C9 (PARK-STOP-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-06 | C6 (PARK-STOP-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C9 (PARK-STOP-09) | INSTRUCTION | PERMISSION |
| PARK-NPSS-07 | C7 (PARK-STOP-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-08 | C9 (PARK-STOP-09) | REQUIREMENT | PERMISSION |
| PARK-NPS-01 | C10 (PARK-STAND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C11 (PARK-STAND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C12 (PARK-STAND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C13 (PARK-STAND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C14 (PARK-STAND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C16 (PARK-ONLY-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C24 (PARK-COND-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C25 (PARK-COND-02) | INSTRUCTION | ADVICE |
| PARK-HWY-03 | C26 (PARK-COND-03) | INSTRUCTION | ADVICE |
| PARK-HWY-04 | C27 (PARK-COND-04) | INSTRUCTION | ADVICE |
| PARK-HWY-05 | C28 (PARK-COND-05) | INSTRUCTION | ADVICE |
| PARK-DIS-05 | C23 (PARK-DISA-06) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-02 | C33 (PARK-PROC-04) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-03 | C34 (PARK-PROC-05) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-04 | C35 (PARK-PROC-06) | INSTRUCTION | REQUIREMENT |
| PARK-LEAVE-01 | C36 (PARK-PROC-07) | INSTRUCTION | ADVICE |
| PARK-LEAVE-03 | C36 (PARK-PROC-07) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C30 (PARK-PROC-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-STOP-01), C9 (PARK-STOP-09) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-STOP-02), C9 (PARK-STOP-09) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-STOP-03), C9 (PARK-STOP-09) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-STOP-04), C9 (PARK-STOP-09) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-STOP-05), C9 (PARK-STOP-09) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-STOP-06), C9 (PARK-STOP-09) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-STOP-08), C9 (PARK-STOP-09) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| SIDEWALK | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| INTERSECTION | (no gold equivalent) |
| SAFETY ZONE | (no gold equivalent) |
| STREET EXCAVATION | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| HIGHWAY TUNNEL | (no gold equivalent) |
| RAILROAD TRACK | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| FIRE STATION | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| STRIPED AREA | (no gold equivalent) |
| GRADE | (no gold equivalent) |
| URBAN AREA | (no gold equivalent) |
| DRIVER | DRIVER |
