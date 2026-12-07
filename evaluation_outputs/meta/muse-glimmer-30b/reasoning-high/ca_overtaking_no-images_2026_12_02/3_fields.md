# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 18 of 52 (14 covered, 4 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.9% |
| | same polarity (positive vs NOT) | 92.3% |
| | same strength (MUST > SHOULD > MAY) | 96.2% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 4 |
| force | exact | 46.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 19.2% |
| | whole actor | 19.2% |
| evidence | block precision · recall · Jaccard | 100.0% · 70.8% · 70.8% |
| | section precision · recall · Jaccard | 100.0% · 88.0% · 88.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 45.5% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-02 | covered | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C17 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C19 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-USER-07 | partial (strength) | C22 (PASS-USER-01) | MUST | SHOULD | weaker |
| PASS-USER-08 | covered | C24 (PASS-USER-03) | MUST | MUST NOT | same |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C10 (PASS-GEN-01) | REQUIREMENT | INSTRUCTION |
| PASS-GEN-01 | C11 (PASS-GEN-02) | REQUIREMENT | INSTRUCTION |
| PASS-GEN-04 | C16 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C1 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C4 (PASS-MARK-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C15 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C13 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C14 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C20 (PASS-SIDE-04) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C21 (PASS-SIDE-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C22 (PASS-USER-01) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C25 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-10 | C25 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (21)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C10 (PASS-GEN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-01 | C11 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C12 (PASS-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C16 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C3 (PASS-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C15 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C14 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C5 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C6 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C7 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C8 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C9 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C20 (PASS-SIDE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C17 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C18 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C19 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C21 (PASS-SIDE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C22 (PASS-USER-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C23 (PASS-USER-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C24 (PASS-USER-03) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C10 (PASS-GEN-01), C11 (PASS-GEN-02) | approaching | enough space; enough space |
| PASS-GEN-03 | C12 (PASS-GEN-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C15 (PASS-LOC-03) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C14 (PASS-LOC-02) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C5 (PASS-PROC-01), C6 (PASS-PROC-02), C7 (PASS-PROC-03), C8 (PASS-PROC-04), C9 (PASS-PROC-05) | open highway | (none) |
| PASS-SIDE-01 | C17 (PASS-SIDE-01), C18 (PASS-SIDE-02), C19 (PASS-SIDE-03) | open highway | can safely pass |
| PASS-BEING-10 | C25 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
