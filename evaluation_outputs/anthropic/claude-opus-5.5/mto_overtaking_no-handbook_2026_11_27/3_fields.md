# Field agreement: mto_overtaking_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_overtaking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 28 of 77 (16 covered, 12 partial), 30 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 93.3% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 3 |
| force | exact | 63.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 96.7% |
| | whole actor | 83.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 21.4% · 25.0% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 5 |
| vocabulary | gold terms mapped | 11 of 22 (50.0%) |
| | extracted terms with no gold equivalent | 7 of 18 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C5 (PASS-PROC-02) | MUST NOT | MUST | same |
| PASS-SIDE-01 | partial (condition) | C18 (PASS-SIDE-01) | MAY | MAY ONLY | same |
| PASS-SIDE-03 | covered | C26 (PASS-USER-07) | MUST | MUST NOT | same |
| PASS-USER-10 | partial (strength) | C31 (PASS-USER-12) | MUST NOT | SHOULD | weaker |
| PASS-USER-17 | partial (strength) | C25 (PASS-USER-06) | MUST | MAY | weaker |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-04 | C36 (PASS-BEING-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C5 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C5 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C6 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C9 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C12 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C26 (PASS-USER-07) | REQUIREMENT | INSTRUCTION |
| PASS-USER-10 | C31 (PASS-USER-12) | INSTRUCTION | ADVICE |
| PASS-USER-17 | C25 (PASS-USER-06) | INSTRUCTION | PERMISSION |
| PASS-BEING-02 | C34 (PASS-BEING-03) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-02 | C16 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | safely free |
| PASS-GEN-04 | C36 (PASS-BEING-05) | preparing to turn left | normal speed of traffic; where practicable; as close as practicable |
| PASS-PROC-01 | C4 (PASS-PROC-01), C5 (PASS-PROC-02) | the way is clear | (none) |
| PASS-LOC-03 | C9 (PASS-LOC-01) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | view is obstructed so as to create a potential hazard |
| PASS-USER-01 | C20 (PASS-USER-01) | where practical | as nearly as practicable; safely past |
| PASS-USER-07 | C29 (PASS-USER-10) | closely | (none) |
| PASS-USER-17 | C25 (PASS-USER-06) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-18 | C27 (PASS-USER-08) | reduce speed | slow down; with caution |
| PASS-USER-20 | C28 (PASS-USER-09) | well in advance; it is not safe to do so | if it can be done safely |
| PASS-USER-24 | C21 (PASS-USER-02) | it is possible to change lanes | too narrow to share |
| PASS-USER-25 | C22 (PASS-USER-03), C23 (PASS-USER-04) | a safe distance | (none) |
| PASS-BEING-01 | C32 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| SHOULDER | (no gold equivalent) |
| BROKEN LINE | BROKEN LINE |
| SOLID LINE | SOLID LINE |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| LEVEL RAILWAY CROSSING | (no gold equivalent) |
| SCHOOL BUS | SCHOOL BUS |
| STREETCAR | STREETCAR |
| SAFETY ISLAND | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| DO NOT PASS SIGN | (no gold equivalent) |
| NO PASSING ZONE SIGN | (no gold equivalent) |
| LARGE VEHICLE | LARGE VEHICLE |
| SLOW-MOVING VEHICLE | (no gold equivalent) |
