# Field agreement: mto_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 84 of 90 (74 covered, 10 partial), 87 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.7% |
| | same polarity (positive vs NOT) | 93.1% |
| | same strength (MUST > SHOULD > MAY) | 96.5% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 1 |
| force | exact | 93.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 70.8% · 79.1% · 56.4% |
| | section precision · recall · Jaccard | 77.7% · 95.7% · 74.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 58.6% · 67.7% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 15 |
| vocabulary | gold terms mapped | 5 of 11 (45.5%) |
| | extracted terms with no gold equivalent | 6 of 11 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-13 | covered | C105 (PARK-SPEC-11) | MUST NOT | MUST | same |
| PARK-DOOR-01 | covered | C12 (PARK-DOOR-01) | MUST NOT | MUST | same |
| PARK-PAR-07 | covered | C27 (PARK-PAR-06) | MUST NOT | MUST | same |
| PARK-RS-05 | covered | C39 (PARK-SIDE-03) | MUST NOT | MUST | same |
| PARK-COND-07 | covered | C103 (PARK-SPEC-09) | SHOULD | MUST | stronger |
| PARK-PULL-03 | covered | C91 (PARK-EMER-04) | SHOULD | MUST | stronger |
| PARK-PULL-04 | covered | C91 (PARK-EMER-04) | MUST NOT | MUST | same |
| PARK-PULL-08 | partial (condition) | C91 (PARK-EMER-04) | MUST NOT | MUST | same |
| PARK-PULL-09 | covered | C50 (PARK-CTRL-02) | MAY | MUST | stronger |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-DOOR-02 | C12 (PARK-DOOR-01) | INSTRUCTION | REQUIREMENT |
| PARK-COND-07 | C103 (PARK-SPEC-09) | ADVICE | INSTRUCTION |
| PARK-PULL-03 | C91 (PARK-EMER-04) | ADVICE | INSTRUCTION |
| PARK-PULL-07 | C50 (PARK-CTRL-02) | INSTRUCTION | REQUIREMENT |
| PARK-PULL-09 | C50 (PARK-CTRL-02) | PERMISSION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (19)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C3 (PARK-LOC-03) | for some reason | (none) |
| PARK-LOC-03 | C4 (PARK-LOC-04) | clear view; on a curve; on a hill | (none) |
| PARK-DOOR-01 | C12 (PARK-DOOR-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-02 | C12 (PARK-DOOR-01) | extra precautions | (none) |
| PARK-DOOR-03 | C14 (PARK-DOOR-03) | next to traffic | (none) |
| PARK-DOOR-04 | C106 (PARK-SPEC-12) | if possible | (none) |
| PARK-PAR-08 | C28 (PARK-PAR-07), C29 (PARK-PAR-08) | carefully | slowly |
| PARK-PAR-09 | C33 (PARK-PAR-12) | leave room for the vehicle in front or behind to pull out | (none) |
| PARK-SEC-01 | C30 (PARK-PAR-09) | properly | (none) |
| PARK-RS-01 | C37 (PARK-SIDE-01) | the way is clear | (none) |
| PARK-RS-10 | C37 (PARK-SIDE-01) | there is a chance of | (none) |
| PARK-OUT-01 | C44 (PARK-EXIT-01) | when it is safe | the way is clear |
| PARK-OUT-08 | C45 (PARK-EXIT-02) | the correct gear | (none) |
| PARK-COND-01 | C98 (PARK-SPEC-04) | wait for the fog to lift | decreasing rapidly; too dense to continue; safe parking area |
| PARK-COND-04 | C100 (PARK-SPEC-06) | an opportunity; wait for conditions to improve | near zero; decreasing rapidly; safe parking area |
| PARK-COND-05 | C103 (PARK-SPEC-09) | as soon as it is safe to do so | as soon as safely possible |
| PARK-COND-08 | C107 (PARK-SPEC-13) | firmly | (none) |
| PARK-PULL-07 | C50 (PARK-CTRL-02) | safe stop; less traffic | as far right as safely possible; immediate vicinity |
| PARK-PULL-09 | C50 (PARK-CTRL-02) | less traffic | as far right as safely possible; immediate vicinity |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARKING |
| ACCESSIBLE PERMIT | ACCESSIBLE PARKING PERMIT |
| BLIND SPOT | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| MEDIAN | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
