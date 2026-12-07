# Field agreement: mto_parking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 34 of 90 (14 covered, 20 partial), 34 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 50.0% |
| | same polarity (positive vs NOT) | 94.1% |
| | same strength (MUST > SHOULD > MAY) | 55.9% |
| | stronger · weaker · not a valid modal | 0 · 15 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 15 |
| force | exact | 5.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 78.8% · 52.7% · 47.8% |
| | section precision · recall · Jaccard | 97.1% · 77.9% · 74.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 4 of 11 (36.4%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (17)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | partial (strength) | C9 (PARK-GEN-09) | MUST | SHOULD | weaker |
| PARK-LOC-13 | covered | C21 (PARK-FRAY-02) | MUST NOT | MUST | same |
| PARK-ACC-01 | covered | C11 (PARK-ACC-01) | MUST NOT | MUST | same |
| PARK-DOOR-01 | partial (strength) | C8 (PARK-GEN-08) | MUST NOT | SHOULD NOT | weaker |
| PARK-HILL-01 | partial (strength) | C14 (PARK-HILL-01) | MUST | SHOULD | weaker |
| PARK-HILL-02 | partial (strength) | C15 (PARK-HILL-02) | MUST | SHOULD | weaker |
| PARK-HILL-03 | partial (strength) | C16 (PARK-HILL-03) | MUST | SHOULD | weaker |
| PARK-RS-02 | partial (strength) | C18 (PARK-STOP-01) | MUST | SHOULD | weaker |
| PARK-RS-03 | partial (strength) | C18 (PARK-STOP-01) | MUST | SHOULD | weaker |
| PARK-RS-06 | partial (strength) | C18 (PARK-STOP-01) | MUST | SHOULD | weaker |
| PARK-RS-12 | partial (strength) | C18 (PARK-STOP-01) | MUST | SHOULD | weaker |
| PARK-OUT-02 | partial (strength) | C19 (PARK-STOP-02) | MUST | SHOULD | weaker |
| PARK-OUT-03 | partial (strength) | C19 (PARK-STOP-02) | MUST | SHOULD | weaker |
| PARK-OUT-04 | partial (strength) | C19 (PARK-STOP-02) | MUST | SHOULD | weaker |
| PARK-OUT-06 | partial (strength) | C19 (PARK-STOP-02) | MUST | SHOULD | weaker |
| PARK-COND-01 | partial (strength) | C23 (PARK-SITU-02) | MUST | SHOULD | weaker |
| PARK-COND-04 | partial (strength) | C23 (PARK-SITU-02) | MUST | SHOULD | weaker |

## Force differences (32)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-02 | C9 (PARK-GEN-09) | INSTRUCTION | ADVICE |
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
| PARK-LOC-13 | C21 (PARK-FRAY-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-14 | C20 (PARK-FRAY-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-15 | C24 (PARK-SITU-03) | INSTRUCTION | REQUIREMENT |
| PARK-DOOR-01 | C8 (PARK-GEN-08) | REQUIREMENT | ADVICE |
| PARK-PAR-02 | C12 (PARK-PARA-01) | INSTRUCTION | REQUIREMENT |
| PARK-SEC-01 | C17 (PARK-HILL-04) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-01 | C14 (PARK-HILL-01) | INSTRUCTION | ADVICE |
| PARK-HILL-02 | C15 (PARK-HILL-02) | INSTRUCTION | ADVICE |
| PARK-HILL-03 | C16 (PARK-HILL-03) | INSTRUCTION | ADVICE |
| PARK-RS-02 | C18 (PARK-STOP-01) | INSTRUCTION | ADVICE |
| PARK-RS-03 | C18 (PARK-STOP-01) | INSTRUCTION | ADVICE |
| PARK-RS-06 | C18 (PARK-STOP-01) | INSTRUCTION | ADVICE |
| PARK-RS-12 | C18 (PARK-STOP-01) | INSTRUCTION | ADVICE |
| PARK-OUT-01 | C10 (PARK-GEN-10) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-02 | C19 (PARK-STOP-02) | INSTRUCTION | ADVICE |
| PARK-OUT-03 | C19 (PARK-STOP-02) | INSTRUCTION | ADVICE |
| PARK-OUT-04 | C19 (PARK-STOP-02) | INSTRUCTION | ADVICE |
| PARK-OUT-06 | C19 (PARK-STOP-02) | INSTRUCTION | ADVICE |
| PARK-COND-01 | C23 (PARK-SITU-02) | INSTRUCTION | ADVICE |
| PARK-COND-03 | C21 (PARK-FRAY-02) | INSTRUCTION | REQUIREMENT |
| PARK-COND-04 | C23 (PARK-SITU-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-GEN-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C7 (PARK-GEN-07) | get in the way of | (none) |
| PARK-LOC-13 | C21 (PARK-FRAY-02) | has trouble | (none) |
| PARK-DOOR-01 | C8 (PARK-GEN-08) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-SEC-01 | C17 (PARK-HILL-04) | properly | (none) |
| PARK-RS-03 | C18 (PARK-STOP-01) | not more than about 30 centimetres | (none) |
| PARK-RS-12 | C18 (PARK-STOP-01) | steadily | (none) |
| PARK-OUT-01 | C10 (PARK-GEN-10) | when it is safe | (none) |
| PARK-COND-01 | C23 (PARK-SITU-02) | decreasing rapidly; too dense to continue; safe parking area; wait for the fog to lift | (none) |
| PARK-COND-03 | C21 (PARK-FRAY-02) | first sign of vehicle trouble; as quickly as possible | (none) |
| PARK-COND-04 | C23 (PARK-SITU-02) | decreasing rapidly; near zero; an opportunity; safe parking area; wait for conditions to improve | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-DOOR-01 | C8 (PARK-GEN-08) | Three demerit points (improper opening of a vehicle door). |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TRAVELLED PART | TRAVELLED PART OF THE ROAD |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| ROADSIDE STOP | ROADSIDE STOP |
