# Field agreement: ca_overtaking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_overtaking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 19 of 52 (17 covered, 2 partial), 20 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.0% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 90.0% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 0 |
| force | exact | 85.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 30.0% |
| | whole actor | 30.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 68.8% · 68.8% |
| | section precision · recall · Jaccard | 100.0% · 88.6% · 88.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 45.8% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-02 | covered | C9 (OVRT-MARK-02) | MUST | MUST NOT | same |
| PASS-MARK-03 | covered | C1 (OVRT-GEN-01) | MAY | MUST | stronger |
| PASS-USER-04 | covered | C19 (OVRT-USER-04) | MAY ONLY | MUST NOT | stronger |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-03 | C1 (OVRT-GEN-01) | PERMISSION | INSTRUCTION |
| PASS-USER-04 | C19 (OVRT-USER-04) | PERMISSION | REQUIREMENT |
| PASS-USER-08 | C17 (OVRT-USER-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (14)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (OVRT-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C3 (OVRT-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C6 (OVRT-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C1 (OVRT-GEN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C10 (OVRT-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C7 (OVRT-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C4 (OVRT-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C5 (OVRT-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C13 (OVRT-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C14 (OVRT-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C11 (OVRT-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C12 (OVRT-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C18 (OVRT-USER-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C17 (OVRT-USER-02) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (OVRT-GEN-02) | approaching | enough space |
| PASS-GEN-03 | C3 (OVRT-GEN-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C7 (OVRT-LOC-04) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C5 (OVRT-LOC-02) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C13 (OVRT-PROC-01) | open highway | (none) |
| PASS-SIDE-01 | C11 (OVRT-SIDE-01) | open highway | safely |
| PASS-BEING-03 | C16 (OVRT-USER-01) | passing is unsafe | driving slowly |
| PASS-BEING-10 | C15 (OVRT-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| TURNOUT AREA | TURNOUT |
