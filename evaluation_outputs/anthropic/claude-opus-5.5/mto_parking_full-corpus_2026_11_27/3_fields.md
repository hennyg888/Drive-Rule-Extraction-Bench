# Field agreement: mto_parking_full-corpus_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_parking_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 68 of 90 (55 covered, 13 partial), 68 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 98.5% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 98.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 87.0% · 76.3% · 66.4% |
| | section precision · recall · Jaccard | 89.2% · 94.8% · 84.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.9% · 95.8% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 9 of 11 (81.8%) |
| | extracted terms with no gold equivalent | 2 of 11 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-SIGN-01 | partial (strength) | C22 (PARK-SIGN-01) | MAY | MAY ONLY | same |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-DOOR-01 | C29 (PARK-DOOR-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C9 (PARK-LOC-03) | on a curve; on a hill | clear view |
| PARK-LOC-13 | C19 (PARK-LOC-13) | has trouble | (none) |
| PARK-DOOR-01 | C29 (PARK-DOOR-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-03 | C32 (PARK-DOOR-04) | next to traffic | (none) |
| PARK-PAR-08 | C40 (PARK-PAR-08) | slowly; carefully | (none) |
| PARK-SEC-01 | C42 (PARK-SEC-01) | properly | (none) |
| PARK-RS-03 | C48 (PARK-RS-03) | not more than about 30 centimetres | (none) |
| PARK-RS-09 | C54 (PARK-RS-09) | in the appropriate direction; on a hill | (none) |
| PARK-RS-10 | C55 (PARK-RS-10) | there is a chance of | (none) |
| PARK-RS-12 | C48 (PARK-RS-03) | steadily | (none) |
| PARK-OUT-05 | C60 (PARK-OUT-05) | smoothly | moderately; more quickly; light traffic |
| PARK-OUT-08 | C57 (PARK-OUT-02) | the correct gear | (none) |
| PARK-COND-01 | C63 (PARK-COND-02) | wait for the fog to lift | too dense to continue; decreasing rapidly; safe parking area |
| PARK-COND-02 | C64 (PARK-COND-03) | too dense to continue | (none) |
| PARK-COND-03 | C65 (PARK-COND-04) | as quickly as possible | first sign of vehicle trouble |
| PARK-COND-04 | C63 (PARK-COND-02) | near zero; an opportunity; wait for conditions to improve | too dense to continue; decreasing rapidly; safe parking area |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | PARK |
| STAND | STAND |
| TRAVELLED PART OF THE ROAD | TRAVELLED PART OF THE ROAD |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| HAZARD LIGHTS | HAZARD LIGHTS |
| DUTCH REACH | (no gold equivalent) |
