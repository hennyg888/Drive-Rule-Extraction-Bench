# Field agreement: mto_overtaking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 11 of 77 (5 covered, 6 partial), 11 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.8% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 90.9% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 54.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 36.4% |
| | whole actor | 18.2% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 41.7% · 75.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 22 (18.2%) |
| | extracted terms with no gold equivalent | 2 of 6 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | partial (condition) | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-MARK-01 | partial (strength) | C9 (PASS-MARK-01) | SHOULD NOT | MUST NOT | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C8 (PASS-LOC-06) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-08 | C4 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C9 (PASS-MARK-01) | ADVICE | REQUIREMENT |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C3 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C7 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C8 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C4 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C9 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C10 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure; without danger | safely |
| PASS-GEN-03 | C2 (PASS-GEN-02) | enough space and time | safely |
| PASS-LOC-03 | C8 (PASS-LOC-06) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | (none) |
| PASS-LOC-08 | C4 (PASS-LOC-02) | near an intersection | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| SCHOOL CROSSING | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
| CYCLIST | CYCLIST |
