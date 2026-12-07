# Field agreement: mto_parking_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 22 of 90 (19 covered, 3 partial), 22 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 95.5% |
| | same polarity (positive vs NOT) | 95.5% |
| | same strength (MUST > SHOULD > MAY) | 95.5% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 40.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.7% · 67.0% · 66.7% |
| | section precision · recall · Jaccard | 97.7% · 92.4% · 91.7% |
| | cited ids not in the corpus | 1 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 2 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-ACC-01 | covered | C8 (PARK-ACC-01) | MUST NOT | MAY ONLY | weaker |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-03 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C3 (PARK-GEN-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-07 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C5 (PARK-GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-09 | C5 (PARK-GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C6 (PARK-GEN-06) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C7 (PARK-GEN-07) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-01 | C9 (PARK-PARA-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C9 (PARK-PARA-01) | INSTRUCTION | REQUIREMENT |
| PARK-RS-05 | C15 (PARK-SIDE-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-GEN-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C7 (PARK-GEN-07) | get in the way of | (none) |
| PARK-RS-03 | C14 (PARK-SIDE-01) | not more than about 30 centimetres | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | PARK |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
