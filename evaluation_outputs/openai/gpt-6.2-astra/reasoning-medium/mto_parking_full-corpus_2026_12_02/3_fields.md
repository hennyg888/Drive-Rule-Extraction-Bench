# Field agreement: mto_parking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_parking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 84 of 90 (75 covered, 9 partial), 89 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.5% |
| | same polarity (positive vs NOT) | 88.8% |
| | same strength (MUST > SHOULD > MAY) | 97.8% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 5 |
| force | exact | 96.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.9% |
| evidence | block precision · recall · Jaccard | 69.7% · 83.4% · 58.5% |
| | section precision · recall · Jaccard | 77.0% · 98.2% · 75.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 55.8% · 60.8% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 10 |
| vocabulary | gold terms mapped | 5 of 11 (45.5%) |
| | extracted terms with no gold equivalent | 2 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-13 | covered | C72 (PARK-SPEC-17) | MUST NOT | MUST | same |
| PARK-LOC-15 | partial (condition) | C67 (PARK-SPEC-12) | MUST NOT | MUST | same |
| PARK-LOC-15 | partial (condition) | C68 (PARK-SPEC-13) | MUST NOT | MUST | same |
| PARK-LOC-17 | covered | C8 (PARK-LOC-03) | SHOULD NOT | SHOULD | same |
| PARK-DOOR-01 | covered | C22 (PARK-DOOR-01) | MUST NOT | MUST | same |
| PARK-PAR-07 | covered | C35 (PARK-PARA-08) | MUST NOT | MUST | same |
| PARK-PAR-09 | covered | C37 (PARK-PARA-10) | MUST | MUST NOT | same |
| PARK-RS-05 | covered | C47 (PARK-STOP-04) | MUST NOT | MUST | same |
| PARK-COND-07 | partial (condition) | C70 (PARK-SPEC-15) | SHOULD | MUST | stronger |
| PARK-PULL-03 | partial (action) | C63 (PARK-SPEC-08) | SHOULD | MUST | stronger |
| PARK-PULL-04 | partial (exception) | C63 (PARK-SPEC-08) | MUST NOT | MUST | same |
| PARK-PULL-08 | covered | C63 (PARK-SPEC-08) | MUST NOT | MUST | same |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-DOOR-02 | C22 (PARK-DOOR-01) | INSTRUCTION | REQUIREMENT |
| PARK-COND-07 | C70 (PARK-SPEC-15) | ADVICE | INSTRUCTION |
| PARK-PULL-03 | C63 (PARK-SPEC-08) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (19)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C11 (PARK-LOC-06) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-13 | C72 (PARK-SPEC-17) | has trouble | as quickly as possible |
| PARK-DOOR-01 | C22 (PARK-DOOR-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-02 | C22 (PARK-DOOR-01) | extra precautions | (none) |
| PARK-DOOR-03 | C24 (PARK-DOOR-03) | next to traffic | (none) |
| PARK-DOOR-04 | C73 (PARK-SPEC-18) | if possible | (none) |
| PARK-PAR-08 | C36 (PARK-PARA-09), C38 (PARK-PARA-11) | carefully | slowly; room |
| PARK-SEC-01 | C39 (PARK-PARA-12), C43 (PARK-HILL-04) | properly | (none) |
| PARK-RS-01 | C45 (PARK-STOP-02) | the way is clear | (none) |
| PARK-RS-10 | C45 (PARK-STOP-02) | there is a chance of | (none) |
| PARK-OUT-01 | C51 (PARK-EXIT-01) | when it is safe | the way is clear |
| PARK-OUT-05 | C54 (PARK-EXIT-04) | smoothly | normal traffic speed; moderately; if necessary |
| PARK-OUT-08 | C52 (PARK-EXIT-02) | the correct gear | (none) |
| PARK-COND-01 | C67 (PARK-SPEC-12) | wait for the fog to lift | decreasing rapidly; too dense to continue; safe parking area |
| PARK-COND-03 | C72 (PARK-SPEC-17) | first sign of vehicle trouble | as quickly as possible |
| PARK-COND-04 | C68 (PARK-SPEC-13) | an opportunity; wait for conditions to improve | near zero; decreasing rapidly; safe parking area |
| PARK-COND-05 | C70 (PARK-SPEC-15) | as soon as it is safe to do so | as soon as safely possible |
| PARK-COND-06 | C71 (PARK-SPEC-16) | safe stop | safely |
| PARK-COND-08 | C74 (PARK-SPEC-19) | firmly | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CROSSWALK | CROSSWALK |
| ACCESSIBLE PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARK | PARALLEL PARKING |
| BLIND SPOT | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| BIKE BOX | BIKE BOX |
