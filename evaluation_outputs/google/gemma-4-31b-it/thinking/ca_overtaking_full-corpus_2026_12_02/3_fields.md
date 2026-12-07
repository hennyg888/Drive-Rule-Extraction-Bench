# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 19 of 52 (14 covered, 5 partial), 20 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 80.0% |
| | same strength (MUST > SHOULD > MAY) | 95.0% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 45.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 85.0% |
| | whole actor | 85.0% |
| evidence | block precision · recall · Jaccard | 89.5% · 49.3% · 49.3% |
| | section precision · recall · Jaccard | 100.0% · 92.1% · 92.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 55.6% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 16 (25.0%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C7 (PASS-GEN-03) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | partial (exception) | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | partial (strength) | C18 (PASS-USER-02) | MUST | SHOULD NOT | weaker |
| PASS-USER-08 | covered | C21 (PASS-USER-05) | MUST | MUST NOT | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-GEN-02) | REQUIREMENT | INSTRUCTION |
| PASS-GEN-04 | C12 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C1 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C4 (PASS-MARK-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C9 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C10 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C11 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C8 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C15 (PASS-RIGHT-03) | INSTRUCTION | REQUIREMENT |
| PASS-USER-03 | C18 (PASS-USER-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-04 | C4 (PASS-MARK-04) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-BEING-01 | C22 (PASS-BEING-01) | 10.206 | 10.205 | 100.0% |
| PASS-BEING-10 | C22 (PASS-BEING-01) | 10.206, 13.35, 13.41 | 10.205 | 50.0% |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-GEN-02) | approaching | enough space |
| PASS-LOC-01 | C9 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-BEING-03 | C23 (PASS-BEING-02) | driving slowly | passing is unsafe |
| PASS-BEING-10 | C22 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| LARGE VEHICLE | LARGE VEHICLE |
| CYCLIST | BICYCLIST |
