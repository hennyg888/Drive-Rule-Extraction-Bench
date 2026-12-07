# Field agreement: mto_parking_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 37 of 90 (30 covered, 7 partial), 38 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.8% |
| | same polarity (positive vs NOT) | 89.5% |
| | same strength (MUST > SHOULD > MAY) | 97.4% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 1 |
| force | exact | 47.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 78.9% · 48.5% · 40.9% |
| | section precision · recall · Jaccard | 98.7% · 72.5% · 72.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 15.6% · 33.3% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 3 of 11 (27.3%) |
| | extracted terms with no gold equivalent | 3 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-ACC-01 | covered | C11 (PARK-ACC-01) | MUST NOT | MUST | same |
| PARK-ACC-02 | partial (exception) | C12 (PARK-ACC-02) | MUST NOT | MUST | same |
| PARK-DOOR-01 | covered | C8 (PARK-PROC-01) | MUST NOT | MUST | same |
| PARK-PAR-02 | covered | C15 (PARK-PROC-06) | MUST | MAY | weaker |
| PARK-RS-05 | covered | C20 (PARK-STOP-01) | MUST NOT | MUST | same |

## Force differences (20)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-DOOR-01 | C8 (PARK-PROC-01) | REQUIREMENT | INSTRUCTION |
| PARK-PAR-01 | C13 (PARK-PROC-04) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C14 (PARK-PROC-05) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C15 (PARK-PROC-06) | INSTRUCTION | PERMISSION |
| PARK-SEC-01 | C19 (PARK-HILL-04) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-01 | C16 (PARK-HILL-01) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-02 | C17 (PARK-HILL-02) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-03 | C18 (PARK-HILL-03) | INSTRUCTION | REQUIREMENT |
| PARK-RS-01 | C20 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-RS-02 | C20 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-RS-03 | C20 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-RS-05 | C20 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-RS-06 | C20 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-RS-07 | C21 (PARK-STOP-02) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-01 | C10 (PARK-PROC-03) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-02 | C22 (PARK-STOP-03) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-03 | C22 (PARK-STOP-03) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-04 | C22 (PARK-STOP-03) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-05 | C22 (PARK-STOP-03) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-06 | C22 (PARK-STOP-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-GEN-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C7 (PARK-GEN-07) | get in the way of | (none) |
| PARK-DOOR-01 | C8 (PARK-PROC-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-SEC-01 | C19 (PARK-HILL-04) | properly | (none) |
| PARK-RS-01 | C20 (PARK-STOP-01) | the way is clear | (none) |
| PARK-RS-03 | C20 (PARK-STOP-01) | not more than about 30 centimetres | (none) |
| PARK-OUT-05 | C22 (PARK-STOP-03) | moderately; light traffic; normal traffic speed | accelerate smoothly |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-DOOR-01 | C8 (PARK-PROC-01) | Three demerit points (improper opening of a vehicle door). |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TRAVELLED PART OF A ROAD | TRAVELLED PART OF THE ROAD |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| NO STOPPING ZONE | (no gold equivalent) |
| NO STANDING ZONE | (no gold equivalent) |
| NO PARKING ZONE | (no gold equivalent) |
