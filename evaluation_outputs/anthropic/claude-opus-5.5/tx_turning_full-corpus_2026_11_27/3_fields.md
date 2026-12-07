# Field agreement: tx_turning_full-corpus_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_turning_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 57 of 60 (53 covered, 4 partial), 57 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.2% |
| | same polarity (positive vs NOT) | 96.5% |
| | same strength (MUST > SHOULD > MAY) | 93.0% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 91.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.1% · 85.3% · 82.4% |
| | section precision · recall · Jaccard | 98.2% · 96.7% · 94.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 78.8% · 100.0% |
| penalty | gold penalties kept | 1 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 10 of 10 (100.0%) |
| | extracted terms with no gold equivalent | 0 of 10 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-10 | covered | C10 (TURN-SIG-10) | MUST NOT | MAY ONLY | weaker |
| TURN-PROC-05 | covered | C26 (TURN-PROC-05) | MUST | MUST NOT | same |
| TURN-USER-05 | partial (strength) | C57 (TURN-USER-05) | MUST NOT | SHOULD NOT | weaker |
| TURN-USER-06 | partial (strength) | C58 (TURN-USER-06) | MUST | SHOULD | weaker |
| TURN-USER-09 | covered | C60 (TURN-USER-08) | SHOULD | MAY | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-10 | C10 (TURN-SIG-10) | REQUIREMENT | PERMISSION |
| TURN-LT-04 | C48 (TURN-LT-04) | REQUIREMENT | INSTRUCTION |
| TURN-USER-05 | C57 (TURN-USER-05) | INSTRUCTION | ADVICE |
| TURN-USER-06 | C58 (TURN-USER-06) | INSTRUCTION | ADVICE |
| TURN-USER-09 | C60 (TURN-USER-08) | ADVICE | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-08 | C8 (TURN-SIG-08) | safely | (none) |
| TURN-SIGN-09 | C19 (TURN-SIGN-09) | safe left turn | have time to slow down or stop |
| TURN-RT-03 | C44 (TURN-RT-03) | swinging wide | as close as possible |
| TURN-USER-02 | C54 (TURN-USER-02) | carefully | (none) |
| TURN-USER-03 | C55 (TURN-USER-03) | to be sure the MOTORCYCLE is going to turn | (none) |
| TURN-USER-04 | C56 (TURN-USER-04) | slow down; merge with the bicycle traffic | (none) |
| TURN-COND-01 | C61 (TURN-COND-01) | start slowing down before reaching the turn | take precautions |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C5 (TURN-SIG-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C6 (TURN-SIG-06) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIGN-10 | C20 (TURN-SIGN-10) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| YIELD | YIELD |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| ONCOMING TRAFFIC | ONCOMING TRAFFIC |
| PEDESTRIAN | PEDESTRIAN |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| U-TURN | U-TURN |
| MOTORCYCLE | MOTORCYCLE |
