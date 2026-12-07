# Field agreement: mto_parking_no-images_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 81 of 90 (74 covered, 7 partial), 92 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.5% |
| | same polarity (positive vs NOT) | 96.7% |
| | same strength (MUST > SHOULD > MAY) | 96.7% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 0 |
| force | exact | 94.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 76.2% · 85.0% · 64.3% |
| | section precision · recall · Jaccard | 86.0% · 94.0% · 80.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 67.6% · 71.0% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 7 |
| vocabulary | gold terms mapped | 4 of 11 (36.4%) |
| | extracted terms with no gold equivalent | 5 of 10 |
| | gold terms split over several extracted terms | 1 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-12 | covered | C55 (PARK-HAZ-06) | MUST | MUST NOT | same |
| PARK-PAR-03 | covered | C26 (PARK-PARA-02) | MAY | MUST | stronger |
| PARK-PAR-07 | covered | C86 (PARK-TEST-06) | MUST NOT | MUST | same |
| PARK-PAR-09 | covered | C88 (PARK-TEST-08) | MUST | MUST NOT | same |
| PARK-COND-07 | covered | C72 (PARK-BRK-02) | SHOULD | MUST | stronger |
| PARK-PULL-09 | covered | C67 (PARK-PULL-06) | MAY | MUST | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-03 | C26 (PARK-PARA-02) | PERMISSION | INSTRUCTION |
| PARK-COND-07 | C72 (PARK-BRK-02) | ADVICE | INSTRUCTION |
| PARK-PULL-07 | C63 (PARK-PULL-02) | INSTRUCTION | REQUIREMENT |
| PARK-PULL-09 | C67 (PARK-PULL-06) | PERMISSION | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C3 (PARK-LOC-03) | for some reason | necessary |
| PARK-LOC-03 | C4 (PARK-LOC-04) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-13 | C76 (PARK-BRK-06) | has trouble | (none) |
| PARK-DOOR-02 | C18 (PARK-DOOR-01) | extra precautions | (none) |
| PARK-DOOR-03 | C21 (PARK-DOOR-04) | next to traffic | (none) |
| PARK-PAR-09 | C87 (PARK-TEST-07), C88 (PARK-TEST-08) | leave room for the vehicle in front or behind to pull out | about halfway |
| PARK-SEC-01 | C30 (PARK-PARA-06), C34 (PARK-HILL-04) | properly | (none) |
| PARK-RS-09 | C43 (PARK-STOP-09) | in the appropriate direction; on a hill | (none) |
| PARK-RS-10 | C81 (PARK-TEST-01) | there is a chance of | (none) |
| PARK-RS-12 | C37 (PARK-STOP-03) | steadily | (none) |
| PARK-OUT-08 | C91 (PARK-TEST-11) | the correct gear | (none) |
| PARK-COND-01 | C57 (PARK-HAZ-08) | wait for the fog to lift | decreasing rapidly; too dense to continue; safe parking area |
| PARK-COND-04 | C60 (PARK-HAZ-11) | an opportunity; wait for conditions to improve | near zero; decreasing rapidly; safe parking area |
| PARK-COND-05 | C72 (PARK-BRK-02), C73 (PARK-BRK-03) | as soon as it is safe to do so | as soon as safely possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| TRAVELLER PERMIT | (no gold equivalent) |
| PERMIT HOLDER | (no gold equivalent) |
| DUTCH REACH | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| SNOWMOBILE DRIVER | (no gold equivalent) |
| TEST DRIVER | DRIVER |

Gold terms split over several extracted terms: DRIVER ← DRIVER, TEST DRIVER
