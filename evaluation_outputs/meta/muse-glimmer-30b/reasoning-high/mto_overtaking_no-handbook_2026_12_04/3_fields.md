# Field agreement: mto_overtaking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 13 of 77 (7 covered, 6 partial), 14 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.7% |
| | same polarity (positive vs NOT) | 92.9% |
| | same strength (MUST > SHOULD > MAY) | 92.9% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 64.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 35.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 28.6% · 50.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 22 (31.8%) |
| | extracted terms with no gold equivalent | 3 of 10 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C2 (PASS-GEN-02) | MUST NOT | MUST | same |
| PASS-MARK-01 | partial (strength) | C10 (PASS-MARK-01) | SHOULD NOT | MUST NOT | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C8 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-08 | C5 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C10 (PASS-MARK-01) | ADVICE | REQUIREMENT |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C6 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C8 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C5 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C10 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C11 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C12 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C13 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C3 (PASS-GEN-03) | enough space and time; safely | the way ahead is clear for a safe PASS |
| PASS-LOC-03 | C8 (PASS-LOC-04) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | the view ahead is obstructed |
| PASS-LOC-08 | C5 (PASS-LOC-01) | near an intersection | (none) |
| PASS-USER-24 | C15 (PASS-USER-02) | it is possible to change lanes | (none) |
| PASS-BEING-01 | C16 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-01 | C14 (PASS-USER-01) | A fine and two demerit points. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| RAILWAY CROSSING | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| BROKEN LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID LINE |
| ONE-WAY ROAD | (no gold equivalent) |
