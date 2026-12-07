# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 22 of 58 (12 covered, 10 partial), 25 gold–extracted pairs |
| Checked | 2026-12-05T21:42:33 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 96.0% |
| | same strength (MUST > SHOULD > MAY) | 92.0% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 5 |
| force | exact | 44.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 90.9% · 67.3% · 62.8% |
| | section precision · recall · Jaccard | 90.9% · 81.8% · 77.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 3.0% · 50.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-06 | partial (strength) | C25 (PASS-BEING-04) | MUST | SHOULD NOT | weaker |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C19 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C20 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-BEING-03 | partial (strength) | C24 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C11 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-06 | C25 (PASS-BEING-04) | INSTRUCTION | ADVICE |
| PASS-GEN-07 | C10 (PASS-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C11 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C15 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C5 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C4 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C8 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C21 (PASS-SIDE-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C22 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C23 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C24 (PASS-BEING-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-GEN-07 | C10 (PASS-MARK-03) | 7.24, 7.25, 7.26, 7.27 | 6.187 | 0.0% |

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C11 (PASS-PROC-01) | the proper signal | (none) |
| PASS-GEN-06 | C25 (PASS-BEING-04) | linger | (none) |
| PASS-PROC-02 | C12 (PASS-PROC-02) | the roadway is clear | (none) |
| PASS-PROC-04 | C13 (PASS-PROC-03) | well ahead | (none) |
| PASS-PROC-06 | C15 (PASS-PROC-05), C16 (PASS-PROC-06) | safely cleared | (none) |
| PASS-LOC-03 | C3 (PASS-LOC-03) | hill; curve | any other place where vision is limited |
| PASS-MARK-01 | C9 (PASS-MARK-02) | it is safe | the way is clear |
| PASS-MARK-02 | C8 (PASS-MARK-01) | not safe | (none) |
| PASS-SIDE-01 | C18 (PASS-SIDE-01), C19 (PASS-SIDE-02) | conditions permit doing so safely | (none) |
| PASS-SIDE-02 | C20 (PASS-SIDE-03) | conditions permit doing so safely | (none) |
| PASS-BEING-03 | C24 (PASS-BEING-03) | safely; as far to the right as possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| NO PASSING ZONE | NO-PASSING ZONE |
