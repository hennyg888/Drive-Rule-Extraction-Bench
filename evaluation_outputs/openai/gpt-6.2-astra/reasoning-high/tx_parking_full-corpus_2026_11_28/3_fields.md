# Field agreement: tx_parking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 58 of 59 (49 covered, 9 partial), 62 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.9% |
| | same polarity (positive vs NOT) | 96.8% |
| | same strength (MUST > SHOULD > MAY) | 87.1% |
| | stronger · weaker · not a valid modal | 0 · 8 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 7 |
| force | exact | 87.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 81.1% · 94.0% · 77.0% |
| | section precision · recall · Jaccard | 89.7% · 99.1% · 89.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 43.1% · 44.1% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 6 of 9 (66.7%) |
| | extracted terms with no gold equivalent | 3 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C45 (PARK-SEC-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C46 (PARK-SEC-02) | MUST NOT | MUST | same |
| PARK-NPSS-01 | partial (strength) | C4 (PARK-STOP-02) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-02 | partial (strength) | C5 (PARK-STOP-03) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-02 | partial (strength) | C6 (PARK-STOP-04) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-03 | partial (strength) | C7 (PARK-STOP-05) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-04 | partial (strength) | C8 (PARK-STOP-06) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-05 | partial (strength) | C9 (PARK-STOP-07) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-06 | partial (strength) | C10 (PARK-STOP-08) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-07 | covered | C11 (PARK-STOP-09) | MUST NOT | SHOULD NOT | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C4 (PARK-STOP-02) | INSTRUCTION | ADVICE |
| PARK-NPSS-02 | C5 (PARK-STOP-03) | INSTRUCTION | ADVICE |
| PARK-NPSS-02 | C6 (PARK-STOP-04) | INSTRUCTION | ADVICE |
| PARK-NPSS-03 | C7 (PARK-STOP-05) | INSTRUCTION | ADVICE |
| PARK-NPSS-04 | C8 (PARK-STOP-06) | INSTRUCTION | ADVICE |
| PARK-NPSS-05 | C9 (PARK-STOP-07) | INSTRUCTION | ADVICE |
| PARK-NPSS-06 | C10 (PARK-STOP-08) | INSTRUCTION | ADVICE |
| PARK-NPSS-07 | C11 (PARK-STOP-09) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C46 (PARK-SEC-02) | similar device | (none) |
| PARK-NPSS-01 | C4 (PARK-STOP-02) | or the like | (none) |
| PARK-NPSS-02 | C5 (PARK-STOP-03), C6 (PARK-STOP-04) | or the like | normal and reasonable movement |
| PARK-NPSS-03 | C7 (PARK-STOP-05) | or the like | (none) |
| PARK-NPSS-04 | C8 (PARK-STOP-06) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C9 (PARK-STOP-07) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C10 (PARK-STOP-08) | or the like | (none) |
| PARK-NPSS-08 | C12 (PARK-STOP-10) | or the like | (none) |
| PARK-NP-04 | C21 (PARK-LOC-02) | interferes with | would interfere |
| PARK-ENF-01 | C67 (PARK-PULL-06) | slow down | safely right; as far right of the main traffic lane as possible; nearby; well-lighted; high-volume traffic |
| PARK-BIKE-02 | C61 (PARK-CYC-02) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PARK | PARK |
| STAND | STAND |
| HIGHWAY | HIGHWAY |
| PEDESTRIAN | (no gold equivalent) |
| PARALLEL PARKING | PARALLEL PARKING |
| PARKING CARD | (no gold equivalent) |
| REMOTE START | (no gold equivalent) |
