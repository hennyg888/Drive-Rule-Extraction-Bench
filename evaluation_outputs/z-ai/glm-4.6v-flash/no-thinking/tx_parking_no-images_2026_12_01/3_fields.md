# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 22 of 59 (8 covered, 14 partial), 22 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.9% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 36.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 0.0% |
| | same head term (after vocabulary mapping) | 0.0% |
| | whole actor | 0.0% |
| evidence | block precision · recall · Jaccard | 95.5% · 45.5% · 45.5% |
| | section precision · recall · Jaccard | 100.0% · 84.1% · 84.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 9 (22.2%) |
| | extracted terms with no gold equivalent | 14 of 16 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-04 | covered | C19 (PARK-NO-PARK-19) | MUST | MUST NOT | same |
| PARK-HILL-01 | partial (exception) | C19 (PARK-NO-PARK-19) | MUST | MUST NOT | same |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-NO-PARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-NO-PARK-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-NO-PARK-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARK-NO-PARK-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARK-NO-PARK-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARK-NO-PARK-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C7 (PARK-NO-PARK-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARK-NO-PARK-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARK-NO-PARK-10) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARK-NO-PARK-11) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-NO-PARK-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARK-NO-PARK-13) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARK-NO-PARK-15) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C17 (PARK-NO-PARK-17) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (22)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-GEN-02 | C19 (PARK-NO-PARK-19) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-GEN-03 | C19 (PARK-NO-PARK-19) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-GEN-04 | C19 (PARK-NO-PARK-19) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-01 | C1 (PARK-NO-PARK-01) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-02 | C2 (PARK-NO-PARK-02) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-03 | C3 (PARK-NO-PARK-03) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-04 | C4 (PARK-NO-PARK-04) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-05 | C5 (PARK-NO-PARK-05) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-06 | C6 (PARK-NO-PARK-06) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-07 | C7 (PARK-NO-PARK-07) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPSS-08 | C8 (PARK-NO-PARK-08) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPS-01 | C9 (PARK-NO-PARK-09) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPS-02 | C10 (PARK-NO-PARK-10) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPS-03 | C11 (PARK-NO-PARK-11) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPS-04 | C12 (PARK-NO-PARK-12) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPS-05 | C13 (PARK-NO-PARK-13) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NPS-06 | C14 (PARK-NO-PARK-14) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NP-01 | C15 (PARK-NO-PARK-15) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-NP-02 | C16 (PARK-NO-PARK-16) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-DIS-01 | C18 (PARK-NO-PARK-18) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-DIS-05 | C17 (PARK-NO-PARK-17) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |
| PARK-HILL-01 | C19 (PARK-NO-PARK-19) | DRIVER | DRIVER OF A VEHICLE | no (DRIVER vs DRIVER OF) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-GEN-04 | C19 (PARK-NO-PARK-19) | 8.43 | 8.42 | 100.0% |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C19 (PARK-NO-PARK-19) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-NO-PARK-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-NO-PARK-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-NO-PARK-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-NO-PARK-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-NO-PARK-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-NO-PARK-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-NO-PARK-08) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| SAFETY ZONE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| FIRE HYDRANT | (no gold equivalent) |
| CROSSWALK AT AN INTERSECTION | (no gold equivalent) |
| FLASHING SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| FIRE STATION DRIVEWAY | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| PRIVATE ROAD OR DRIVEWAY | (no gold equivalent) |
| BRIDGE OR ELEVATED STRUCTURE | (no gold equivalent) |
| HIGHWAY TUNNEL | (no gold equivalent) |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| STRIPED AREA | (no gold equivalent) |
| UNATTENDED VEHICLE | (no gold equivalent) |
