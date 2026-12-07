# Field agreement: tx_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 25 of 58 (14 covered, 11 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 67.9% |
| | same polarity (positive vs NOT) | 89.3% |
| | same strength (MUST > SHOULD > MAY) | 82.1% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 8 |
| force | exact | 21.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 78.6% |
| | whole actor | 78.6% |
| evidence | block precision · recall · Jaccard | 96.0% · 69.3% · 69.0% |
| | section precision · recall · Jaccard | 100.0% · 86.0% · 86.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 25.6% · 71.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 16 (25.0%) |
| | extracted terms with no gold equivalent | 1 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | partial (strength) | C8 (PASS-PROC-03) | MUST | SHOULD | weaker |
| PASS-GEN-06 | partial (strength) | C24 (PASS-BLIND-01) | MUST | SHOULD NOT | weaker |
| PASS-PROC-06 | partial (exception) | C14 (PASS-PROC-09) | MUST | MUST NOT | same |
| PASS-MARK-01 | covered | C25 (PASS-MARK-01) | MAY | MUST NOT | stronger |
| PASS-SIDE-01 | partial (strength) | C16 (PASS-RIGHT-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C17 (PASS-RIGHT-02) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C18 (PASS-RIGHT-03) | MAY ONLY | MAY | same |
| PASS-BEING-03 | partial (strength) | C22 (PASS-BEING-03) | MUST | SHOULD | weaker |
| PASS-BEING-04 | partial (strength) | C23 (PASS-BEING-04) | MUST | SHOULD | weaker |

## Force differences (22)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C6 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-04 | C8 (PASS-PROC-03) | INSTRUCTION | ADVICE |
| PASS-GEN-06 | C24 (PASS-BLIND-01) | INSTRUCTION | ADVICE |
| PASS-GEN-07 | C5 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C10 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C10 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C11 (PASS-PROC-06) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C12 (PASS-PROC-07) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C13 (PASS-PROC-08) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C14 (PASS-PROC-09) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C15 (PASS-PROC-10) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C4 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C25 (PASS-MARK-01) | PERMISSION | REQUIREMENT |
| PASS-MARK-02 | C25 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C19 (PASS-RIGHT-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C20 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C21 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C22 (PASS-BEING-03) | INSTRUCTION | ADVICE |
| PASS-BEING-04 | C23 (PASS-BEING-04) | INSTRUCTION | ADVICE |

## Actor differences (head term) (6)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C26 (PASS-MARK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C25 (PASS-MARK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C16 (PASS-RIGHT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C17 (PASS-RIGHT-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C18 (PASS-RIGHT-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C19 (PASS-RIGHT-04) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C7 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-05 | C9 (PASS-PROC-04) | too quickly | (none) |
| PASS-GEN-06 | C24 (PASS-BLIND-01) | linger | (none) |
| PASS-PROC-02 | C10 (PASS-PROC-05) | the roadway is clear | (none) |
| PASS-PROC-04 | C11 (PASS-PROC-06) | well ahead | (none) |
| PASS-PROC-06 | C13 (PASS-PROC-08), C14 (PASS-PROC-09) | safely cleared | (none) |
| PASS-LOC-03 | C3 (PASS-LOC-03) | hill; curve | where vision is limited |
| PASS-MARK-01 | C26 (PASS-MARK-02), C25 (PASS-MARK-01) | it is safe | the way is clear |
| PASS-MARK-02 | C25 (PASS-MARK-01) | not safe | (none) |
| PASS-SIDE-01 | C16 (PASS-RIGHT-01), C17 (PASS-RIGHT-02) | conditions permit doing so safely | (none) |
| PASS-SIDE-02 | C18 (PASS-RIGHT-03) | conditions permit doing so safely | (none) |
| PASS-BEING-03 | C22 (PASS-BEING-03) | safely | as far to the right as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| DRIVER BEING PASSED | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| SOLID LINE | SOLID YELLOW LINE |
| BROKEN LINE | BROKEN LINE |
