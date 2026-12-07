# Field agreement: tx_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 55 of 59 (44 covered, 11 partial), 56 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 78.6% |
| | same polarity (positive vs NOT) | 92.9% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 0 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 8 |
| force | exact | 85.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.2% |
| evidence | block precision · recall · Jaccard | 91.2% · 90.0% · 81.5% |
| | section precision · recall · Jaccard | 93.0% · 98.2% · 91.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 42.2% · 46.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 3 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C31 (PARK-SEC-02) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C30 (PARK-SEC-01) | MUST NOT | MUST | same |
| PARK-GEN-04 | covered | C34 (PARK-SEC-05) | MUST | MUST NOT | same |
| PARK-NPSS-01 | partial (strength) | C1 (PARK-STOP-01) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-02 | partial (strength) | C2 (PARK-STOP-02) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-03 | partial (strength) | C3 (PARK-STOP-03) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-04 | partial (strength) | C4 (PARK-STOP-04) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-05 | partial (strength) | C5 (PARK-STOP-05) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-06 | partial (strength) | C6 (PARK-STOP-06) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-09 | partial (strength) | C18 (PARK-HWY-01) | MUST NOT | SHOULD NOT | weaker |
| PARK-PAR-08 | covered | C42 (PARK-PARA-08) | MUST | MUST NOT | same |
| PARK-BIKE-01 | partial (strength) | C52 (PARK-BIKE-01) | MAY | MAY ONLY | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-STOP-01) | INSTRUCTION | ADVICE |
| PARK-NPSS-02 | C2 (PARK-STOP-02) | INSTRUCTION | ADVICE |
| PARK-NPSS-03 | C3 (PARK-STOP-03) | INSTRUCTION | ADVICE |
| PARK-NPSS-04 | C4 (PARK-STOP-04) | INSTRUCTION | ADVICE |
| PARK-NPSS-05 | C5 (PARK-STOP-05) | INSTRUCTION | ADVICE |
| PARK-NPSS-06 | C6 (PARK-STOP-06) | INSTRUCTION | ADVICE |
| PARK-NPSS-09 | C18 (PARK-HWY-01) | REQUIREMENT | ADVICE |
| PARK-PAR-08 | C42 (PARK-PARA-08) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C30 (PARK-SEC-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-STOP-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-STOP-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-STOP-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-STOP-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-STOP-05) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C6 (PARK-STOP-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-STOP-08) | or the like | (none) |
| PARK-NP-04 | C16 (PARK-ONLY-02) | interferes with | would interfere |
| PARK-ENF-01 | C67 (PARK-POLO-01) | slow down; safely | as far right of the main traffic lane as possible; nearby well-lighted; high-volume traffic |
| PARK-BIKE-02 | C53 (PARK-BIKE-02) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| PARALLEL PARKING | PARALLEL PARKING |
| PARKING PLACARD | (no gold equivalent) |
| HAZARD FLASHERS | (no gold equivalent) |
