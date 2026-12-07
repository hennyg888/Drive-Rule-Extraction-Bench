# Field agreement: mto_overtaking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 6 of 77 (2 covered, 4 partial), 6 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 83.3% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 66.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 83.3% |
| | same head term (after vocabulary mapping) | 16.7% |
| | whole actor | 0.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 66.7% · 100.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 22 (13.6%) |
| | extracted terms with no gold equivalent | 2 of 5 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-01 | partial (strength) | C4 (PASS-MARK-02) | SHOULD NOT | MUST NOT | stronger |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-03 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C4 (PASS-MARK-02) | ADVICE | REQUIREMENT |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C1 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C2 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C4 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C3 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-03 | C7 (PASS-BEING-01) | DRIVER | DRIVERS | no (DRIVER vs DRIVERS) |

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-03 | C2 (PASS-LOC-02) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSING | PEDESTRIAN CROSSOVER |
| HILL OR CURVE | (no gold equivalent) |
| STOPPED BUS | (no gold equivalent) |
