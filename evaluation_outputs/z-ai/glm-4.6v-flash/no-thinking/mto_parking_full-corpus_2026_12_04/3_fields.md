# Field agreement: mto_parking_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 26 of 90 (19 covered, 7 partial), 27 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.6% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 92.6% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 92.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 84.6% · 47.2% · 41.5% |
| | section precision · recall · Jaccard | 100.0% · 76.9% · 76.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 11 (0.0%) |
| | extracted terms with no gold equivalent | 2 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-02 | partial (exception) | C9 (PAR-PROC-02) | MUST | MAY | weaker |
| PARK-RS-02 | partial (strength) | C14 (STOP-PROC-02) | MUST | SHOULD | weaker |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-DOOR-01 | C6 (PARK-GEN-06) | REQUIREMENT | INSTRUCTION |
| PARK-PAR-02 | C9 (PAR-PROC-02) | INSTRUCTION | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-GEN-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C5 (PARK-GEN-05) | get in the way of | (none) |
| PARK-DOOR-01 | C6 (PARK-GEN-06) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-RS-03 | C15 (STOP-PROC-03) | not more than about 30 centimetres | (none) |
| PARK-OUT-05 | C20 (RESUME-PROC-04) | smoothly; moderately; light traffic; normal traffic speed | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-DOOR-01 | C6 (PARK-GEN-06) | Three demerit points (improper opening of a vehicle door). |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
