# Field agreement: tx_turning_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 23 of 60 (19 covered, 4 partial), 25 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 88.0% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 2 |
| force | exact | 76.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 27.5% · 12.6% · 12.2% |
| | section precision · recall · Jaccard | 91.3% · 84.4% · 84.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 3 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-05 | partial (strength) | C9 (TURN-PROC-09) | SHOULD | MUST | stronger |
| TURN-LT-06 | covered | C9 (TURN-PROC-09) | MAY | MUST | stronger |
| TURN-LT-07 | partial (strength) | C10 (TURN-PROC-10) | SHOULD | MUST | stronger |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-05 | C9 (TURN-PROC-09) | REQUIREMENT | INSTRUCTION |
| TURN-SIG-06 | C9 (TURN-PROC-09) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C9 (TURN-PROC-09) | REQUIREMENT | INSTRUCTION |
| TURN-LT-05 | C9 (TURN-PROC-09) | ADVICE | INSTRUCTION |
| TURN-LT-06 | C9 (TURN-PROC-09) | PERMISSION | INSTRUCTION |
| TURN-LT-07 | C10 (TURN-PROC-10) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (16)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-05 | C9 (TURN-PROC-09) | 5.2, 5.4, 5.5, 6.24 | 7.72 | 0.0% |
| TURN-SIG-06 | C9 (TURN-PROC-09) | 5.2, 5.4, 5.5, 6.16 | 7.72 | 0.0% |
| TURN-SIGN-02 | C13 (TURN-REG-01) | 6.123 | 6.116 | 100.0% |
| TURN-SIGN-03 | C14 (TURN-REG-02) | 6.124 | 6.116 | 100.0% |
| TURN-SIGN-11 | C12 (TURN-PROC-12) | 7.86, 7.87, 7.88 | 7.85 | 100.0% |
| TURN-RT-01 | C8 (TURN-PROC-08) | 7.66 | 7.65 | 100.0% |
| TURN-RT-02 | C8 (TURN-PROC-08) | 7.68 | 7.65 | 100.0% |
| TURN-RT-03 | C8 (TURN-PROC-08) | 7.69 | 7.65 | 100.0% |
| TURN-LT-01 | C9 (TURN-PROC-09) | 7.73 | 7.72 | 100.0% |
| TURN-LT-02 | C9 (TURN-PROC-09) | 7.75 | 7.72 | 100.0% |
| TURN-LT-03 | C9 (TURN-PROC-09) | 7.75 | 7.72 | 100.0% |
| TURN-LT-04 | C9 (TURN-PROC-09) | 5.18, 5.2, 5.4, 5.5, 6.16, 6.24, 7.75 | 7.72 | 20.0% |
| TURN-LT-05 | C9 (TURN-PROC-09) | 7.76 | 7.72 | 100.0% |
| TURN-LT-06 | C9 (TURN-PROC-09) | 7.77 | 7.72 | 100.0% |
| TURN-LT-07 | C10 (TURN-PROC-10) | 7.80 | 7.79 | 100.0% |
| TURN-LT-08 | C11 (TURN-PROC-11) | 7.83 | 7.82 | 100.0% |

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-01 | C1 (TURN-PROC-01) | last-minute | (none) |
| TURN-PROC-03 | C3 (TURN-PROC-03) | proper lane; as soon as possible | (none) |
| TURN-PROC-07 | C5 (TURN-PROC-05), C8 (TURN-PROC-08), C9 (TURN-PROC-09) | reasonable turning speed | (none) |
| TURN-PROC-09 | C6 (TURN-PROC-06) | proper turn lane | (none) |
| TURN-PROC-10 | C7 (TURN-PROC-07) | proper lane | (none) |
| TURN-RT-01 | C8 (TURN-PROC-08) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C8 (TURN-PROC-08) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C9 (TURN-PROC-09) | well ahead; when it is safe; center lane | (none) |
| TURN-LT-05 | C9 (TURN-PROC-09) | interfere the least | (none) |
| TURN-LT-06 | C9 (TURN-PROC-09) | if necessary | (none) |
| TURN-LT-08 | C11 (TURN-PROC-11) | interfere the least | (none) |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C9 (TURN-PROC-09) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C9 (TURN-PROC-09) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C9 (TURN-PROC-09) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
