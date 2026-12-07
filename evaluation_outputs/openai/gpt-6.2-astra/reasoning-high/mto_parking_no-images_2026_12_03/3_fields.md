# Field agreement: mto_parking_no-images_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_parking_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 83 of 90 (74 covered, 9 partial), 89 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.3% |
| | same polarity (positive vs NOT) | 95.5% |
| | same strength (MUST > SHOULD > MAY) | 97.8% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 1 |
| force | exact | 95.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.8% |
| evidence | block precision · recall · Jaccard | 69.2% · 82.1% · 56.5% |
| | section precision · recall · Jaccard | 81.5% · 96.0% · 78.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 72.6% · 83.8% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 8 |
| vocabulary | gold terms mapped | 6 of 11 (54.5%) |
| | extracted terms with no gold equivalent | 6 of 12 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-13 | covered | C120 (PARK-SPEC-15) | MUST NOT | MUST | same |
| PARK-DOOR-01 | covered | C51 (PARK-LEFT-02) | MUST NOT | MUST | same |
| PARK-PAR-07 | covered | C27 (PARK-PAR-10) | MUST NOT | MUST | same |
| PARK-RS-05 | covered | C40 (PARK-ROAD-04) | MUST NOT | MUST | same |
| PARK-COND-07 | partial (condition) | C118 (PARK-SPEC-13) | SHOULD | MUST | stronger |
| PARK-PULL-09 | covered | C97 (PARK-EMER-02) | MAY | MUST | stronger |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-SITE-01) | INSTRUCTION | REQUIREMENT |
| PARK-DOOR-02 | C51 (PARK-LEFT-02) | INSTRUCTION | REQUIREMENT |
| PARK-COND-07 | C118 (PARK-SPEC-13) | ADVICE | INSTRUCTION |
| PARK-PULL-09 | C97 (PARK-EMER-02) | PERMISSION | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C3 (PARK-SITE-03) | for some reason | (none) |
| PARK-LOC-03 | C4 (PARK-SITE-04) | clear view; on a curve; on a hill | (none) |
| PARK-DOOR-01 | C51 (PARK-LEFT-02) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-02 | C51 (PARK-LEFT-02) | extra precautions | (none) |
| PARK-DOOR-03 | C53 (PARK-LEFT-04) | next to traffic | (none) |
| PARK-SEC-01 | C31 (PARK-PAR-14), C36 (PARK-HILL-04) | properly | (none) |
| PARK-RS-01 | C37 (PARK-ROAD-01) | the way is clear | (none) |
| PARK-RS-10 | C38 (PARK-ROAD-02) | there is a chance of | (none) |
| PARK-OUT-08 | C58 (PARK-EXIT-02) | the correct gear | (none) |
| PARK-COND-01 | C111 (PARK-SPEC-06) | wait for the fog to lift | too dense to continue; decreasing rapidly; safe parking area |
| PARK-COND-04 | C114 (PARK-SPEC-09) | an opportunity | near zero; decreasing rapidly; safe parking area; conditions to improve |
| PARK-COND-05 | C118 (PARK-SPEC-13) | as soon as it is safe to do so | as soon as safely possible |
| PARK-PULL-07 | C97 (PARK-EMER-02) | safe stop | where possible; less busy; immediate vicinity |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARKING |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| BLIND SPOT | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| MEDIAN | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
