# Field agreement: tx_turning_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 20 of 60 (18 covered, 2 partial), 24 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.7% |
| | same polarity (positive vs NOT) | 95.8% |
| | same strength (MUST > SHOULD > MAY) | 95.8% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 91.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 74.8% · 74.8% |
| | section precision · recall · Jaccard | 100.0% · 95.0% · 95.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 27.3% · 100.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-PROC-05 | covered | C4 (TURN-GEN-04) | MUST | MUST NOT | same |
| TURN-LT-08 | partial (strength) | C24 (TURN-LEFT-08) | MUST | SHOULD | weaker |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-LT-05 | C22 (TURN-LEFT-06) | ADVICE | INSTRUCTION |
| TURN-LT-07 | C23 (TURN-LEFT-07) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-01 | C1 (TURN-GEN-01) | last-minute | (none) |
| TURN-PROC-03 | C3 (TURN-GEN-03) | proper lane; as soon as possible | (none) |
| TURN-PROC-05 | C4 (TURN-GEN-04) | proper lane | (none) |
| TURN-PROC-09 | C10 (TURN-GEN-10) | proper turn lane | (none) |
| TURN-PROC-10 | C11 (TURN-GEN-11) | proper lane | (none) |
| TURN-RT-01 | C12 (TURN-RIGHT-01) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C15 (TURN-RIGHT-04) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C17 (TURN-LEFT-01) | well ahead; when it is safe; center lane | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-LT-04 | C21 (TURN-LEFT-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PROPER LANE | (no gold equivalent) |
