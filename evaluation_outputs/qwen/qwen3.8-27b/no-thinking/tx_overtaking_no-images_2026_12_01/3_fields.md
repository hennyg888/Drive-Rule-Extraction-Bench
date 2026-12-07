# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 39 of 58 (25 covered, 14 partial), 51 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 58.8% |
| | same polarity (positive vs NOT) | 82.3% |
| | same strength (MUST > SHOULD > MAY) | 80.4% |
| | stronger · weaker · not a valid modal | 1 · 9 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 15 |
| force | exact | 60.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 94.1% |
| | whole actor | 82.3% |
| evidence | block precision · recall · Jaccard | 99.2% · 84.5% · 83.6% |
| | section precision · recall · Jaccard | 99.2% · 91.9% · 91.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 44.9% · 85.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 16 (6.2%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (21)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | partial (strength) | C8 (OVRT-PROC-03) | MUST | SHOULD | weaker |
| PASS-GEN-06 | covered | C30 (OVRT-SPOT-01) | MUST | MUST NOT | same |
| PASS-PROC-06 | partial (exception) | C17 (OVRT-PROC-12) | MUST | MUST NOT | same |
| PASS-MARK-01 | covered | C34 (OVRT-MARK-03) | MAY | MUST NOT | stronger |
| PASS-SIDE-01 | partial (strength) | C21 (OVRT-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C22 (OVRT-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C23 (OVRT-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C24 (OVRT-SIDE-04) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C37 (OVRT-USER-01) | MUST NOT | MUST | same |
| PASS-USER-04 | covered | C38 (OVRT-USER-02) | MUST NOT | MUST | same |
| PASS-USER-05 | partial (strength) | C39 (OVRT-USER-03) | MUST | SHOULD | weaker |
| PASS-USER-06 | partial (strength) | C40 (OVRT-USER-04) | MUST | SHOULD | weaker |
| PASS-USER-06 | partial (strength) | C41 (OVRT-USER-05) | MUST | SHOULD NOT | weaker |
| PASS-USER-07 | covered | C43 (OVRT-USER-07) | MUST NOT | MUST | same |
| PASS-USER-08 | partial (strength) | C44 (OVRT-USER-08) | MUST | SHOULD | weaker |
| PASS-USER-09 | partial (condition) | C52 (OVRT-USER-16) | MUST | MUST NOT | same |
| PASS-USER-10 | partial (strength) | C49 (OVRT-USER-13) | MUST NOT | SHOULD NOT | weaker |
| PASS-USER-13 | covered | C55 (OVRT-USER-19) | MUST | MUST NOT | same |
| PASS-BEING-03 | partial (strength) | C28 (OVRT-BEING-03) | MUST | SHOULD | weaker |
| PASS-BEING-04 | partial (strength) | C29 (OVRT-BEING-04) | MUST | SHOULD | weaker |
| PASS-BEING-05 | partial (strength) | C45 (OVRT-USER-09) | MUST | SHOULD | weaker |

## Force differences (20)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C8 (OVRT-PROC-03) | INSTRUCTION | ADVICE |
| PASS-PROC-05 | C14 (OVRT-PROC-09) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C17 (OVRT-PROC-12) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C34 (OVRT-MARK-03) | PERMISSION | REQUIREMENT |
| PASS-MARK-02 | C34 (OVRT-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C33 (OVRT-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C36 (OVRT-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-01 | C1 (OVRT-GEN-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIDE-03 | C25 (OVRT-SIDE-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-04 | C38 (OVRT-USER-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-05 | C39 (OVRT-USER-03) | INSTRUCTION | ADVICE |
| PASS-USER-06 | C40 (OVRT-USER-04) | INSTRUCTION | ADVICE |
| PASS-USER-06 | C41 (OVRT-USER-05) | INSTRUCTION | ADVICE |
| PASS-USER-08 | C44 (OVRT-USER-08) | INSTRUCTION | ADVICE |
| PASS-USER-10 | C49 (OVRT-USER-13) | INSTRUCTION | ADVICE |
| PASS-USER-13 | C54 (OVRT-USER-18) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C55 (OVRT-USER-19) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C28 (OVRT-BEING-03) | INSTRUCTION | ADVICE |
| PASS-BEING-04 | C29 (OVRT-BEING-04) | INSTRUCTION | ADVICE |
| PASS-BEING-05 | C45 (OVRT-USER-09) | INSTRUCTION | ADVICE |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C32 (OVRT-MARK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C34 (OVRT-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-10 | C49 (OVRT-USER-13) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C7 (OVRT-PROC-02) | the proper signal | (none) |
| PASS-GEN-06 | C30 (OVRT-SPOT-01), C31 (OVRT-SPOT-02) | linger | near |
| PASS-PROC-01 | C12 (OVRT-PROC-07) | see ahead clearly | enough distance |
| PASS-PROC-02 | C10 (OVRT-PROC-05) | the roadway is clear | (none) |
| PASS-PROC-04 | C13 (OVRT-PROC-08) | well ahead | (none) |
| PASS-LOC-03 | C4 (OVRT-GEN-04) | hill; curve | vision is limited |
| PASS-MARK-02 | C34 (OVRT-MARK-03), C33 (OVRT-MARK-02) | not safe | (none) |
| PASS-SIDE-02 | C24 (OVRT-SIDE-04) | conditions permit doing so safely | (none) |
| PASS-USER-04 | C37 (OVRT-USER-01), C38 (OVRT-USER-02) | the lane is clear | (none) |
| PASS-USER-06 | C40 (OVRT-USER-04), C41 (OVRT-USER-05) | as quickly as possible | (none) |
| PASS-USER-08 | C44 (OVRT-USER-08) | having passed a TRUCK | (none) |
| PASS-USER-09 | C52 (OVRT-USER-16), C53 (OVRT-USER-17) | the open space in front of it | (none) |
| PASS-USER-13 | C54 (OVRT-USER-18), C55 (OVRT-USER-19) | near a MOTORCYCLE | (none) |
| PASS-BEING-03 | C28 (OVRT-BEING-03) | safely | as far to the right as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
