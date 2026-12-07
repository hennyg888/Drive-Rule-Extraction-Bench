# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 10 of 52 (3 covered, 7 partial), 15 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 73.3% |
| | same polarity (positive vs NOT) | 80.0% |
| | same strength (MUST > SHOULD > MAY) | 93.3% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 4 |
| force | exact | 20.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 80.0% |
| | whole actor | 80.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 10 of 15 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-02 | partial (exception) | C11 (PASS-MARK-01) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (condition) | C14 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C15 (PASS-SIDE-03) | MAY ONLY | MUST NOT | stronger |
| PASS-BEING-01 | partial (action) | C5 (PASS-BEING-01) | MUST | MUST NOT | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-02 | C11 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C7 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C8 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C6 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C9 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C10 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C6 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C4 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C15 (PASS-SIDE-03) | PERMISSION | REQUIREMENT |
| PASS-USER-19 | C16 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C5 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-02 | C11 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-08 | C16 (PASS-USER-01) | PASSER | DRIVER of a MOTOR VEHICLE | yes (DRIVER) |
| PASS-USER-19 | C16 (PASS-USER-01) | PASSER | DRIVER of a MOTOR VEHICLE | yes (DRIVER) |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-MARK-03 | C12 (PASS-MARK-02) | it is safe | the way is clear |
| PASS-LOC-01 | C7 (PASS-LOC-02), C8 (PASS-LOC-03) | approaching a hill or curve | (none) |
| PASS-LOC-02 | C6 (PASS-LOC-01), C9 (PASS-LOC-04), C10 (PASS-LOC-05) | other hazardous area | (none) |
| PASS-LOC-03 | C6 (PASS-LOC-01) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C3 (PASS-PROC-01), C4 (PASS-PROC-02) | open highway | as soon as safe |
| PASS-SIDE-01 | C14 (PASS-SIDE-02), C15 (PASS-SIDE-03) | safely; open highway | (none) |
| PASS-USER-19 | C16 (PASS-USER-01) | leave space | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PASS | PASS |
| DRIVER | DRIVER |
| MOTOR VEHICLE | (no gold equivalent) |
| CYCLIST | BICYCLIST |
| BICYCLE | (no gold equivalent) |
| DOUBLE YELLOW LINE | (no gold equivalent) |
| BROKEN YELLOW LINE | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| HILL CREST | (no gold equivalent) |
| CURVE | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| BRIDGE | (no gold equivalent) |
| TUNNEL | (no gold equivalent) |
| VIADUCT | (no gold equivalent) |
