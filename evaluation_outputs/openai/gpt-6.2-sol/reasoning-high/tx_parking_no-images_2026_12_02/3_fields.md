# Field agreement: tx_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 55 of 59 (45 covered, 10 partial), 58 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.3% |
| | same polarity (positive vs NOT) | 94.8% |
| | same strength (MUST > SHOULD > MAY) | 86.2% |
| | stronger · weaker · not a valid modal | 0 · 8 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 8 |
| force | exact | 86.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 87.1% · 93.5% · 81.5% |
| | section precision · recall · Jaccard | 90.9% · 99.1% · 90.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 46.1% · 44.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 2 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C60 (PARK-UNAT-02) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C59 (PARK-UNAT-01) | MUST NOT | MUST | same |
| PARK-GEN-04 | covered | C62 (PARK-UNAT-04) | MUST | MUST NOT | same |
| PARK-NPSS-01 | partial (strength) | C3 (PARK-LOC-03) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-02 | partial (strength) | C4 (PARK-LOC-04) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-03 | partial (strength) | C5 (PARK-LOC-05) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-04 | partial (strength) | C6 (PARK-LOC-06) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-05 | partial (strength) | C7 (PARK-LOC-07) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-06 | partial (strength) | C8 (PARK-LOC-08) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-07 | covered | C9 (PARK-LOC-09) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-09 | partial (strength) | C2 (PARK-LOC-02) | MUST NOT | SHOULD NOT | weaker |
| PARK-BIKE-01 | partial (strength) | C45 (PARK-BIKE-01) | MAY | MAY ONLY | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C3 (PARK-LOC-03) | INSTRUCTION | ADVICE |
| PARK-NPSS-02 | C4 (PARK-LOC-04) | INSTRUCTION | ADVICE |
| PARK-NPSS-03 | C5 (PARK-LOC-05) | INSTRUCTION | ADVICE |
| PARK-NPSS-04 | C6 (PARK-LOC-06) | INSTRUCTION | ADVICE |
| PARK-NPSS-05 | C7 (PARK-LOC-07) | INSTRUCTION | ADVICE |
| PARK-NPSS-06 | C8 (PARK-LOC-08) | INSTRUCTION | ADVICE |
| PARK-NPSS-07 | C9 (PARK-LOC-09) | INSTRUCTION | ADVICE |
| PARK-NPSS-09 | C2 (PARK-LOC-02) | REQUIREMENT | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C59 (PARK-UNAT-01) | similar device | (none) |
| PARK-NPSS-01 | C3 (PARK-LOC-03) | or the like | (none) |
| PARK-NPSS-02 | C4 (PARK-LOC-04) | or the like | (none) |
| PARK-NPSS-03 | C5 (PARK-LOC-05) | or the like | (none) |
| PARK-NPSS-04 | C6 (PARK-LOC-06) | or the like | safety zone |
| PARK-NPSS-05 | C7 (PARK-LOC-07) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C8 (PARK-LOC-08) | or the like | (none) |
| PARK-NPSS-08 | C10 (PARK-LOC-10) | or the like | (none) |
| PARK-NP-04 | C25 (PARK-EMER-07) | interferes with | would interfere |
| PARK-ENF-01 | C78 (PARK-POL-01), C79 (PARK-POL-02) | slow down | safely; as far to the right of the main traffic lane as possible; nearby; well-lighted; high volume traffic |
| PARK-BIKE-02 | C46 (PARK-BIKE-02) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| HIGHWAY | HIGHWAY |
| PARALLEL PARKING | PARALLEL PARKING |
| HAZARD FLASHERS | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
