# Field agreement: tx_parking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 58 of 59 (48 covered, 10 partial), 59 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 94.9% |
| | same polarity (positive vs NOT) | 96.6% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 1 |
| force | exact | 98.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.3% |
| evidence | block precision · recall · Jaccard | 77.5% · 95.8% · 75.7% |
| | section precision · recall · Jaccard | 89.4% · 99.1% · 89.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 52.0% · 42.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 8 of 12 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C27 (PARK-SEC-02) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C29 (PARK-SEC-04) | MUST NOT | MUST | same |
| PARK-BIKE-01 | partial (strength) | C107 (PARK-BIKE-01) | MAY | MAY ONLY | same |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-10 | C7 (PARK-LOC-07) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C29 (PARK-SEC-04) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-LOC-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-LOC-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-LOC-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-LOC-04) | or the like | safety zone |
| PARK-NPSS-05 | C5 (PARK-LOC-05) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C6 (PARK-LOC-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-LOC-08) | or the like | (none) |
| PARK-ENF-01 | C100 (PARK-POL-01) | slow down | safely; as far right of the main traffic lane as possible; nearby well-lighted; high-volume traffic |
| PARK-BIKE-02 | C110 (PARK-BIKE-04) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| STOP LINE | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
| RAILROAD GRADE CROSSING | (no gold equivalent) |
| CROSSBUCK | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
| HAZARD FLASHERS | (no gold equivalent) |
| YIELD | (no gold equivalent) |
