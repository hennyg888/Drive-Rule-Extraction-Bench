# Field agreement: tx_turning_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_turning_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 32 of 60 (26 covered, 6 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 94.6% |
| | same polarity (positive vs NOT) | 97.3% |
| | same strength (MUST > SHOULD > MAY) | 97.3% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 94.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 72.4% · 72.4% |
| | section precision · recall · Jaccard | 100.0% · 87.8% · 87.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 42.4% · 100.0% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 10 (0.0%) |
| | extracted terms with no gold equivalent | 1 of 1 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIGN-09 | partial (strength) | C40 (TURN-LANE-01) | SHOULD | MUST | stronger |
| TURN-PROC-01 | covered | C4 (TURN-GEN-04) | MUST | MUST NOT | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIGN-08 | C41 (TURN-LANE-02) | REQUIREMENT | INSTRUCTION |
| TURN-SIGN-09 | C40 (TURN-LANE-01) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-07 | C29 (TURN-SIG-04) | carefully | (none) |
| TURN-SIGN-09 | C40 (TURN-LANE-01) | have time to slow down or stop; safe left turn | (none) |
| TURN-PROC-01 | C4 (TURN-GEN-04) | last-minute | (none) |
| TURN-PROC-03 | C6 (TURN-GEN-06) | proper lane | as soon as possible |
| TURN-PROC-09 | C9 (TURN-GEN-09) | proper turn lane | (none) |
| TURN-PROC-10 | C10 (TURN-GEN-10) | proper lane | (none) |
| TURN-RT-03 | C16 (TURN-RIGHT-05) | swinging wide | as close as possible |
| TURN-LT-01 | C18 (TURN-LEFT-01) | center lane | well ahead; when safe |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C31 (TURN-SIG-06) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C33 (TURN-SIG-08) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C22 (TURN-LEFT-05), C11 (TURN-GEN-11) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| ROUNDABOUT | (no gold equivalent) |
