# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 25 of 59 (15 covered, 10 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 96.2% |
| | same polarity (positive vs NOT) | 96.2% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 34.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 51.0% · 51.0% |
| | section precision · recall · Jaccard | 100.0% · 86.0% · 86.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 11.1% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 2 of 9 (22.2%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-DIS-01 | partial (exception) | C22 (PARK-DISABLED-02) | MUST NOT | MUST | same |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROHIB-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-PROHIB-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-PROHIB-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARK-PROHIB-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARK-PROHIB-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARK-PROHIB-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C7 (PARK-PROHIB-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARK-PROHIB-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARK-DIST-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARK-DIST-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-DIST-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARK-DIST-04) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARK-DIST-05) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C17 (PARK-RURAL-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C18 (PARK-RURAL-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C19 (PARK-RURAL-03) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C20 (PARK-RURAL-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C23 (PARK-UNATT-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-PROHIB-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-PROHIB-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-PROHIB-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-PROHIB-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-PROHIB-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-PROHIB-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-PROHIB-08) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
