# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_parking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 27 of 59 (17 covered, 10 partial), 27 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 96.3% |
| | same polarity (positive vs NOT) | 96.3% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 33.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 54.0% · 54.0% |
| | section precision · recall · Jaccard | 100.0% · 88.9% · 88.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 11.1% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 2 of 9 (22.2%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-03 | covered | C26 (PARK-UNATTENDED-01) | MUST NOT | MUST | same |

## Force differences (18)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROHIBIT-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-PROHIBIT-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-PROHIBIT-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARK-PROHIBIT-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARK-PROHIBIT-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARK-PROHIBIT-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C7 (PARK-PROHIBIT-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARK-PARKSTAND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARK-PARKSTAND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARK-PARKSTAND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-PARKSTAND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARK-PARKSTAND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARK-PARKONLY-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C17 (PARK-OUTSIDE-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C18 (PARK-OUTSIDE-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C19 (PARK-OUTSIDE-03) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C20 (PARK-OUTSIDE-04) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C25 (PARK-DISABLED-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C26 (PARK-UNATTENDED-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-PROHIBIT-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-PROHIBIT-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-PROHIBIT-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-PROHIBIT-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-PROHIBIT-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-PROHIBIT-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-PROHIBIT-08) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
