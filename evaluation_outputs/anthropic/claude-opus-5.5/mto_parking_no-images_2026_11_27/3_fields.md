# Field agreement: mto_parking_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_parking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 71 of 90 (60 covered, 11 partial), 77 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.5% |
| | same polarity (positive vs NOT) | 96.1% |
| | same strength (MUST > SHOULD > MAY) | 97.4% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 1 |
| force | exact | 92.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 90.1% · 76.8% · 68.7% |
| | section precision · recall · Jaccard | 92.7% · 96.2% · 89.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 47.2% · 79.4% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 11 (45.5%) |
| | extracted terms with no gold equivalent | 2 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-12 | covered | C6 (PARK-GEN-06) | MUST | MUST NOT | same |
| PARK-LOC-16 | covered | C20 (PARK-LOC-13) | MUST | MUST NOT | same |
| PARK-PAR-09 | covered | C38 (PARK-PAR-10) | MUST | MUST NOT | same |
| PARK-COND-04 | partial (strength) | C66 (PARK-HAZ-05) | MUST | SHOULD | weaker |
| PARK-COND-07 | covered | C70 (PARK-HAZ-09) | SHOULD | MUST | stronger |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-16 | C20 (PARK-LOC-13) | REQUIREMENT | INSTRUCTION |
| PARK-ACC-01 | C26 (PARK-ACC-01) | REQUIREMENT | INSTRUCTION |
| PARK-ACC-02 | C27 (PARK-ACC-02) | REQUIREMENT | INSTRUCTION |
| PARK-DOOR-01 | C21 (PARK-DOOR-01) | REQUIREMENT | INSTRUCTION |
| PARK-COND-04 | C66 (PARK-HAZ-05) | INSTRUCTION | ADVICE |
| PARK-COND-07 | C70 (PARK-HAZ-09) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (20)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C9 (PARK-LOC-02) | for some reason | (none) |
| PARK-LOC-03 | C10 (PARK-LOC-03) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-13 | C68 (PARK-HAZ-07) | has trouble | (none) |
| PARK-DOOR-01 | C21 (PARK-DOOR-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-03 | C25 (PARK-DOOR-05) | next to traffic | (none) |
| PARK-PAR-08 | C36 (PARK-PAR-08), C37 (PARK-PAR-09) | slowly; carefully | room |
| PARK-SEC-01 | C40 (PARK-PAR-12), C44 (PARK-HILL-04) | properly | (none) |
| PARK-RS-01 | C45 (PARK-RSS-01) | the way is clear | (none) |
| PARK-RS-09 | C55 (PARK-RSS-11) | on a hill | the appropriate direction |
| PARK-RS-10 | C47 (PARK-RSS-03) | there is a chance of | (none) |
| PARK-RS-12 | C49 (PARK-RSS-05) | steadily | about |
| PARK-OUT-05 | C60 (PARK-OUT-05) | smoothly | moderately; more quickly; heavier traffic |
| PARK-OUT-08 | C57 (PARK-OUT-02) | the correct gear | (none) |
| PARK-COND-01 | C63 (PARK-HAZ-02) | wait for the fog to lift | too dense to continue; decreasing rapidly; safe parking area |
| PARK-COND-03 | C67 (PARK-HAZ-06) | as quickly as possible | first sign of trouble |
| PARK-COND-04 | C66 (PARK-HAZ-05) | an opportunity; wait for conditions to improve | near zero; decreasing rapidly; safe parking area |
| PARK-COND-05 | C70 (PARK-HAZ-09) | as soon as it is safe to do so | as soon as the DRIVER safely can |
| PARK-COND-06 | C71 (PARK-HAZ-10) | safe stop | (none) |
| PARK-COND-07 | C70 (PARK-HAZ-09) | where possible | as soon as the DRIVER safely can |
| PARK-COND-08 | C72 (PARK-HAZ-11) | firmly | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DUTCH REACH | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
| FREEWAY | (no gold equivalent) |
