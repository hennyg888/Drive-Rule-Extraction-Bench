# Field agreement: tx_parking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_parking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 58 of 59 (45 covered, 13 partial), 60 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.0% |
| | same polarity (positive vs NOT) | 96.7% |
| | same strength (MUST > SHOULD > MAY) | 88.3% |
| | stronger · weaker · not a valid modal | 0 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 7 |
| force | exact | 88.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 85.6% · 92.0% · 78.7% |
| | section precision · recall · Jaccard | 92.8% · 99.1% · 92.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.3% · 65.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 2 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C33 (PARK-SEC-02) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C32 (PARK-SEC-01) | MUST NOT | MUST | same |
| PARK-NPSS-01 | partial (strength) | C4 (PARK-LOC-04) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-02 | partial (strength) | C5 (PARK-LOC-05) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-03 | partial (strength) | C6 (PARK-LOC-06) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-04 | partial (strength) | C7 (PARK-LOC-07) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-05 | partial (strength) | C8 (PARK-LOC-08) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-06 | partial (strength) | C9 (PARK-LOC-09) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-07 | partial (strength) | C11 (PARK-LOC-11) | MUST NOT | SHOULD NOT | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C4 (PARK-LOC-04) | INSTRUCTION | ADVICE |
| PARK-NPSS-02 | C5 (PARK-LOC-05) | INSTRUCTION | ADVICE |
| PARK-NPSS-03 | C6 (PARK-LOC-06) | INSTRUCTION | ADVICE |
| PARK-NPSS-04 | C7 (PARK-LOC-07) | INSTRUCTION | ADVICE |
| PARK-NPSS-05 | C8 (PARK-LOC-08) | INSTRUCTION | ADVICE |
| PARK-NPSS-06 | C9 (PARK-LOC-09) | INSTRUCTION | ADVICE |
| PARK-NPSS-07 | C11 (PARK-LOC-11) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C32 (PARK-SEC-01) | similar device | (none) |
| PARK-NPSS-01 | C4 (PARK-LOC-04) | or the like | (none) |
| PARK-NPSS-02 | C5 (PARK-LOC-05) | or the like | (none) |
| PARK-NPSS-03 | C6 (PARK-LOC-06) | or the like | (none) |
| PARK-NPSS-04 | C7 (PARK-LOC-07) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C8 (PARK-LOC-08) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C9 (PARK-LOC-09) | or the like | (none) |
| PARK-NPSS-08 | C12 (PARK-LOC-12) | or the like | (none) |
| PARK-NP-04 | C2 (PARK-LOC-02) | interferes with | (none) |
| PARK-PAR-03 | C48 (PARK-MAN-06) | will not interfere with oncoming traffic | slowly |
| PARK-ENF-01 | C66 (PARK-STOP-11) | slow down; safely | as far right of the main traffic lane as possible; nearby; well-lighted; high-volume traffic |
| PARK-BIKE-02 | C26 (PARK-ROAD-05) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| PARALLEL PARK | PARALLEL PARKING |
| HAZARD FLASHER | (no gold equivalent) |
