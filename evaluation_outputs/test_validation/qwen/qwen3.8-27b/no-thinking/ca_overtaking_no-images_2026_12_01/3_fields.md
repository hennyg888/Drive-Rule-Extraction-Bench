# Field agreement: ca_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 18 of 52 (12 covered, 6 partial), 18 gold–extracted pairs |
| Checked | 2026-12-05T21:42:33 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 61.1% |
| | same polarity (positive vs NOT) | 83.3% |
| | same strength (MUST > SHOULD > MAY) | 72.2% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 5 |
| force | exact | 83.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 27.8% |
| | whole actor | 27.8% |
| evidence | block precision · recall · Jaccard | 88.9% · 71.9% · 67.8% |
| | section precision · recall · Jaccard | 100.0% · 88.0% · 88.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 45.5% · 71.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 16 (6.2%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-02 | covered | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-PROC-01 | partial (strength) | C4 (PASS-PROC-01) | MUST | SHOULD | weaker |
| PASS-BEING-01 | partial (strength) | C10 (PASS-BEING-01) | MUST | SHOULD | weaker |
| PASS-BEING-10 | partial (strength) | C10 (PASS-BEING-01) | MUST | SHOULD | weaker |
| PASS-USER-07 | partial (strength) | C11 (PASS-USER-01) | MUST | SHOULD | weaker |
| PASS-USER-03 | partial (action) | C13 (PASS-USER-03) | MUST | MUST NOT | same |
| PASS-USER-04 | covered | C14 (PASS-USER-04) | MAY ONLY | MUST NOT | stronger |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-07 | C11 (PASS-USER-01) | INSTRUCTION | ADVICE |
| PASS-USER-04 | C14 (PASS-USER-04) | PERMISSION | REQUIREMENT |
| PASS-USER-05 | C15 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-03 | C3 (PASS-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C5 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C6 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C7 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C7 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C7 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C8 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C9 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C11 (PASS-USER-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C12 (PASS-USER-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C13 (PASS-USER-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C15 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-PROC-01 | C4 (PASS-PROC-01) | open highway | (none) |
| PASS-SIDE-01 | C5 (PASS-SIDE-01) | safely; open highway | (none) |
| PASS-LOC-01 | C7 (PASS-LOC-01) | approaching a hill or curve | other hazardous area |
| PASS-LOC-03 | C7 (PASS-LOC-01) | at crossroads or driveways | other hazardous area |
| PASS-BEING-10 | C10 (PASS-BEING-01) | it is possible | (none) |
| PASS-USER-07 | C11 (PASS-USER-01) | safely | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| HOV LANE | (no gold equivalent) |
