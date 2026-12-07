# Field agreement: mto_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 29 of 77 (21 covered, 8 partial), 31 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.4% |
| | same polarity (positive vs NOT) | 87.1% |
| | same strength (MUST > SHOULD > MAY) | 90.3% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 4 |
| force | exact | 71.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 74.2% |
| | whole actor | 58.1% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 37.2% · 42.9% |
| penalty | gold penalties kept | 2 of 4 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 4 of 22 (18.2%) |
| | extracted terms with no gold equivalent | 6 of 10 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | covered | C5 (PASS-PROC-02) | MUST NOT | MUST | same |
| PASS-GEN-03 | partial (condition) | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C7 (PASS-PROC-04) | MUST NOT | MUST | same |
| PASS-LOC-07 | covered | C20 (PASS-SIDE-02) | MAY ONLY | MUST NOT | stronger |
| PASS-SIDE-01 | partial (condition) | C19 (PASS-SIDE-01) | MAY | MAY ONLY | same |
| PASS-USER-13 | partial (strength) | C33 (PASS-USER-13) | MUST NOT | SHOULD NOT | weaker |
| PASS-USER-17 | partial (strength) | C29 (PASS-USER-09) | MUST | MAY | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C5 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C5 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C9 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C13 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-07 | C20 (PASS-SIDE-02) | PERMISSION | REQUIREMENT |
| PASS-USER-13 | C33 (PASS-USER-13) | INSTRUCTION | ADVICE |
| PASS-USER-14 | C32 (PASS-USER-12) | INSTRUCTION | REQUIREMENT |
| PASS-USER-17 | C29 (PASS-USER-09) | INSTRUCTION | PERMISSION |

## Actor differences (head term) (8)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C7 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C5 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C7 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C7 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C8 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C35 (PASS-USER-15) | PASSER | DRIVER | yes (DRIVER) |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C5 (PASS-PROC-02) | sure; without danger | can be made with safety |
| PASS-GEN-03 | C2 (PASS-GEN-02) | enough space and time | a sufficient distance to complete the pass safely |
| PASS-PROC-01 | C4 (PASS-PROC-01), C7 (PASS-PROC-04), C5 (PASS-PROC-02) | the way is clear | can be made with safety |
| PASS-LOC-03 | C9 (PASS-LOC-01) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | within a distance that would create a potential hazard |
| PASS-USER-01 | C21 (PASS-USER-01) | where practical | as nearly as practicable |
| PASS-USER-17 | C29 (PASS-USER-09) | be prepared for pedestrians to make sudden or unexpected moves | with caution; at a reasonable speed |
| PASS-USER-18 | C30 (PASS-USER-10) | reduce speed | slow down and proceed with caution; having due regard for traffic, highway conditions and weather |
| PASS-USER-20 | C31 (PASS-USER-11) | well in advance; it is not safe to do so | the lane change cannot be made safely |
| PASS-USER-25 | C25 (PASS-USER-05) | a safe distance | (none) |
| PASS-BEING-01 | C36 (PASS-BEING-01) | wants to pass; in safety | turn out to the right |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-18 | C30 (PASS-USER-10) | A fine and three demerit points for a first offence; higher fines and up to six months in jail for further offences. |
| PASS-USER-20 | C31 (PASS-USER-11) | A fine and three demerit points for a first offence; higher fines and up to six months in jail for further offences. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ROADWAY | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CYCLIST | CYCLIST |
| SAFETY ZONE | (no gold equivalent) |
| SCHOOL BUS | SCHOOL BUS |
| BUS BAY | (no gold equivalent) |
| YIELD-TO-BUS SIGN | (no gold equivalent) |
| DO NOT PASS SIGN | (no gold equivalent) |
| ECHELON FORMATION | (no gold equivalent) |
