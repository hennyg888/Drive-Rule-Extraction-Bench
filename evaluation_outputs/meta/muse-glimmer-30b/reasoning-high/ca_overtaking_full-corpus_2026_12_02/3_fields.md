# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 16 of 52 (13 covered, 3 partial), 22 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.3% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 3 |
| force | exact | 54.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 77.3% |
| | whole actor | 77.3% |
| evidence | block precision · recall · Jaccard | 100.0% · 64.9% · 64.9% |
| | section precision · recall · Jaccard | 100.0% · 89.6% · 89.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.0% · 80.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 16 (25.0%) |
| | extracted terms with no gold equivalent | 4 of 8 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C2 (PASS-GEN-02) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | covered | C10 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C17 (PASS-RIGHT-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-RIGHT-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C19 (PASS-RIGHT-03) | MAY ONLY | MAY | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C7 (PASS-GEN-07) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C9 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C10 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C4 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C5 (PASS-GEN-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C6 (PASS-GEN-06) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C8 (PASS-GEN-08) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C20 (PASS-RIGHT-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C21 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-10 | C21 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C3 (PASS-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C9 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C10 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | approaching | enough space |
| PASS-GEN-03 | C3 (PASS-GEN-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-MARK-03 | C11 (PASS-MARK-03) | it is safe | unsafe |
| PASS-LOC-01 | C4 (PASS-GEN-04) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C6 (PASS-GEN-06) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C12 (PASS-PROC-01), C13 (PASS-PROC-02), C14 (PASS-PROC-03), C15 (PASS-PROC-04), C16 (PASS-PROC-05) | open highway | (none) |
| PASS-SIDE-01 | C17 (PASS-RIGHT-01), C18 (PASS-RIGHT-02), C19 (PASS-RIGHT-03) | open highway | safe |
| PASS-BEING-10 | C21 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| MOTORCYCLE | (no gold equivalent) |
| PASSING LANE | PASSING LANE |
| BROKEN YELLOW LINE | (no gold equivalent) |
| SINGLE SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
