# Field agreement: mto_parking_full-corpus_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_parking_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 86 of 90 (71 covered, 15 partial), 93 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 94.6% |
| | same polarity (positive vs NOT) | 97.9% |
| | same strength (MUST > SHOULD > MAY) | 96.8% |
| | stronger · weaker · not a valid modal | 2 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 94.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.9% |
| evidence | block precision · recall · Jaccard | 76.7% · 82.3% · 62.5% |
| | section precision · recall · Jaccard | 86.3% · 94.6% · 81.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 71.3% · 63.9% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 7 |
| vocabulary | gold terms mapped | 7 of 11 (63.6%) |
| | extracted terms with no gold equivalent | 7 of 14 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-16 | covered | C64 (PARK-LOC-01) | MUST | MUST NOT | same |
| PARK-PAR-07 | partial (condition) | C39 (PARK-TEST-04) | MUST NOT | MUST | same |
| PARK-RS-03 | partial (strength) | C52 (PARK-STOP-07) | MUST | SHOULD | weaker |
| PARK-COND-07 | covered | C89 (PARK-FAIL-02) | SHOULD | MUST | stronger |
| PARK-PULL-09 | covered | C70 (PARK-PULL-01) | MAY | MUST | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C1 (PARK-BASE-01) | INSTRUCTION | REQUIREMENT |
| PARK-RS-03 | C52 (PARK-STOP-07) | INSTRUCTION | ADVICE |
| PARK-COND-07 | C89 (PARK-FAIL-02) | ADVICE | INSTRUCTION |
| PARK-PULL-07 | C70 (PARK-PULL-01) | INSTRUCTION | REQUIREMENT |
| PARK-PULL-09 | C70 (PARK-PULL-01) | PERMISSION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C3 (PARK-BASE-03) | for some reason | (none) |
| PARK-LOC-03 | C4 (PARK-BASE-04) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-13 | C92 (PARK-FAIL-05) | has trouble | (none) |
| PARK-DOOR-01 | C26 (PARK-DOOR-02) | endanger any other person or vehicle; interfere with traffic | (none) |
| PARK-DOOR-03 | C28 (PARK-DOOR-04) | next to traffic | only long enough |
| PARK-SEC-01 | C34 (PARK-PARA-06), C45 (PARK-HILL-04) | properly | (none) |
| PARK-RS-10 | C56 (PARK-STOP-11) | there is a chance of | (none) |
| PARK-OUT-08 | C63 (PARK-JOIN-05) | the correct gear | (none) |
| PARK-COND-01 | C83 (PARK-WEAT-01) | wait for the fog to lift | visibility is decreasing rapidly; too dense to continue; safe parking area |
| PARK-COND-04 | C85 (PARK-WEAT-03) | an opportunity | near zero; decreasing rapidly; if possible; safe parking area; conditions to improve |
| PARK-COND-05 | C89 (PARK-FAIL-02) | as soon as it is safe to do so | as soon as safely possible |
| PARK-PULL-07 | C70 (PARK-PULL-01) | safe stop; less traffic; immediate vicinity | as far right as safely possible; where possible; nearby |
| PARK-PULL-09 | C70 (PARK-PULL-01) | less traffic; immediate vicinity | as far right as safely possible; where possible; nearby |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| BIKE BOX | BIKE BOX |
| ROUNDABOUT | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARKING | PARALLEL PARKING |
| ROADSIDE STOP | ROADSIDE STOP |
| PARKING PERMISSION SIGN | (no gold equivalent) |
| NO STOPPING SIGN | (no gold equivalent) |
| NO STANDING SIGN | (no gold equivalent) |
| NO PARKING SIGN | (no gold equivalent) |
