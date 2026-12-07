# Field agreement: mto_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 13 of 77 (6 covered, 7 partial), 13 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 69.2% |
| | same polarity (positive vs NOT) | 69.2% |
| | same strength (MUST > SHOULD > MAY) | 92.3% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 61.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 76.9% |
| | whole actor | 61.5% |
| evidence | block precision · recall · Jaccard | 73.1% · 49.6% · 48.5% |
| | section precision · recall · Jaccard | 100.0% · 77.6% · 77.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 19.1% · 16.7% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 22 (9.1%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C1 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C1 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-07 | partial (action) | C2 (PASS-PROC-02) | MUST | MUST NOT | same |
| PASS-SIDE-02 | partial (strength) | C5 (PASS-SIDE-02) | MUST | SHOULD NOT | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-PROC-07 | C2 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C2 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C5 (PASS-SIDE-02) | INSTRUCTION | ADVICE |
| PASS-USER-13 | C2 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C3 (PASS-PROC-03) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C2 (PASS-PROC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C2 (PASS-PROC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-PROC-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-PROC-07 | C2 (PASS-PROC-02) | 10.16, 10.20 | 10.22 | 100.0% |
| PASS-USER-13 | C2 (PASS-PROC-02) | 10.15 | 10.22 | 100.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-PROC-01 | C1 (PASS-PROC-01) | the way is clear | check mirrors and blind spot |
| PASS-PROC-06 | C1 (PASS-PROC-01) | suddenly | check mirrors and blind spot |
| PASS-LOC-03 | C2 (PASS-PROC-02) | to pass in safety; approaching the crest of a hill | oncoming traffic is not clear; curve where vision is obstructed |
| PASS-SIDE-02 | C5 (PASS-SIDE-02) | suddenly; slower vehicle; move to the right | (none) |
| PASS-BEING-01 | C3 (PASS-PROC-03) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-06 | C8 (PASS-BEING-01) | as soon as possible; a truck wants to pass | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
