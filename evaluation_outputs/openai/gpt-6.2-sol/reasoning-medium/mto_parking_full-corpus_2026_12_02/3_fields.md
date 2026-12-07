# Field agreement: mto_parking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 83 of 90 (74 covered, 9 partial), 90 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.3% |
| | same polarity (positive vs NOT) | 97.8% |
| | same strength (MUST > SHOULD > MAY) | 95.6% |
| | stronger · weaker · not a valid modal | 2 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 94.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 96.7% |
| | whole actor | 82.2% |
| evidence | block precision · recall · Jaccard | 78.9% · 81.1% · 64.4% |
| | section precision · recall · Jaccard | 89.1% · 93.6% · 83.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 70.0% · 60.7% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 5 |
| vocabulary | gold terms mapped | 4 of 11 (36.4%) |
| | extracted terms with no gold equivalent | 5 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-DOOR-02 | partial (action) | C23 (PARK-VEH-03) | MUST | MUST NOT | same |
| PARK-PAR-07 | covered | C83 (PARK-TEST-06) | MUST NOT | MUST | same |
| PARK-COND-04 | partial (strength) | C70 (PARK-SPEC-17) | MUST | SHOULD | weaker |
| PARK-COND-07 | covered | C71 (PARK-SPEC-18) | SHOULD | MUST | stronger |
| PARK-PULL-07 | partial (strength) | C66 (PARK-SPEC-13) | MUST | SHOULD | weaker |
| PARK-PULL-09 | covered | C66 (PARK-SPEC-13) | MAY | SHOULD | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-DOOR-02 | C23 (PARK-VEH-03) | INSTRUCTION | REQUIREMENT |
| PARK-COND-04 | C70 (PARK-SPEC-17) | INSTRUCTION | ADVICE |
| PARK-COND-07 | C71 (PARK-SPEC-18) | ADVICE | INSTRUCTION |
| PARK-PULL-07 | C66 (PARK-SPEC-13) | INSTRUCTION | ADVICE |
| PARK-PULL-09 | C66 (PARK-SPEC-13) | PERMISSION | ADVICE |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-DOOR-01 | C23 (PARK-VEH-03) | DRIVER | OCCUPANT | yes (DRIVER) |
| PARK-DOOR-02 | C23 (PARK-VEH-03) | DRIVER | OCCUPANT | yes (DRIVER) |
| PARK-DOOR-03 | C25 (PARK-VEH-05) | DRIVER | OCCUPANT | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C3 (PARK-LOC-03) | for some reason | (none) |
| PARK-LOC-03 | C4 (PARK-LOC-04) | on a curve; on a hill | clear view |
| PARK-LOC-13 | C74 (PARK-SPEC-21) | has trouble | (none) |
| PARK-DOOR-01 | C23 (PARK-VEH-03) | endanger any other person or vehicle; interfere with traffic | extra care |
| PARK-DOOR-03 | C25 (PARK-VEH-05) | next to traffic | (none) |
| PARK-SEC-01 | C36 (PARK-PARA-07), C40 (PARK-HILL-04) | properly | (none) |
| PARK-RS-10 | C78 (PARK-TEST-01) | there is a chance of | (none) |
| PARK-OUT-05 | C52 (PARK-ROAD-12), C87 (PARK-TEST-10) | moderately; normal traffic speed | accelerate smoothly; blend with the surrounding traffic; accelerate smoothly to blend with traffic |
| PARK-OUT-08 | C87 (PARK-TEST-10) | the correct gear | accelerate smoothly to blend with traffic |
| PARK-COND-01 | C68 (PARK-SPEC-15) | wait for the fog to lift | decreasing rapidly; too dense to continue; safe parking area if possible |
| PARK-COND-03 | C73 (PARK-SPEC-20) | first sign of vehicle trouble | as quickly as possible |
| PARK-COND-04 | C70 (PARK-SPEC-17) | an opportunity | near zero; decreasing rapidly; safe parking area; conditions to improve |
| PARK-COND-05 | C71 (PARK-SPEC-18) | as soon as it is safe to do so | as soon as safely possible; preferably off the road |
| PARK-PULL-07 | C66 (PARK-SPEC-13) | safe stop; immediate vicinity | where possible; immediately nearby; less traffic |
| PARK-PULL-09 | C66 (PARK-SPEC-13) | immediate vicinity | where possible; immediately nearby; less traffic |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OCCUPANT | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PARALLEL PARK | PARALLEL PARKING |
| BLIND SPOT | (no gold equivalent) |
| DUTCH REACH | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
