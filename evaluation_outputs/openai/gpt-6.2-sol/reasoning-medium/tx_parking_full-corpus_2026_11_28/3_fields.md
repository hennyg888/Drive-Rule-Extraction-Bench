# Field agreement: tx_parking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 59 of 59 (55 covered, 4 partial), 62 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.5% |
| | same polarity (positive vs NOT) | 96.8% |
| | same strength (MUST > SHOULD > MAY) | 98.4% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 96.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 77.4% · 99.2% · 77.1% |
| | section precision · recall · Jaccard | 90.4% · 99.2% · 89.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 49.0% · 53.1% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C33 (PARK-CTRL-07) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C32 (PARK-CTRL-06) | MUST NOT | MUST | same |
| PARK-BIKE-01 | partial (strength) | C81 (PARK-BIKE-01) | MAY | MAY ONLY | same |
| PARK-BIKE-02 | partial (strength) | C82 (PARK-BIKE-02) | MUST | SHOULD | weaker |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-07 | C1 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-BIKE-02 | C82 (PARK-BIKE-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C32 (PARK-CTRL-06) | similar device | (none) |
| PARK-NPSS-01 | C5 (PARK-LOC-05) | or the like | (none) |
| PARK-NPSS-02 | C6 (PARK-LOC-06) | or the like | (none) |
| PARK-NPSS-03 | C7 (PARK-LOC-07) | or the like | (none) |
| PARK-NPSS-04 | C8 (PARK-LOC-08) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C9 (PARK-LOC-09) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C10 (PARK-LOC-10) | or the like | (none) |
| PARK-NPSS-08 | C11 (PARK-LOC-11) | or the like | (none) |
| PARK-ENF-01 | C73 (PARK-POL-01) | slow down | safely; as far to the right of the main traffic lane as possible; nearby; well-lighted; high-volume traffic |
| PARK-BIKE-02 | C82 (PARK-BIKE-02) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
| PARALLEL PARKING | PARALLEL PARKING |
| HIGHWAY | HIGHWAY |
