# Field agreement: mto_overtaking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 7 of 77 (3 covered, 4 partial), 7 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 42.9% |
| | same polarity (positive vs NOT) | 71.4% |
| | same strength (MUST > SHOULD > MAY) | 71.4% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 3 |
| force | exact | 57.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 28.6% |
| | whole actor | 0.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 50.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 22 (13.6%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | covered | C1 (PASS-GEN-01) | MUST NOT | MUST | same |
| PASS-MARK-01 | partial (strength) | C5 (PASS-MARK-01) | SHOULD NOT | MUST NOT | stronger |
| PASS-SIDE-01 | partial (condition) | C4 (PASS-LOC-02) | MAY | MAY ONLY | same |
| PASS-BEING-02 | partial (strength) | C8 (PASS-BEING-01) | MUST NOT | SHOULD | weaker |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C5 (PASS-MARK-01) | ADVICE | REQUIREMENT |
| PASS-BEING-02 | C8 (PASS-BEING-01) | REQUIREMENT | ADVICE |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C3 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C5 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C6 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C4 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | in safety |
| PASS-MARK-02 | C6 (PASS-MARK-02) | enough BROKEN LINE remains ahead to complete the PASS safely | the way is clear |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
