# Field agreement: tx_parking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 50 of 59 (36 covered, 14 partial), 53 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.0% |
| | same polarity (positive vs NOT) | 90.6% |
| | same strength (MUST > SHOULD > MAY) | 90.6% |
| | stronger · weaker · not a valid modal | 3 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 5 |
| force | exact | 83.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 96.8% · 67.0% · 63.8% |
| | section precision · recall · Jaccard | 100.0% · 90.0% · 90.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 17.7% · 80.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 3 of 9 (33.3%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C1 (PARK-GEN-01) | MUST NOT | MUST | same |
| PARK-GEN-02 | covered | C34 (PARK-UNATT-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C34 (PARK-UNATT-01) | MUST NOT | MUST | same |
| PARK-NPSS-09 | covered | C53 (PARK-EMERG-03) | MUST NOT | MAY ONLY | weaker |
| PARK-PAR-06 | partial (strength) | C41 (PARK-PARL-05) | SHOULD | MUST | stronger |
| PARK-PAR-08 | partial (action) | C38 (PARK-PARL-02) | MUST | MUST NOT | same |
| PARK-LEAVE-01 | partial (strength) | C46 (PARK-LEAVE-01) | MUST | SHOULD | weaker |
| PARK-ENF-01 | partial (strength) | C49 (PARK-LE-01) | SHOULD | MUST | stronger |
| PARK-ENF-02 | partial (strength) | C50 (PARK-LE-02) | SHOULD | MUST | stronger |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-02 | C1 (PARK-GEN-01) | REQUIREMENT | INSTRUCTION |
| PARK-NPSS-08 | C11 (PARK-PROH-09) | REQUIREMENT | INSTRUCTION |
| PARK-NPS-06 | C18 (PARK-PROH-16) | REQUIREMENT | INSTRUCTION |
| PARK-NP-02 | C20 (PARK-PROH-18) | REQUIREMENT | INSTRUCTION |
| PARK-PAR-06 | C41 (PARK-PARL-05) | ADVICE | INSTRUCTION |
| PARK-PAR-08 | C38 (PARK-PARL-02) | REQUIREMENT | INSTRUCTION |
| PARK-LEAVE-01 | C46 (PARK-LEAVE-01) | INSTRUCTION | ADVICE |
| PARK-ENF-01 | C49 (PARK-LE-01) | ADVICE | INSTRUCTION |
| PARK-ENF-02 | C50 (PARK-LE-02) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C34 (PARK-UNATT-01) | similar device | (none) |
| PARK-NPSS-01 | C3 (PARK-PROH-01) | or the like | (none) |
| PARK-NPSS-02 | C4 (PARK-PROH-02) | or the like | (none) |
| PARK-NPSS-03 | C5 (PARK-PROH-03) | or the like | (none) |
| PARK-NPSS-04 | C6 (PARK-PROH-04), C7 (PARK-PROH-05) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C8 (PARK-PROH-06) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C9 (PARK-PROH-07) | or the like | (none) |
| PARK-NPSS-08 | C11 (PARK-PROH-09) | or the like | (none) |
| PARK-NP-04 | C52 (PARK-EMERG-02) | interferes with | (none) |
| PARK-PAR-01 | C39 (PARK-PARL-03) | large enough for the car | (none) |
| PARK-PAR-03 | C40 (PARK-PARL-04) | will not interfere with oncoming traffic; slowly | (none) |
| PARK-PAR-04 | C41 (PARK-PARL-05) | slowly | (none) |
| PARK-ENF-01 | C49 (PARK-LE-01) | slow down; safely; nearby; high volume traffic | as far to the right of the main traffic lane as possible; well-lighted |
| PARK-BIKE-01 | C25 (PARK-HIWY-05) | impede the normal and reasonable movement | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | CYCLIST |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
