# Field agreement: tx_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 56 of 59 (45 covered, 11 partial), 58 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.5% |
| | same polarity (positive vs NOT) | 96.5% |
| | same strength (MUST > SHOULD > MAY) | 87.9% |
| | stronger · weaker · not a valid modal | 0 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 7 |
| force | exact | 87.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 87.5% · 90.9% · 78.9% |
| | section precision · recall · Jaccard | 89.6% · 99.1% · 88.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 37.2% · 50.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 6 of 10 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C34 (PARK-SEC-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C35 (PARK-SEC-02) | MUST NOT | MUST | same |
| PARK-NPSS-01 | partial (strength) | C3 (PARK-SITE-03) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-02 | partial (strength) | C4 (PARK-SITE-04) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-03 | partial (strength) | C5 (PARK-SITE-05) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-04 | partial (strength) | C6 (PARK-SITE-06) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-05 | partial (strength) | C7 (PARK-SITE-07) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-06 | partial (strength) | C8 (PARK-SITE-08) | MUST NOT | SHOULD NOT | weaker |
| PARK-NPSS-07 | partial (strength) | C9 (PARK-SITE-09) | MUST NOT | SHOULD NOT | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C3 (PARK-SITE-03) | INSTRUCTION | ADVICE |
| PARK-NPSS-02 | C4 (PARK-SITE-04) | INSTRUCTION | ADVICE |
| PARK-NPSS-03 | C5 (PARK-SITE-05) | INSTRUCTION | ADVICE |
| PARK-NPSS-04 | C6 (PARK-SITE-06) | INSTRUCTION | ADVICE |
| PARK-NPSS-05 | C7 (PARK-SITE-07) | INSTRUCTION | ADVICE |
| PARK-NPSS-06 | C8 (PARK-SITE-08) | INSTRUCTION | ADVICE |
| PARK-NPSS-07 | C9 (PARK-SITE-09) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C35 (PARK-SEC-02) | similar device | (none) |
| PARK-NPSS-01 | C3 (PARK-SITE-03) | or the like | (none) |
| PARK-NPSS-02 | C4 (PARK-SITE-04) | or the like | normal and reasonable movement |
| PARK-NPSS-03 | C5 (PARK-SITE-05) | or the like | (none) |
| PARK-NPSS-04 | C6 (PARK-SITE-06) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C7 (PARK-SITE-07) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C8 (PARK-SITE-08) | or the like | (none) |
| PARK-NPSS-08 | C10 (PARK-SITE-10) | or the like | (none) |
| PARK-NP-04 | C2 (PARK-SITE-02) | interferes with | (none) |
| PARK-PAR-03 | C48 (PARK-MAN-07) | will not interfere with oncoming traffic | slowly |
| PARK-ENF-01 | C86 (PARK-LAW-01) | slow down | safely; as far to the right of the main traffic lane as possible; nearby; well-lighted; high volume traffic |
| PARK-BIKE-02 | C59 (PARK-BIKE-03) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| CARD HOLDER | (no gold equivalent) |
| PERSON | (no gold equivalent) |
| PEDESTRIAN | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
| PARALLEL PARKING | PARALLEL PARKING |
| CROSSBUCK | (no gold equivalent) |
| YIELD | (no gold equivalent) |
