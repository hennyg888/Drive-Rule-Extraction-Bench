# Field agreement: tx_turning_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 31 of 60 (23 covered, 8 partial), 36 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 91.7% |
| | same strength (MUST > SHOULD > MAY) | 88.9% |
| | stronger · weaker · not a valid modal | 2 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 88.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 55.5% · 55.5% |
| | section precision · recall · Jaccard | 100.0% · 91.0% · 91.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.9% · 100.0% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 0 of 1 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIGN-08 | covered | C33 (TURN-LANE-01) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-09 | partial (strength) | C35 (TURN-LANE-03) | SHOULD | MUST | stronger |
| TURN-PROC-01 | covered | C1 (TURN-GEN-01) | MUST | MUST NOT | same |
| TURN-PROC-05 | covered | C4 (TURN-GEN-04) | MUST | MUST NOT | same |
| TURN-LT-05 | partial (strength) | C20 (TURN-LEFT-06) | SHOULD | MUST | stronger |
| TURN-LT-08 | partial (strength) | C23 (TURN-LEFT-09) | MUST | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIGN-08 | C34 (TURN-LANE-02) | REQUIREMENT | INSTRUCTION |
| TURN-SIGN-09 | C35 (TURN-LANE-03) | ADVICE | INSTRUCTION |
| TURN-LT-05 | C20 (TURN-LEFT-06) | ADVICE | INSTRUCTION |
| TURN-LT-08 | C23 (TURN-LEFT-09) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-07 | C29 (TURN-SIG-06) | carefully | (none) |
| TURN-SIGN-09 | C35 (TURN-LANE-03) | have time to slow down or stop; safe left turn | (none) |
| TURN-PROC-01 | C1 (TURN-GEN-01) | last-minute | (none) |
| TURN-PROC-03 | C3 (TURN-GEN-03) | proper lane | as soon as possible |
| TURN-PROC-05 | C4 (TURN-GEN-04) | proper lane | (none) |
| TURN-PROC-09 | C8 (TURN-GEN-08) | proper turn lane | (none) |
| TURN-PROC-10 | C9 (TURN-GEN-09) | proper lane | (none) |
| TURN-RT-01 | C10 (TURN-RIGHT-01) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C13 (TURN-RIGHT-04) | swinging wide | as close as possible |
| TURN-LT-01 | C15 (TURN-LEFT-01) | when it is safe; center lane | well ahead |
| TURN-LT-06 | C21 (TURN-LEFT-07) | if necessary | (none) |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C28 (TURN-SIG-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C27 (TURN-SIG-04) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C19 (TURN-LEFT-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
