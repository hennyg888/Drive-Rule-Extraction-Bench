# Field agreement: tx_turning_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 28 of 60 (24 covered, 4 partial), 32 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 96.9% |
| | same strength (MUST > SHOULD > MAY) | 90.6% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 81.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 96.4% · 53.0% · 53.0% |
| | section precision · recall · Jaccard | 96.4% · 90.0% · 90.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 33.3% · 66.7% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 10 (20.0%) |
| | extracted terms with no gold equivalent | 3 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-01 | covered | C15 (TURN-RIGHT-05) | MAY | MUST | stronger |
| TURN-PROC-05 | covered | C3 (TURN-GEN-03) | MUST | MUST NOT | same |
| TURN-LT-05 | partial (strength) | C23 (TURN-LEFT-06) | SHOULD | MUST | stronger |
| TURN-LT-07 | partial (strength) | C24 (TURN-LEFT-07) | SHOULD | MUST | stronger |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C15 (TURN-RIGHT-05) | PERMISSION | REQUIREMENT |
| TURN-PROC-05 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C4 (TURN-GEN-04) | INSTRUCTION | REQUIREMENT |
| TURN-IND-03 | C5 (TURN-GEN-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-05 | C23 (TURN-LEFT-06) | ADVICE | INSTRUCTION |
| TURN-LT-07 | C24 (TURN-LEFT-07) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-03 | C15 (TURN-RIGHT-05) | 6.4 | 16.138 | 0.0% |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-01 | C1 (TURN-GEN-01) | last-minute | (none) |
| TURN-PROC-05 | C3 (TURN-GEN-03) | proper lane | (none) |
| TURN-PROC-09 | C8 (TURN-GEN-08) | proper turn lane | (none) |
| TURN-PROC-10 | C9 (TURN-GEN-09) | proper lane | (none) |
| TURN-RT-01 | C11 (TURN-RIGHT-01) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C14 (TURN-RIGHT-04) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C18 (TURN-LEFT-01) | well ahead; when it is safe; center lane | (none) |
| TURN-USER-04 | C16 (TURN-RIGHT-06) | slow down; merge with the bicycle traffic | (none) |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C26 (TURN-LEFT-09) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C22 (TURN-LEFT-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PROPER LANE | (no gold equivalent) |
| TURN | (no gold equivalent) |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| UNPROTECTED LEFT TURN | (no gold equivalent) |
