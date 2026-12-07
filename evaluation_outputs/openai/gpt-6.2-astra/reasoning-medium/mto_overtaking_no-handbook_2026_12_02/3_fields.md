# Field agreement: mto_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 33 of 77 (19 covered, 14 partial), 38 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 73.7% |
| | same polarity (positive vs NOT) | 79.0% |
| | same strength (MUST > SHOULD > MAY) | 89.5% |
| | stronger · weaker · not a valid modal | 3 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 5 |
| force | exact | 68.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 73.7% |
| | whole actor | 44.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 21.4% · 20.0% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 6 of 22 (27.3%) |
| | extracted terms with no gold equivalent | 2 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C4 (PASS-GEN-04) | MUST | MUST NOT | same |
| PASS-PROC-01 | partial (condition) | C1 (PASS-GEN-01) | MUST | MUST NOT | same |
| PASS-PROC-03 | partial (condition) | C7 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C9 (PASS-PROC-05) | MUST NOT | MUST | same |
| PASS-LOC-07 | covered | C24 (PASS-SIDE-04) | MAY ONLY | MUST NOT | stronger |
| PASS-SIDE-01 | covered | C36 (PASS-TRAM-01) | MAY | MUST NOT | stronger |
| PASS-SIDE-03 | partial (exception) | C36 (PASS-TRAM-01) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (condition) | C28 (PASS-USER-04) | MUST | MUST NOT | same |
| PASS-USER-09 | covered | C29 (PASS-USER-05) | SHOULD | MUST | stronger |
| PASS-USER-13 | partial (strength) | C40 (PASS-PLOW-02) | MUST NOT | SHOULD NOT | weaker |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C7 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C7 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C7 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C11 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C15 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-07 | C24 (PASS-SIDE-04) | PERMISSION | REQUIREMENT |
| PASS-SIDE-01 | C36 (PASS-TRAM-01) | PERMISSION | REQUIREMENT |
| PASS-USER-09 | C29 (PASS-USER-05) | ADVICE | INSTRUCTION |
| PASS-USER-13 | C40 (PASS-PLOW-02) | INSTRUCTION | ADVICE |
| PASS-USER-14 | C39 (PASS-PLOW-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (10)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-03 | C4 (PASS-GEN-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C14 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C12 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C11 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C18 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C17 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C29 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-12 | C31 (PASS-USER-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-24 | C26 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | safely free |
| PASS-GEN-02 | C4 (PASS-GEN-04) | in doubt; safely | enough time and space |
| PASS-GEN-03 | C4 (PASS-GEN-04) | safely | enough time and space |
| PASS-PROC-01 | C1 (PASS-GEN-01), C6 (PASS-PROC-02), C7 (PASS-PROC-03) | the way is clear | safely free; may affect the operation of another vehicle |
| PASS-LOC-03 | C11 (PASS-LOC-01) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | could present a hazard |
| PASS-USER-01 | C25 (PASS-USER-01) | where practical | as nearly as may be practicable |
| PASS-USER-09 | C29 (PASS-USER-05) | limited speed; anticipate | extra time and distance |
| PASS-USER-12 | C31 (PASS-USER-07) | as much distance as possible | slow down; plenty of room |
| PASS-USER-17 | C38 (PASS-TRAM-03) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-25 | C34 (PASS-BUS-02) | a safe distance | (none) |
| PASS-BEING-01 | C42 (PASS-BEING-01) | move to the right; wants to pass; in safety | as nearly as possible |
| PASS-BEING-05 | C45 (PASS-BEING-04) | be prepared to slow down | needs space; if necessary |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-NIGHT-01 | C41 (PASS-LIGHT-01) | Two demerit points for failing to lower headlight beam. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| SAFETY ZONE | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| MEDIAN | MEDIAN STRIP |
