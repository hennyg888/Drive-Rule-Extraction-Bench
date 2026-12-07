# Field agreement: mto_parking_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 31 of 90 (18 covered, 13 partial), 31 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 67.7% |
| | same polarity (positive vs NOT) | 93.5% |
| | same strength (MUST > SHOULD > MAY) | 74.2% |
| | stronger · weaker · not a valid modal | 0 · 8 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 8 |
| force | exact | 67.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 48.5% · 48.5% |
| | section precision · recall · Jaccard | 100.0% · 77.3% · 77.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 75.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-04 | partial (strength) | C4 (PRK-PROH-03) | MUST NOT | SHOULD NOT | weaker |
| PARK-LOC-05 | partial (strength) | C5 (PRK-PROH-04) | MUST NOT | SHOULD NOT | weaker |
| PARK-LOC-06 | partial (strength) | C6 (PRK-PROH-05) | MUST NOT | SHOULD NOT | weaker |
| PARK-LOC-07 | partial (strength) | C7 (PRK-PROH-06) | MUST NOT | SHOULD NOT | weaker |
| PARK-LOC-08 | partial (strength) | C8 (PRK-PROH-07) | MUST NOT | SHOULD NOT | weaker |
| PARK-LOC-09 | partial (strength) | C9 (PRK-PROH-08) | MUST NOT | SHOULD NOT | weaker |
| PARK-LOC-10 | partial (strength) | C10 (PRK-PROH-09) | MUST NOT | SHOULD NOT | weaker |
| PARK-LOC-11 | partial (strength) | C11 (PRK-PROH-10) | MUST NOT | SHOULD NOT | weaker |
| PARK-DOOR-01 | covered | C12 (PRK-SAFE-01) | MUST NOT | MUST | same |
| PARK-RS-05 | covered | C22 (PRK-STOP-01) | MUST NOT | MUST | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PRK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C4 (PRK-PROH-03) | INSTRUCTION | ADVICE |
| PARK-LOC-05 | C5 (PRK-PROH-04) | INSTRUCTION | ADVICE |
| PARK-LOC-06 | C6 (PRK-PROH-05) | INSTRUCTION | ADVICE |
| PARK-LOC-07 | C7 (PRK-PROH-06) | INSTRUCTION | ADVICE |
| PARK-LOC-08 | C8 (PRK-PROH-07) | INSTRUCTION | ADVICE |
| PARK-LOC-09 | C9 (PRK-PROH-08) | INSTRUCTION | ADVICE |
| PARK-LOC-10 | C10 (PRK-PROH-09) | INSTRUCTION | ADVICE |
| PARK-LOC-11 | C11 (PRK-PROH-10) | INSTRUCTION | ADVICE |
| PARK-DOOR-01 | C12 (PRK-SAFE-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C3 (PRK-PROH-02) | clear view; on a curve; on a hill | (none) |
| PARK-DOOR-01 | C12 (PRK-SAFE-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-SEC-01 | C21 (PRK-HILL-04) | properly | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-DOOR-01 | C12 (PRK-SAFE-01) | Three demerit points (improper opening of a vehicle door). |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | PARK |
| STOP | (no gold equivalent) |
| STAND | STAND |
