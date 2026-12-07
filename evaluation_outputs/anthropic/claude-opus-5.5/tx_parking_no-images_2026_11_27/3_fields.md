# Field agreement: tx_parking_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_parking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 55 of 59 (43 covered, 12 partial), 59 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.2% |
| | same polarity (positive vs NOT) | 93.2% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 1 |
| force | exact | 94.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 95.5% · 88.8% · 84.4% |
| | section precision · recall · Jaccard | 96.4% · 98.2% · 94.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 38.2% · 62.5% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 7 of 9 (77.8%) |
| | extracted terms with no gold equivalent | 0 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C4 (PARK-GEN-04) | MUST NOT | MUST | same |
| PARK-GEN-02 | covered | C1 (PARK-GEN-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C3 (PARK-GEN-03) | MUST NOT | MUST | same |
| PARK-PAR-08 | partial (action) | C58 (PARK-PARA-08) | MUST | MUST NOT | same |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-02 | C1 (PARK-GEN-01) | REQUIREMENT | INSTRUCTION |
| PARK-NPSS-07 | C19 (PARK-NOSTOP-07) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-08 | C58 (PARK-PARA-08) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C3 (PARK-GEN-03) | similar device | (none) |
| PARK-NPSS-01 | C13 (PARK-NOSTOP-01) | or the like | (none) |
| PARK-NPSS-02 | C14 (PARK-NOSTOP-02) | or the like | (none) |
| PARK-NPSS-03 | C15 (PARK-NOSTOP-03) | or the like | (none) |
| PARK-NPSS-04 | C16 (PARK-NOSTOP-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C17 (PARK-NOSTOP-05) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C18 (PARK-NOSTOP-06) | or the like | (none) |
| PARK-NPSS-08 | C20 (PARK-NOSTOP-08) | or the like | (none) |
| PARK-PAR-01 | C51 (PARK-PARA-01), C53 (PARK-PARA-03) | large enough for the car | (none) |
| PARK-PAR-03 | C54 (PARK-PARA-04) | will not interfere with oncoming traffic | slowly |
| PARK-ENF-01 | C44 (PARK-HWY-12) | slow down; safely; as far to the right of the main traffic lane as possible | nearby; well-lighted; high volume traffic |
| PARK-BIKE-02 | C61 (PARK-BIKE-02) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PARK | PARK |
| STAND | STAND |
| STOP | STOP |
| HIGHWAY | HIGHWAY |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
