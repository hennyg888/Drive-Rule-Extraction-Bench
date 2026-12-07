# Field agreement: tx_turning_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 31 of 60 (25 covered, 6 partial), 36 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 94.4% |
| | same strength (MUST > SHOULD > MAY) | 88.9% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 1 |
| force | exact | 86.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 76.2% · 76.2% |
| | section precision · recall · Jaccard | 100.0% · 91.9% · 91.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 40.3% · 100.0% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 10 (20.0%) |
| | extracted terms with no gold equivalent | 2 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-05 | covered | C28 (TNR-SGNL-06) | MUST | MAY | weaker |
| TURN-SIG-06 | covered | C26 (TNR-SGNL-04) | MUST | MAY | weaker |
| TURN-PROC-01 | covered | C1 (TNR-GEN-01) | MUST | MUST NOT | same |
| TURN-PROC-05 | covered | C3 (TNR-GEN-03) | MUST | MUST NOT | same |
| TURN-PROC-07 | covered | C5 (TNR-GEN-05) | MUST | SHOULD | weaker |
| TURN-LT-08 | partial (strength) | C21 (TNR-LEFT-08) | MUST | SHOULD | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-05 | C28 (TNR-SGNL-06) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C26 (TNR-SGNL-04) | REQUIREMENT | PERMISSION |
| TURN-PROC-05 | C3 (TNR-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-07 | C5 (TNR-GEN-05) | INSTRUCTION | ADVICE |
| TURN-LT-08 | C21 (TNR-LEFT-08) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-07 | C27 (TNR-SGNL-05) | carefully | (none) |
| TURN-SIG-08 | C29 (TNR-SGNL-07) | safely | (none) |
| TURN-PROC-05 | C3 (TNR-GEN-03) | proper lane | (none) |
| TURN-PROC-09 | C7 (TNR-GEN-07) | proper turn lane | (none) |
| TURN-PROC-10 | C8 (TNR-GEN-08) | proper lane | (none) |
| TURN-RT-01 | C9 (TNR-RIGHT-01) | well ahead | when it is safe |
| TURN-RT-03 | C12 (TNR-RIGHT-04) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C14 (TNR-LEFT-01) | well ahead; center lane | when it is safe |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C28 (TNR-SGNL-06) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C26 (TNR-SGNL-04) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C18 (TNR-LEFT-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| PROPER LANE | (no gold equivalent) |
| TURN SIGNAL | (no gold equivalent) |
