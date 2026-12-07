# Field agreement: mto_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 33 of 77 (22 covered, 11 partial), 40 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 85.0% |
| | same strength (MUST > SHOULD > MAY) | 90.0% |
| | stronger · weaker · not a valid modal | 3 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 4 |
| force | exact | 67.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 77.5% |
| | whole actor | 62.5% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 35.7% · 23.8% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 3 of 22 (13.6%) |
| | extracted terms with no gold equivalent | 6 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | partial (condition) | C6 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C9 (PASS-PROC-06) | MUST NOT | MUST | same |
| PASS-LOC-07 | covered | C24 (PASS-SIDE-04) | MAY ONLY | MUST NOT | stronger |
| PASS-SIDE-01 | covered | C35 (PASS-TRAM-01) | MAY | MUST NOT | stronger |
| PASS-SIDE-03 | covered | C35 (PASS-TRAM-01) | MUST | MUST NOT | same |
| PASS-SIDE-05 | partial (exception) | C2 (PASS-GEN-02) | SHOULD | MUST | stronger |
| PASS-USER-02 | partial (strength) | C27 (PASS-CYCL-03) | MUST NOT | SHOULD NOT | weaker |
| PASS-USER-04 | partial (actor) | C28 (PASS-USER-01) | MUST | MUST NOT | same |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C5 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C6 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C6 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C6 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C8 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C10 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C14 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-07 | C24 (PASS-SIDE-04) | PERMISSION | REQUIREMENT |
| PASS-SIDE-01 | C35 (PASS-TRAM-01) | PERMISSION | REQUIREMENT |
| PASS-SIDE-05 | C2 (PASS-GEN-02) | ADVICE | REQUIREMENT |
| PASS-USER-02 | C27 (PASS-CYCL-03) | INSTRUCTION | ADVICE |
| PASS-USER-14 | C40 (PASS-SPEC-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (9)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C7 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C5 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C6 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C6 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C6 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C9 (PASS-PROC-06) | PASSER | DRIVER of a vehicle with an inside rear-view mirror | yes (DRIVER) |
| PASS-PROC-05 | C9 (PASS-PROC-06) | PASSER | DRIVER of a vehicle with an inside rear-view mirror | yes (DRIVER) |
| PASS-PROC-06 | C8 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | interfere with the safe operation |
| PASS-GEN-03 | C7 (PASS-PROC-04) | enough space and time | enough clear road ahead; return safely |
| PASS-PROC-01 | C4 (PASS-PROC-01), C5 (PASS-PROC-02), C6 (PASS-PROC-03) | the way is clear | can be made in safety; may affect another vehicle |
| PASS-PROC-06 | C8 (PASS-PROC-05) | suddenly | safely clear of it |
| PASS-LOC-03 | C10 (PASS-LOC-01) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | the view ahead is obstructed so that an approaching vehicle could create a hazard |
| PASS-USER-01 | C25 (PASS-CYCL-01) | where practical | as nearly as may be practicable; safely past the bicycle |
| PASS-USER-18 | C38 (PASS-SPEC-01) | reduce speed | slow down; proceed with caution |
| PASS-USER-20 | C39 (PASS-SPEC-02) | well in advance; it is not safe to do so | cannot be made in safety |
| PASS-USER-25 | C33 (PASS-BUS-02) | a safe distance | (none) |
| PASS-BEING-01 | C42 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| EQUESTRIAN | (no gold equivalent) |
| STREETCAR OPERATOR | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| BUS BAY | (no gold equivalent) |
| SAFETY ISLAND | (no gold equivalent) |
| ECHELON FORMATION | (no gold equivalent) |
