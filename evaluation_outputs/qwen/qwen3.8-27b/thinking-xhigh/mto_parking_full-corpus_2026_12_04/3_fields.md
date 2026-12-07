# Field agreement: mto_parking_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 46 of 90 (36 covered, 10 partial), 47 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 97.9% |
| | same polarity (positive vs NOT) | 97.9% |
| | same strength (MUST > SHOULD > MAY) | 97.9% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 95.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 93.9% · 67.8% · 62.5% |
| | section precision · recall · Jaccard | 94.6% · 89.1% · 84.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 40.3% · 83.3% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 6 |
| vocabulary | gold terms mapped | 6 of 11 (54.5%) |
| | extracted terms with no gold equivalent | 6 of 12 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-RS-03 | partial (strength) | C33 (PARK-ROAD-04) | MUST | SHOULD NOT | weaker |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-DOOR-01 | C16 (PARK-DOOR-01) | REQUIREMENT | INSTRUCTION |
| PARK-RS-03 | C33 (PARK-ROAD-04) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C3 (PARK-GEN-03) | for some reason | (none) |
| PARK-LOC-03 | C10 (PARK-LOC-01) | on a curve; on a hill | clear view |
| PARK-LOC-11 | C5 (PARK-GEN-05) | get in the way of | (none) |
| PARK-DOOR-01 | C16 (PARK-DOOR-01) | endanger any other person or vehicle | endangered; interfered with |
| PARK-DOOR-03 | C19 (PARK-DOOR-04) | next to traffic | (none) |
| PARK-SEC-01 | C9 (PARK-GEN-09) | properly | (none) |
| PARK-RS-01 | C30 (PARK-ROAD-01) | the way is clear | (none) |
| PARK-OUT-05 | C40 (PARK-RESUME-04) | smoothly; moderately; light traffic; normal traffic speed | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| TRAVELLED PART | TRAVELLED PART OF THE ROAD |
| ROADSIDE STOP | ROADSIDE STOP |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DUTCH REACH METHOD | (no gold equivalent) |
| PARKING PERMITTED SIGN | (no gold equivalent) |
| NO STOPPING SIGN | (no gold equivalent) |
| NO STANDING SIGN | (no gold equivalent) |
| NO PARKING SIGN | (no gold equivalent) |
