# Field agreement: mto_parking_no-images_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_parking_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · parking · no-images |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 81 of 90 (58 covered, 23 partial), 91 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 95.6% |
| | same polarity (positive vs NOT) | 96.7% |
| | same strength (MUST > SHOULD > MAY) | 98.9% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 3 |
| force | exact | 94.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 85.7% |
| evidence | block precision · recall · Jaccard | 79.4% · 80.5% · 64.9% |
| | section precision · recall · Jaccard | 87.7% · 95.7% · 85.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 66.4% · 66.7% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 5 of 11 (45.5%) |
| | extracted terms with no gold equivalent | 1 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-12 | covered | C65 (PARK-SAFE-03) | MUST | MUST NOT | same |
| PARK-DOOR-02 | partial (action) | C14 (PARK-EXIT-01) | MUST | MUST NOT | same |
| PARK-PAR-09 | partial (actor) | C93 (PARK-TEST-08) | MUST | MUST NOT | same |
| PARK-COND-07 | partial (condition) | C75 (PARK-BRDN-02) | SHOULD | MUST | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-SITE-01) | INSTRUCTION | REQUIREMENT |
| PARK-ACC-01 | C11 (PARK-ACCS-01) | REQUIREMENT | INSTRUCTION |
| PARK-ACC-02 | C11 (PARK-ACCS-01) | REQUIREMENT | INSTRUCTION |
| PARK-DOOR-02 | C14 (PARK-EXIT-01) | INSTRUCTION | REQUIREMENT |
| PARK-COND-07 | C75 (PARK-BRDN-02) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C34 (PARK-STOP-04) | for some reason | (none) |
| PARK-LOC-03 | C3 (PARK-SITE-03) | on a curve; on a hill | clear view |
| PARK-LOC-13 | C50 (PARK-NOST-04) | has trouble | (none) |
| PARK-DOOR-01 | C14 (PARK-EXIT-01) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-02 | C14 (PARK-EXIT-01) | extra precautions | (none) |
| PARK-DOOR-03 | C16 (PARK-EXIT-03) | next to traffic | only as long as needed |
| PARK-SEC-01 | C26 (PARK-PARA-07), C30 (PARK-HILL-04) | properly | (none) |
| PARK-RS-09 | C41 (PARK-STOP-11) | in the appropriate direction; on a hill | (none) |
| PARK-RS-10 | C86 (PARK-TEST-01) | there is a chance of | (none) |
| PARK-OUT-08 | C96 (PARK-TEST-11) | the correct gear | (none) |
| PARK-COND-01 | C68 (PARK-WX-01) | wait for the fog to lift | decreasing rapidly; too dense to continue; safe parking area |
| PARK-COND-04 | C71 (PARK-WX-04) | an opportunity | near zero; decreasing rapidly; safe parking area; conditions to improve |
| PARK-COND-05 | C75 (PARK-BRDN-02) | as soon as it is safe to do so | as soon as safely possible |
| PARK-PULL-06 | C51 (PARK-PULL-01) | as far to the right as it is safe to do so | as far to the right as can be done safely |
| PARK-PULL-07 | C62 (PARK-PULL-12) | safe stop; where possible; less traffic; immediate vicinity | the shoulder can be used safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ROADSIDE STOP | ROADSIDE STOP |
| PARALLEL PARKING | PARALLEL PARKING |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| DUTCH REACH | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
