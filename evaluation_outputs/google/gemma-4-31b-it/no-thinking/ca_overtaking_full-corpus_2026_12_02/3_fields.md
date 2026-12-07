# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 19 of 52 (15 covered, 4 partial), 20 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 80.0% |
| | same strength (MUST > SHOULD > MAY) | 95.0% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 1 |
| force | exact | 45.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 85.0% |
| | whole actor | 75.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 64.1% · 64.1% |
| | section precision · recall · Jaccard | 100.0% · 88.6% · 88.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 45.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C7 (PASS-GEN-02) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | covered | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | partial (strength) | C19 (PASS-USER-02) | MUST | SHOULD NOT | weaker |
| PASS-USER-08 | covered | C21 (PASS-USER-04) | MUST | MUST NOT | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C12 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C1 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C5 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C9 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C10 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C11 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C16 (PASS-SIDE-03) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C15 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-02 | C18 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-03 | C19 (PASS-USER-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-04 | C5 (PASS-MARK-05) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-GEN-01) | approaching | enough space |
| PASS-GEN-03 | C8 (PASS-GEN-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C9 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C13 (PASS-PROC-01) | open highway | (none) |
| PASS-BEING-10 | C17 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| LARGE VEHICLE | LARGE VEHICLE |
