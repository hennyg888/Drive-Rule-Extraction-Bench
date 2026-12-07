# Field agreement: tx_turning_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_turning_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 49 of 60 (45 covered, 4 partial), 53 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.6% |
| | same polarity (positive vs NOT) | 94.3% |
| | same strength (MUST > SHOULD > MAY) | 94.3% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 90.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.2% |
| evidence | block precision · recall · Jaccard | 98.0% · 75.2% · 73.1% |
| | section precision · recall · Jaccard | 98.0% · 92.0% · 90.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 60.8% · 76.5% |
| penalty | gold penalties kept | 0 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 10 (30.0%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-07 | covered | C25 (TURN-LIT-09) | MAY | MUST | stronger |
| TURN-SIG-10 | partial (strength) | C32 (TURN-SIGN-04) | MUST NOT | MAY | weaker |
| TURN-PROC-01 | covered | C4 (TURN-GEN-02) | MUST | MUST NOT | same |
| TURN-PROC-05 | covered | C7 (TURN-GEN-05) | MUST | MUST NOT | same |
| TURN-USER-05 | partial (strength) | C42 (TURN-RGT-07) | MUST NOT | SHOULD NOT | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-07 | C25 (TURN-LIT-09) | PERMISSION | REQUIREMENT |
| TURN-SIG-10 | C32 (TURN-SIGN-04) | REQUIREMENT | PERMISSION |
| TURN-LT-02 | C45 (TURN-LFT-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-03 | C45 (TURN-LFT-03) | INSTRUCTION | REQUIREMENT |
| TURN-USER-05 | C42 (TURN-RGT-07) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C23 (TURN-LIT-07) | it is safe to do so | the DRIVER can proceed safely |
| TURN-SIG-07 | C24 (TURN-LIT-08), C25 (TURN-LIT-09) | carefully | (none) |
| TURN-SIG-08 | C27 (TURN-LIT-11) | safely | (none) |
| TURN-SIG-09 | C28 (TURN-LIT-12) | use caution | protected light |
| TURN-SIGN-09 | C35 (TURN-MARK-02) | have time to slow down or stop | safe |
| TURN-RT-03 | C39 (TURN-RGT-04) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C43 (TURN-LFT-01) | center lane | well ahead; safe |
| TURN-USER-02 | C59 (TURN-MOTO-02) | carefully | (none) |
| TURN-USER-04 | C41 (TURN-RGT-06) | slow down; merge with the bicycle traffic | (none) |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C26 (TURN-LIT-10) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C22 (TURN-LIT-06) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIGN-12 | C2 (TURN-INT-02) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C45 (TURN-LFT-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
