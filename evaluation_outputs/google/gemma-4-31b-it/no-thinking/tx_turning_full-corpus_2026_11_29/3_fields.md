# Field agreement: tx_turning_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 18 of 60 (13 covered, 5 partial), 22 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.9% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 90.9% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 86.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 59.1% · 59.1% |
| | section precision · recall · Jaccard | 100.0% · 93.3% · 93.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 35.0% · 100.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-05 | partial (strength) | C17 (TURN-LEFT-04) | SHOULD | MUST | stronger |
| TURN-LT-07 | partial (strength) | C18 (TURN-LEFT-05) | SHOULD | MUST | stronger |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-LT-04 | C16 (TURN-LEFT-03) | REQUIREMENT | INSTRUCTION |
| TURN-LT-05 | C17 (TURN-LEFT-04) | ADVICE | INSTRUCTION |
| TURN-LT-07 | C18 (TURN-LEFT-05) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-01 | C1 (TURN-GEN-01) | last-minute | (none) |
| TURN-PROC-03 | C3 (TURN-GEN-03) | proper lane | as soon as possible |
| TURN-PROC-09 | C7 (TURN-GEN-07) | proper turn lane | (none) |
| TURN-PROC-10 | C8 (TURN-GEN-08) | proper lane | (none) |
| TURN-RT-01 | C9 (TURN-RIGHT-01) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C12 (TURN-RIGHT-04) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C14 (TURN-LEFT-01) | well ahead; when it is safe; center lane | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-LT-04 | C16 (TURN-LEFT-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PROPER LANE | (no gold equivalent) |
