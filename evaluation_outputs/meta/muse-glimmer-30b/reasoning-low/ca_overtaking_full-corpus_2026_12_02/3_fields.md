# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 16 of 52 (12 covered, 4 partial), 24 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.2% |
| | same polarity (positive vs NOT) | 95.8% |
| | same strength (MUST > SHOULD > MAY) | 95.8% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 62.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 87.5% |
| | whole actor | 87.5% |
| evidence | block precision · recall · Jaccard | 82.1% · 84.9% · 73.5% |
| | section precision · recall · Jaccard | 100.0% · 86.5% · 86.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 40.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 3 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | partial (strength) | C11 (PASS-GEN-03) | MUST | SHOULD | weaker |
| PASS-MARK-02 | covered | C3 (PASS-MARK-03) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C17 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C19 (PASS-SIDE-03) | MAY ONLY | MAY | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C11 (PASS-GEN-03) | INSTRUCTION | ADVICE |
| PASS-GEN-04 | C8 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C2 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C3 (PASS-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C7 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C5 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C6 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C21 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C20 (PASS-SIDE-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-05 | C24 (PASS-GEN-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C2 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C3 (PASS-MARK-03) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C9 (PASS-GEN-01), C10 (PASS-GEN-02) | approaching | enough space; enough space |
| PASS-GEN-03 | C11 (PASS-GEN-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C7 (PASS-LOC-03) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C6 (PASS-LOC-02) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C12 (PASS-PROC-01), C13 (PASS-PROC-02), C14 (PASS-PROC-03), C15 (PASS-PROC-04), C16 (PASS-PROC-05) | open highway | (none) |
| PASS-SIDE-01 | C17 (PASS-SIDE-01), C18 (PASS-SIDE-02), C19 (PASS-SIDE-03) | open highway | safely |
| PASS-BEING-10 | C23 (PASS-BEING-02) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| BROKEN YELLOW LINE | (no gold equivalent) |
| SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| PASSING LANE | PASSING LANE |
