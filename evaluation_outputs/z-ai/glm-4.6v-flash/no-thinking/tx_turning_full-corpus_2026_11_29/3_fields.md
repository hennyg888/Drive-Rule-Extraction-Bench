# Field agreement: tx_turning_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 15 of 60 (10 covered, 5 partial), 18 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.9% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 88.9% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 77.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 34.2% · 47.1% · 19.4% |
| | section precision · recall · Jaccard | 86.7% · 73.1% · 73.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 14.3% · 9.1% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 3 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-05 | partial (strength) | C2 (TURN-LEFT-INT-02) | SHOULD | MUST | stronger |
| TURN-LT-07 | partial (strength) | C3 (TURN-LEFT-INT-03) | SHOULD | MUST | stronger |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-05 | C9 (TURN-LEFT-ON-GREEN-09) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C2 (TURN-LEFT-INT-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-05 | C2 (TURN-LEFT-INT-02) | ADVICE | INSTRUCTION |
| TURN-LT-07 | C3 (TURN-LEFT-INT-03) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIGN-03 | C8 (TURN-U-TURN-08) | 6.124, 6.124-f1 | 7.79 | 0.0% |
| TURN-PROC-10 | C2 (TURN-LEFT-INT-02) | 7.57, 7.64 | 7.73, 7.74, 7.75, 7.76, 7.77 | 0.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-07 | C1 (TURN-RIGHT-INT-01), C2 (TURN-LEFT-INT-02) | reasonable turning speed | at least 100 feet; at least 100 feet |
| TURN-PROC-10 | C2 (TURN-LEFT-INT-02) | proper lane | at least 100 feet |
| TURN-RT-01 | C1 (TURN-RIGHT-INT-01) | well ahead; when it is safe | at least 100 feet |
| TURN-RT-03 | C1 (TURN-RIGHT-INT-01) | as close as possible; swinging wide | at least 100 feet |
| TURN-LT-01 | C2 (TURN-LEFT-INT-02) | well ahead; when it is safe; center lane | at least 100 feet |
| TURN-LT-08 | C4 (TURN-LEFT-INT-04) | interfere the least | (none) |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C9 (TURN-LEFT-ON-GREEN-09) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C2 (TURN-LEFT-INT-02), C5 (TURN-LEFT-INT-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
