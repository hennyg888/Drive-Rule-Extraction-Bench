# Field agreement: tx_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 7 of 58 (3 covered, 4 partial), 8 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 25.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 37.5% |
| | whole actor | 37.5% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 3 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-SIDE-01 | partial (condition) | C10 (PASS-RIGHT-02) | MAY ONLY | MAY | same |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-02 | C3 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C4 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C6 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C5 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C7 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C13 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C3 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C4 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C6 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C5 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C7 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-03 | C6 (PASS-LOC-04) | hill; curve; vision is limited | the view of approaching traffic is obstructed |
| PASS-MARK-01 | C8 (PASS-MARK-02) | it is safe | the way is clear |
| PASS-MARK-02 | C7 (PASS-MARK-01) | not safe | (none) |
| PASS-SIDE-01 | C10 (PASS-RIGHT-02) | conditions permit doing so safely | sufficient width |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| OVERTAKEN DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| THREE FEET | (no gold equivalent) |
| BROKEN YELLOW LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| RAILROAD GRADE CROSSING | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
