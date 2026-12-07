# Field agreement: mto_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 38 of 77 (24 covered, 14 partial), 45 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 88.9% |
| | same strength (MUST > SHOULD > MAY) | 88.9% |
| | stronger · weaker · not a valid modal | 3 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 5 |
| force | exact | 71.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 48.9% |
| | whole actor | 33.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 28.1% · 18.8% |
| penalty | gold penalties kept | 2 of 5 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 22 (31.8%) |
| | extracted terms with no gold equivalent | 3 of 10 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C3 (PASS-GEN-03) | MUST | MUST NOT | same |
| PASS-PROC-03 | partial (condition) | C8 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C10 (PASS-PROC-05) | MUST NOT | MUST | same |
| PASS-LOC-07 | covered | C35 (PASS-SIDE-04) | MAY ONLY | MUST NOT | stronger |
| PASS-SIDE-01 | covered | C50 (PASS-TRAN-01) | MAY | MUST | stronger |
| PASS-SIDE-05 | partial (exception) | C1 (PASS-GEN-01) | SHOULD | MUST | stronger |
| PASS-USER-04 | partial (actor) | C42 (PASS-USER-01) | MUST | MUST NOT | same |
| PASS-USER-13 | partial (strength) | C56 (PASS-SERV-01) | MUST NOT | SHOULD NOT | weaker |
| PASS-USER-17 | partial (strength) | C52 (PASS-TRAN-03) | MUST | MAY | weaker |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C8 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C8 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C8 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C14 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C15 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-07 | C35 (PASS-SIDE-04) | PERMISSION | REQUIREMENT |
| PASS-SIGN-03 | C29 (PASS-MARK-08) | REQUIREMENT | INSTRUCTION |
| PASS-SIDE-01 | C50 (PASS-TRAN-01) | PERMISSION | REQUIREMENT |
| PASS-SIDE-05 | C1 (PASS-GEN-01) | ADVICE | REQUIREMENT |
| PASS-USER-13 | C56 (PASS-SERV-01) | INSTRUCTION | ADVICE |
| PASS-USER-14 | C57 (PASS-SERV-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-17 | C52 (PASS-TRAN-03) | INSTRUCTION | PERMISSION |

## Actor differences (head term) (23)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C16 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C14 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C15 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C26 (PASS-MARK-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C35 (PASS-SIDE-04) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |
| PASS-LOC-07 | C35 (PASS-SIDE-04) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |
| PASS-MARK-01 | C24 (PASS-MARK-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C25 (PASS-MARK-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C22 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C32 (PASS-SIDE-01) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |
| PASS-SIDE-01 | C33 (PASS-SIDE-02) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |
| PASS-SIDE-01 | C34 (PASS-SIDE-03) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |
| PASS-SIDE-01 | C50 (PASS-TRAN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C50 (PASS-TRAN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-05 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-01 | C37 (PASS-CYCL-01) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |
| PASS-USER-02 | C41 (PASS-CYCL-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C42 (PASS-USER-01) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |
| PASS-USER-09 | C44 (PASS-USER-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C56 (PASS-SERV-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-14 | C57 (PASS-SERV-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-24 | C38 (PASS-CYCL-02) | DRIVER | PASSER driving a motor vehicle | yes (DRIVER) |

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure; without danger | safely free of approaching traffic; safely free of overtaking traffic |
| PASS-GEN-03 | C3 (PASS-GEN-03) | enough space and time | far enough ahead to complete the pass safely; room to get back into the traffic lane without cutting anyone off |
| PASS-PROC-01 | C7 (PASS-PROC-02), C8 (PASS-PROC-03) | the way is clear | may be affected |
| PASS-LOC-03 | C14 (PASS-LOC-01), C15 (PASS-LOC-02) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | within a distance that would create a hazard; within a distance that would create a hazard |
| PASS-SIDE-02 | C36 (PASS-SIDE-05) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-01 | C37 (PASS-CYCL-01) | where practical | as nearly as practicable; safely past |
| PASS-USER-09 | C44 (PASS-USER-03) | limited speed; anticipate | extra time and distance |
| PASS-USER-12 | C47 (PASS-USER-06) | as much distance as possible | slow down; plenty of room |
| PASS-USER-17 | C52 (PASS-TRAN-03) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed; due caution |
| PASS-USER-18 | C58 (PASS-SERV-03) | reduce speed | slow down; with caution giving due regard to traffic, road and weather conditions |
| PASS-USER-20 | C59 (PASS-SERV-04) | well in advance; it is not safe to do so | if that can be done safely |
| PASS-USER-25 | C54 (PASS-TRAN-05) | a safe distance | (none) |
| PASS-BEING-01 | C60 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-NIGHT-01 | C12 (PASS-PROC-07) | Two demerit points for failing to lower headlight beam. |
| PASS-USER-18 | C58 (PASS-SERV-03) | A fine and three demerit points for a first offence; higher fines and up to six months in jail for further offences. |
| PASS-USER-20 | C59 (PASS-SERV-04) | A fine and three demerit points for a first offence; higher fines and up to six months in jail for further offences. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CROSSWALK | CROSSWALK |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| SAFETY ISLAND | (no gold equivalent) |
| ECHELON FORMATION | (no gold equivalent) |
