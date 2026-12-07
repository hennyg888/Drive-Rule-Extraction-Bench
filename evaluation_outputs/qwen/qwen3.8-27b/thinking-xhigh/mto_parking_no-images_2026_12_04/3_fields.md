# Field agreement: mto_parking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_parking_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 54 of 90 (37 covered, 17 partial), 56 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.1% |
| | same polarity (positive vs NOT) | 94.6% |
| | same strength (MUST > SHOULD > MAY) | 96.4% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 3 |
| force | exact | 89.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 94.0% · 71.2% · 67.2% |
| | section precision · recall · Jaccard | 96.6% · 93.7% · 90.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 18.8% · 75.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-12 | partial (action) | C18 (PARK-LOC-08) | MUST | MUST NOT | same |
| PARK-DOOR-04 | partial (strength) | C56 (PARK-COND-07) | MUST | SHOULD | weaker |
| PARK-PAR-02 | covered | C27 (PARK-PARL-03) | MUST | MAY | weaker |
| PARK-PAR-07 | covered | C30 (PARK-PARL-06) | MUST NOT | MUST | same |
| PARK-PAR-09 | partial (action) | C32 (PARK-PARL-08) | MUST | MUST NOT | same |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-ACC-01 | C24 (PARK-DISP-02) | REQUIREMENT | INSTRUCTION |
| PARK-ACC-02 | C24 (PARK-DISP-02) | REQUIREMENT | INSTRUCTION |
| PARK-DOOR-01 | C4 (PARK-GEN-04) | REQUIREMENT | INSTRUCTION |
| PARK-DOOR-04 | C56 (PARK-COND-07) | INSTRUCTION | ADVICE |
| PARK-PAR-02 | C27 (PARK-PARL-03) | INSTRUCTION | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (18)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C11 (PARK-LOC-01) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C16 (PARK-LOC-06) | get in the way of | (none) |
| PARK-LOC-12 | C18 (PARK-LOC-08) | safe place | (none) |
| PARK-LOC-13 | C22 (PARK-LOC-12) | has trouble | (none) |
| PARK-DOOR-01 | C4 (PARK-GEN-04) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-03 | C7 (PARK-GEN-07) | next to traffic | (none) |
| PARK-DOOR-04 | C56 (PARK-COND-07) | if possible | (none) |
| PARK-PAR-06 | C28 (PARK-PARL-04) | about a metre | (none) |
| PARK-PAR-09 | C32 (PARK-PARL-08) | leave room for the vehicle in front or behind to pull out | (none) |
| PARK-SEC-01 | C8 (PARK-GEN-08) | properly | (none) |
| PARK-RS-01 | C37 (PARK-STOP-01) | the way is clear | (none) |
| PARK-RS-03 | C39 (PARK-STOP-03) | not more than about 30 centimetres | as far as possible |
| PARK-RS-09 | C45 (PARK-STOP-09) | on a hill | the appropriate direction |
| PARK-OUT-05 | C48 (PARK-PULL-03) | smoothly; moderately; light traffic; normal traffic speed | (none) |
| PARK-COND-01 | C51 (PARK-COND-02) | decreasing rapidly; too dense to continue; wait for the fog to lift | safe parking area |
| PARK-COND-02 | C52 (PARK-COND-03) | too dense to continue | (none) |
| PARK-COND-03 | C54 (PARK-COND-05) | first sign of vehicle trouble; as quickly as possible | (none) |
| PARK-COND-04 | C51 (PARK-COND-02) | decreasing rapidly; near zero; an opportunity; wait for conditions to improve | safe parking area |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DESIGNATED DISABLED AREA | (no gold equivalent) |
| ROADSIDE STOP | ROADSIDE STOP |
