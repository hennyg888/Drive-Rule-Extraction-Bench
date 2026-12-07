# Field agreement: tx_turning_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 15 of 60 (14 covered, 1 partial), 17 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.2% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 88.2% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 0 |
| force | exact | 70.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 28.0% · 72.9% · 26.6% |
| | section precision · recall · Jaccard | 86.7% · 75.1% · 75.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 10 (0.0%) |
| | extracted terms with no gold equivalent | 4 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-05 | covered | C2 (TURN-PROC-LT-01) | SHOULD | MUST | stronger |
| TURN-LT-06 | covered | C2 (TURN-PROC-LT-01) | MAY | MUST | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-05 | C2 (TURN-PROC-LT-01) | REQUIREMENT | INSTRUCTION |
| TURN-SIG-06 | C2 (TURN-PROC-LT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C2 (TURN-PROC-LT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-05 | C2 (TURN-PROC-LT-01) | ADVICE | INSTRUCTION |
| TURN-LT-06 | C2 (TURN-PROC-LT-01) | PERMISSION | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-05 | C2 (TURN-PROC-LT-01) | 5.2, 5.4, 5.5, 6.24 | 7.73, 7.74, 7.75, 7.76, 7.77 | 0.0% |
| TURN-SIG-06 | C2 (TURN-PROC-LT-01) | 5.2, 5.4, 5.5, 6.16 | 7.73, 7.74, 7.75, 7.76, 7.77 | 0.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-07 | C1 (TURN-PROC-RT-01), C2 (TURN-PROC-LT-01) | reasonable turning speed | (none) |
| TURN-RT-01 | C1 (TURN-PROC-RT-01) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C1 (TURN-PROC-RT-01) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C2 (TURN-PROC-LT-01) | well ahead; when it is safe; center lane | (none) |
| TURN-LT-05 | C2 (TURN-PROC-LT-01) | interfere the least | (none) |
| TURN-LT-06 | C2 (TURN-PROC-LT-01) | if necessary | (none) |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C2 (TURN-PROC-LT-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C2 (TURN-PROC-LT-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C2 (TURN-PROC-LT-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| PROPER LANE | (no gold equivalent) |
