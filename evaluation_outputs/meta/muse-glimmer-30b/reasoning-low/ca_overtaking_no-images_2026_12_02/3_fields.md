# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 13 of 52 (7 covered, 6 partial), 21 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.2% |
| | same polarity (positive vs NOT) | 95.2% |
| | same strength (MUST > SHOULD > MAY) | 95.2% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 5 |
| force | exact | 38.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 90.5% |
| | whole actor | 90.5% |
| evidence | block precision · recall · Jaccard | 100.0% · 73.7% · 73.7% |
| | section precision · recall · Jaccard | 100.0% · 91.0% · 91.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 37.5% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 16 (25.0%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | partial (strength) | C10 (PASS-LANE-02) | SHOULD | MUST | stronger |
| PASS-MARK-02 | partial (exception) | C7 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C16 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C17 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-SIDE-03) | MAY ONLY | MAY | same |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C5 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C10 (PASS-LANE-02) | ADVICE | INSTRUCTION |
| PASS-MARK-01 | C6 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C7 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C3 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C4 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C11 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C12 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C15 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C19 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C20 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C21 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-05 | C10 (PASS-LANE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C9 (PASS-LANE-01) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | approaching | enough space |
| PASS-LOC-01 | C2 (PASS-GEN-02) | approaching a hill or curve | (none) |
| PASS-LOC-02 | C3 (PASS-LOC-01) | other hazardous area | (none) |
| PASS-LOC-03 | C4 (PASS-LOC-02) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C11 (PASS-PROC-01), C12 (PASS-PROC-02), C13 (PASS-PROC-03), C14 (PASS-PROC-04), C15 (PASS-PROC-05) | open highway | (none) |
| PASS-SIDE-01 | C16 (PASS-SIDE-01), C17 (PASS-SIDE-02), C18 (PASS-SIDE-03) | open highway | safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| PASSING LANE | PASSING LANE |
