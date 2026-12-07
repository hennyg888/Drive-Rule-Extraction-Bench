# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 45 of 58 (38 covered, 7 partial), 49 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.7% |
| | same polarity (positive vs NOT) | 87.8% |
| | same strength (MUST > SHOULD > MAY) | 93.9% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 4 |
| force | exact | 91.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 87.8% |
| | whole actor | 87.8% |
| evidence | block precision · recall · Jaccard | 92.4% · 90.9% · 83.3% |
| | section precision · recall · Jaccard | 100.0% · 91.1% · 91.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 47.2% · 56.5% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 1 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | partial (strength) | C2 (PASS-GEN-02) | MUST | SHOULD | weaker |
| PASS-MARK-01 | covered | C18 (PASS-MARK-07) | MAY | MUST NOT | stronger |
| PASS-USER-04 | covered | C34 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-07 | partial (condition) | C38 (PASS-TRUCK-05) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C45 (PASS-TRUCK-12) | MUST | MUST NOT | same |
| PASS-USER-11 | covered | C44 (PASS-TRUCK-11) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C47 (PASS-USER-02) | MUST | MUST NOT | same |
| PASS-BEING-04 | partial (strength) | C30 (PASS-BEING-04) | MUST | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | INSTRUCTION | ADVICE |
| PASS-MARK-01 | C18 (PASS-MARK-07) | PERMISSION | REQUIREMENT |
| PASS-MARK-02 | C18 (PASS-MARK-07) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C30 (PASS-BEING-04) | INSTRUCTION | ADVICE |

## Actor differences (head term) (6)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-09 | C26 (PASS-SLOW-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C15 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C18 (PASS-MARK-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C20 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C20 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C21 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | not safe | the time is right |
| PASS-GEN-03 | C4 (PASS-GEN-04) | the proper signal | (none) |
| PASS-GEN-06 | C31 (PASS-BEING-05) | linger | (none) |
| PASS-PROC-01 | C8 (PASS-PROC-01) | see ahead clearly | enough distance |
| PASS-PROC-02 | C8 (PASS-PROC-01) | the roadway is clear | enough distance |
| PASS-PROC-04 | C9 (PASS-PROC-02) | well ahead | enough time and space |
| PASS-PROC-06 | C10 (PASS-PROC-03) | safely cleared | (none) |
| PASS-LOC-03 | C7 (PASS-LOC-01) | hill; curve | vision is limited |
| PASS-USER-08 | C39 (PASS-TRUCK-06) | having passed a TRUCK | (none) |
| PASS-USER-09 | C45 (PASS-TRUCK-12) | the open space in front of it | (none) |
| PASS-USER-10 | C22 (PASS-SIDE-03) | a possibility | may make a right turn |
| PASS-USER-13 | C46 (PASS-USER-01), C47 (PASS-USER-02) | near a MOTORCYCLE | (none) |
| PASS-BEING-03 | C29 (PASS-BEING-03) | safely; as far to the right as possible | (none) |
| PASS-BEING-06 | C42 (PASS-TRUCK-09) | slightly | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| BLIND SPOT | BLIND SPOT |
| TRUCK | TRUCK |
