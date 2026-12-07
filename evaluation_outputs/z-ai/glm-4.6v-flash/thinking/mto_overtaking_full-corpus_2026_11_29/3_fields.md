# Field agreement: mto_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 7 of 77 (5 covered, 2 partial), 7 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 71.4% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 85.7% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 85.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 28.6% |
| | whole actor | 0.0% |
| evidence | block precision · recall · Jaccard | 28.6% · 16.7% · 16.7% |
| | section precision · recall · Jaccard | 100.0% · 88.1% · 88.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 100.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 22 (9.1%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-LOC-07 | partial (strength) | C6 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-BEING-01 | partial (strength) | C5 (PASS-BEING-01) | MUST | SHOULD | weaker |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-BEING-01 | C5 (PASS-BEING-01) | REQUIREMENT | ADVICE |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-PROC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C2 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C6 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C4 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C7 (PASS-USER-03) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (5)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-PROC-01) | 10.15 | 10.14 | 100.0% |
| PASS-LOC-07 | C6 (PASS-SIDE-02) | 10.38 | 10.37 | 100.0% |
| PASS-SIDE-01 | C4 (PASS-SIDE-01) | 10.40 | 10.39 | 100.0% |
| PASS-SIDE-03 | C7 (PASS-USER-03) | 10.44 | 10.42 | 100.0% |
| PASS-BEING-01 | C5 (PASS-BEING-01) | 10.25, 28.22, 28.26, 28.42 | 10.26 | 50.0% |

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-PROC-01) | without danger | they are sure it can be done safely |
| PASS-BEING-01 | C5 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
