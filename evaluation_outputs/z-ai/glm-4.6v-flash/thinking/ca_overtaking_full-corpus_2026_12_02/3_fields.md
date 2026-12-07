# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 5 of 52 (2 covered, 3 partial), 5 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 60.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 60.0% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 20.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 80.0% |
| | same head term (after vocabulary mapping) | 0.0% |
| | whole actor | 0.0% |
| evidence | block precision · recall · Jaccard | 86.7% · 68.2% · 63.2% |
| | section precision · recall · Jaccard | 100.0% · 76.7% · 76.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-01 | partial (strength) | C2 (PASS-PROC-01) | MUST | SHOULD | weaker |
| PASS-BEING-01 | partial (strength) | C5 (PASS-BEING-01) | MUST | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-02 | C1 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C2 (PASS-PROC-01) | INSTRUCTION | ADVICE |
| PASS-PROC-02 | C4 (PASS-SIDE-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C5 (PASS-BEING-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C1 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C2 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C4 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C3 (PASS-RIGHT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-BEING-01 | C5 (PASS-BEING-01) | DRIVER | DRIVEN | no (DRIVER vs DRIVEN) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-02 | C1 (PASS-LOC-01) | other hazardous area | (none) |
| PASS-PROC-01 | C2 (PASS-PROC-01) | open highway | (none) |
| PASS-SIDE-01 | C3 (PASS-RIGHT-01) | safely; open highway | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVEN | (no gold equivalent) |
