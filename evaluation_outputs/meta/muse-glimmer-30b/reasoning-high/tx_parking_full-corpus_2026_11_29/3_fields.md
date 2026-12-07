# Field agreement: tx_parking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 30 of 59 (21 covered, 9 partial), 30 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.3% |
| | same polarity (positive vs NOT) | 93.3% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 91.7% · 51.6% · 47.7% |
| | section precision · recall · Jaccard | 100.0% · 88.3% · 88.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 20.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 3 of 9 (33.3%) |
| | extracted terms with no gold equivalent | 2 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-04 | covered | C27 (PARK-UNATTENDED-01) | MUST | MUST NOT | same |
| PARK-HILL-01 | partial (exception) | C27 (PARK-UNATTENDED-01) | MUST | MUST NOT | same |

## Force differences (15)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-GEN-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARK-GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARK-GEN-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C7 (PARK-GEN-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARK-PARKSTAND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARK-PARKSTAND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARK-PARKSTAND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-PARKSTAND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARK-PARKSTAND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARK-PARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C17 (PARK-OUTSIDE-01) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C26 (PARK-DISABLED-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-DIS-02 | C22 (PARK-DISABLED-01) | 8.38 | 8.31, 8.33 | 100.0% |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C27 (PARK-UNATTENDED-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-GEN-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-GEN-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-GEN-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-GEN-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-GEN-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-GEN-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-GEN-08) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| BICYCLE | (no gold equivalent) |
| CYCLIST | CYCLIST |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
