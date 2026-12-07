# Field agreement: mto_overtaking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 10 of 77 (6 covered, 4 partial), 10 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 50.0% |
| | same polarity (positive vs NOT) | 60.0% |
| | same strength (MUST > SHOULD > MAY) | 80.0% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 3 |
| force | exact | 30.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 30.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.0% · 30.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 22 (27.3%) |
| | extracted terms with no gold equivalent | 1 of 7 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | covered | C8 (PASS-PROC-02) | MUST NOT | MUST | same |
| PASS-PROC-03 | covered | C7 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | partial (condition) | C9 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-MARK-01 | partial (strength) | C3 (PASS-LOC-01) | SHOULD NOT | MUST NOT | stronger |
| PASS-BEING-02 | partial (strength) | C11 (PASS-BEING-01) | MUST NOT | SHOULD | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C7 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C5 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-08 | C6 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C3 (PASS-LOC-01) | ADVICE | REQUIREMENT |
| PASS-BEING-02 | C11 (PASS-BEING-01) | REQUIREMENT | ADVICE |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C4 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C5 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C6 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C3 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-02) | sure; without danger | the way is clear; completed safely |
| PASS-GEN-03 | C8 (PASS-PROC-02) | enough space and time | the way is clear; completed safely |
| PASS-LOC-03 | C5 (PASS-LOC-03) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | the view is obstructed |
| PASS-LOC-08 | C6 (PASS-LOC-04) | near an intersection | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CYCLIST | CYCLIST |
