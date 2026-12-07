# Field agreement: tx_turning_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 43 of 60 (33 covered, 10 partial), 45 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.2% |
| | same polarity (positive vs NOT) | 93.3% |
| | same strength (MUST > SHOULD > MAY) | 84.4% |
| | stronger · weaker · not a valid modal | 0 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 7 |
| force | exact | 82.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 99.2% · 72.9% · 72.8% |
| | section precision · recall · Jaccard | 100.0% · 94.6% · 94.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 32.4% · 100.0% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 10 (30.0%) |
| | extracted terms with no gold equivalent | 12 of 15 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-10 | partial (strength) | C27 (TURN-LEFT-10) | MUST NOT | MAY | weaker |
| TURN-SIGN-08 | partial (strength) | C25 (TURN-LEFT-08) | MUST NOT | SHOULD NOT | weaker |
| TURN-SIGN-11 | partial (strength) | C12 (TURN-GEN-12) | MUST | SHOULD | weaker |
| TURN-PROC-01 | covered | C4 (TURN-GEN-04) | MUST | MUST NOT | same |
| TURN-USER-01 | partial (strength) | C56 (TURN-USER-01) | MUST | SHOULD | weaker |
| TURN-USER-02 | partial (strength) | C58 (TURN-USER-03) | MUST | SHOULD | weaker |
| TURN-USER-03 | partial (strength) | C61 (TURN-USER-06) | MUST | SHOULD | weaker |
| TURN-USER-05 | partial (strength) | C39 (TURN-RIGHT-07) | MUST NOT | SHOULD | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-10 | C27 (TURN-LEFT-10) | REQUIREMENT | PERMISSION |
| TURN-SIGN-08 | C25 (TURN-LEFT-08) | REQUIREMENT | ADVICE |
| TURN-SIGN-11 | C12 (TURN-GEN-12) | INSTRUCTION | ADVICE |
| TURN-LT-04 | C18 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-USER-01 | C56 (TURN-USER-01) | INSTRUCTION | ADVICE |
| TURN-USER-02 | C58 (TURN-USER-03) | INSTRUCTION | ADVICE |
| TURN-USER-03 | C61 (TURN-USER-06) | INSTRUCTION | ADVICE |
| TURN-USER-05 | C39 (TURN-RIGHT-07) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-07 | C17 (TURN-REDL-04) | carefully | (none) |
| TURN-SIG-08 | C23 (TURN-LEFT-06) | safely | (none) |
| TURN-SIGN-09 | C26 (TURN-LEFT-09) | safe left turn | time to slow down or stop |
| TURN-PROC-03 | C6 (TURN-GEN-06) | proper lane | as soon as possible |
| TURN-PROC-05 | C7 (TURN-GEN-07) | proper lane | (none) |
| TURN-PROC-09 | C10 (TURN-GEN-10) | proper turn lane | (none) |
| TURN-PROC-10 | C11 (TURN-GEN-11) | proper lane | (none) |
| TURN-RT-01 | C34 (TURN-RIGHT-02) | when it is safe | well ahead |
| TURN-RT-03 | C37 (TURN-RIGHT-05) | as close as possible; swinging wide | (none) |
| TURN-LT-06 | C30 (TURN-LEFT-13) | if necessary | (none) |
| TURN-USER-02 | C58 (TURN-USER-03) | carefully | (none) |
| TURN-USER-03 | C61 (TURN-USER-06) | to be sure the MOTORCYCLE is going to turn | (none) |
| TURN-USER-04 | C39 (TURN-RIGHT-07) | slow down; merge with the bicycle traffic | (none) |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C19 (TURN-LEFT-02) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C18 (TURN-LEFT-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| MOTORCYCLIST | (no gold equivalent) |
| TURNING POINT | (no gold equivalent) |
| PROPER LANE | (no gold equivalent) |
| ONE WAY SIGN | (no gold equivalent) |
| TWO LEFT-TURN LANES SIGN | (no gold equivalent) |
| NO LEFT TURN SIGN | (no gold equivalent) |
| NO U-TURN SIGN | (no gold equivalent) |
| PROTECTED LEFT TURN SIGNAL | (no gold equivalent) |
| CENTER LANE | SHARED LEFT-TURN LANE |
| CENTER LANE ONLY SIGN | (no gold equivalent) |
| LEFT TURN SIGNAL SIGN | (no gold equivalent) |
| RIGHT LANE MUST TURN RIGHT SIGN | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
