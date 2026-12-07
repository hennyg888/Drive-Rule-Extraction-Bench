# Field agreement: tx_parking_full-corpus_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_parking_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 56 of 59 (53 covered, 3 partial), 56 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 98.2% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 98.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 83.9% · 98.2% · 82.7% |
| | section precision · recall · Jaccard | 97.3% · 98.2% · 95.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 49.0% · 71.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 9 of 9 (100.0%) |
| | extracted terms with no gold equivalent | 0 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-BIKE-01 | partial (strength) | C56 (PARK-BIKE-01) | MAY | MAY ONLY | same |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-07 | C12 (PARK-NPSS-07) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-01 | C6 (PARK-NPSS-01) | or the like | (none) |
| PARK-NPSS-02 | C7 (PARK-NPSS-02) | or the like | (none) |
| PARK-NPSS-03 | C8 (PARK-NPSS-03) | or the like | (none) |
| PARK-NPSS-04 | C9 (PARK-NPSS-04) | or the like | safety zone |
| PARK-NPSS-05 | C10 (PARK-NPSS-05) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C11 (PARK-NPSS-06) | or the like | (none) |
| PARK-NPSS-08 | C13 (PARK-NPSS-08) | or the like | (none) |
| PARK-PAR-01 | C35 (PARK-PAR-01) | large enough for the car | about two feet |
| PARK-PAR-03 | C37 (PARK-PAR-03) | will not interfere with oncoming traffic | slowly |
| PARK-ENF-01 | C49 (PARK-ENF-01) | slow down; safely; as far to the right of the main traffic lane as possible; well-lighted | nearby; high volume traffic |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | PARK |
| STAND | STAND |
| STOP | STOP |
| HIGHWAY | HIGHWAY |
| CROSSWALK | CROSSWALK |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| PARALLEL PARKING | PARALLEL PARKING |
| CYCLIST | CYCLIST |
