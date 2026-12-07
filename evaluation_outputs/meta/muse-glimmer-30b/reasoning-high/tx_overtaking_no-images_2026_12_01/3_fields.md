# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 23 of 58 (10 covered, 13 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 50.0% |
| | same polarity (positive vs NOT) | 85.7% |
| | same strength (MUST > SHOULD > MAY) | 71.4% |
| | stronger · weaker · not a valid modal | 1 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 12 |
| force | exact | 39.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 78.6% |
| | whole actor | 78.6% |
| evidence | block precision · recall · Jaccard | 100.0% · 73.7% · 73.7% |
| | section precision · recall · Jaccard | 100.0% · 83.3% · 83.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 38.1% · 85.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 0 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | partial (strength) | C9 (PASS-PROC-03) | MUST | SHOULD | weaker |
| PASS-GEN-04 | partial (strength) | C15 (PASS-PROC-09) | MUST | SHOULD | weaker |
| PASS-GEN-05 | covered | C16 (PASS-PROC-10) | SHOULD NOT | SHOULD | same |
| PASS-GEN-06 | partial (strength) | C17 (PASS-PROC-11) | MUST | SHOULD NOT | weaker |
| PASS-PROC-04 | partial (strength) | C10 (PASS-PROC-04) | MUST | SHOULD | weaker |
| PASS-PROC-05 | partial (strength) | C11 (PASS-PROC-05) | MUST | SHOULD | weaker |
| PASS-PROC-06 | partial (exception) | C12 (PASS-PROC-06) | MUST | MUST NOT | same |
| PASS-MARK-01 | covered | C5 (PASS-LOC-05) | MAY | MUST NOT | stronger |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-RIGHT-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C19 (PASS-RIGHT-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C20 (PASS-RIGHT-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C21 (PASS-RIGHT-04) | MAY ONLY | MAY | same |
| PASS-BEING-03 | partial (strength) | C25 (PASS-BEING-03) | MUST | SHOULD | weaker |
| PASS-BEING-04 | partial (strength) | C26 (PASS-BEING-04) | MUST | SHOULD | weaker |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C9 (PASS-PROC-03) | INSTRUCTION | ADVICE |
| PASS-GEN-03 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-04 | C15 (PASS-PROC-09) | INSTRUCTION | ADVICE |
| PASS-GEN-06 | C17 (PASS-PROC-11) | INSTRUCTION | ADVICE |
| PASS-PROC-04 | C10 (PASS-PROC-04) | INSTRUCTION | ADVICE |
| PASS-PROC-05 | C11 (PASS-PROC-05) | INSTRUCTION | ADVICE |
| PASS-LOC-02 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C4 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C5 (PASS-LOC-05) | PERMISSION | REQUIREMENT |
| PASS-MARK-02 | C5 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C6 (PASS-LOC-06) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C22 (PASS-RIGHT-05) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C23 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C24 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C25 (PASS-BEING-03) | INSTRUCTION | ADVICE |
| PASS-BEING-04 | C26 (PASS-BEING-04) | INSTRUCTION | ADVICE |

## Actor differences (head term) (6)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C2 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C3 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C4 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C5 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C6 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C1 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C8 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-06 | C17 (PASS-PROC-11) | linger | (none) |
| PASS-PROC-04 | C10 (PASS-PROC-04) | well ahead | (none) |
| PASS-PROC-06 | C7 (PASS-PROC-01), C12 (PASS-PROC-06) | safely cleared | (none) |
| PASS-LOC-03 | C3 (PASS-LOC-03) | hill; curve | where vision is limited |
| PASS-MARK-02 | C5 (PASS-LOC-05) | not safe | (none) |
| PASS-SIDE-02 | C21 (PASS-RIGHT-04) | conditions permit doing so safely | (none) |
| PASS-BEING-03 | C25 (PASS-BEING-03) | safely; as far to the right as possible | (none) |
| PASS-BEING-04 | C26 (PASS-BEING-04) | as safe and easy as possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PASS | PASS |
| NO PASSING ZONE | NO-PASSING ZONE |
| BROKEN LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
