# Field agreement: mto_parking_full-corpus_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_parking_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 88 of 90 (81 covered, 7 partial), 94 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.2% |
| | same polarity (positive vs NOT) | 90.4% |
| | same strength (MUST > SHOULD > MAY) | 96.8% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 2 |
| force | exact | 91.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.9% |
| evidence | block precision · recall · Jaccard | 66.9% · 81.7% · 55.4% |
| | section precision · recall · Jaccard | 77.1% · 95.9% · 74.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 62.4% · 65.3% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 9 |
| vocabulary | gold terms mapped | 7 of 11 (63.6%) |
| | extracted terms with no gold equivalent | 7 of 14 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-13 | covered | C124 (PARK-SPEC-16) | MUST NOT | MUST | same |
| PARK-LOC-14 | covered | C113 (PARK-SPEC-05) | MUST NOT | MUST | same |
| PARK-LOC-15 | partial (condition) | C117 (PARK-SPEC-09) | MUST NOT | MUST | same |
| PARK-LOC-15 | partial (condition) | C119 (PARK-SPEC-11) | MUST NOT | MUST | same |
| PARK-DOOR-01 | covered | C21 (PARK-POST-01) | MUST NOT | MUST | same |
| PARK-PAR-07 | covered | C34 (PARK-PAR-08) | MUST NOT | MUST | same |
| PARK-RS-05 | covered | C44 (PARK-ROAD-03) | MUST NOT | MUST | same |
| PARK-COND-07 | covered | C122 (PARK-SPEC-14) | SHOULD | MUST | stronger |
| PARK-PULL-03 | covered | C104 (PARK-EMRG-04) | SHOULD | MUST | stronger |
| PARK-PULL-04 | covered | C104 (PARK-EMRG-04) | MUST NOT | MUST | same |
| PARK-PULL-08 | covered | C104 (PARK-EMRG-04) | MUST NOT | MUST | same |
| PARK-PULL-09 | covered | C98 (PARK-POL-02) | MAY | MUST | stronger |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-SIGN-01) | INSTRUCTION | REQUIREMENT |
| PARK-DOOR-02 | C21 (PARK-POST-01) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-01 | C51 (PARK-LEAVE-01) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-09 | C51 (PARK-LEAVE-01) | INSTRUCTION | REQUIREMENT |
| PARK-COND-07 | C122 (PARK-SPEC-14) | ADVICE | INSTRUCTION |
| PARK-PULL-03 | C104 (PARK-EMRG-04) | ADVICE | INSTRUCTION |
| PARK-PULL-07 | C98 (PARK-POL-02) | INSTRUCTION | REQUIREMENT |
| PARK-PULL-09 | C98 (PARK-POL-02) | PERMISSION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (18)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C7 (PARK-LOC-02) | for some reason | (none) |
| PARK-LOC-03 | C8 (PARK-LOC-03) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-13 | C124 (PARK-SPEC-16) | has trouble | as quickly as possible |
| PARK-DOOR-01 | C21 (PARK-POST-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-02 | C21 (PARK-POST-01) | extra precautions | (none) |
| PARK-DOOR-03 | C23 (PARK-POST-03) | next to traffic | only long enough |
| PARK-DOOR-04 | C125 (PARK-SPEC-17) | if possible | (none) |
| PARK-PAR-08 | C35 (PARK-PAR-09), C36 (PARK-PAR-10) | carefully | slowly; room for vehicles ahead or behind to pull out |
| PARK-SEC-01 | C37 (PARK-PAR-11), C41 (PARK-HILL-04) | properly | (none) |
| PARK-RS-01 | C42 (PARK-ROAD-01) | the way is clear | (none) |
| PARK-RS-10 | C42 (PARK-ROAD-01) | there is a chance of | (none) |
| PARK-OUT-08 | C52 (PARK-LEAVE-02) | the correct gear | (none) |
| PARK-COND-01 | C117 (PARK-SPEC-09) | wait for the fog to lift | decreasing rapidly; too dense to continue; a safe parking area |
| PARK-COND-03 | C124 (PARK-SPEC-16) | first sign of vehicle trouble | as quickly as possible |
| PARK-COND-04 | C119 (PARK-SPEC-11) | an opportunity; wait for conditions to improve | near zero; decreasing rapidly; a safe parking area; if possible |
| PARK-COND-05 | C122 (PARK-SPEC-14) | as soon as it is safe to do so | as soon as safely possible |
| PARK-PULL-07 | C98 (PARK-POL-02) | safe stop; less traffic | as far right as safely possible; where possible; in the immediate vicinity |
| PARK-PULL-09 | C98 (PARK-POL-02) | less traffic | as far right as safely possible; where possible; in the immediate vicinity |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| INTERSECTION STOP POSITION | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
| SCHOOL BUS | (no gold equivalent) |
| MEDIAN STRIP | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| FREEWAY | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
