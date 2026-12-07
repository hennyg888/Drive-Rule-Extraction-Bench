# Field agreement: tx_turning_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_turning_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 56 of 60 (50 covered, 6 partial), 58 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.9% |
| | same polarity (positive vs NOT) | 93.1% |
| | same strength (MUST > SHOULD > MAY) | 93.1% |
| | stronger · weaker · not a valid modal | 1 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 3 |
| force | exact | 93.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.0% · 84.0% · 82.3% |
| | section precision · recall · Jaccard | 97.3% · 96.8% · 94.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 89.6% · 94.2% |
| penalty | gold penalties kept | 2 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 10 (70.0%) |
| | extracted terms with no gold equivalent | 3 of 10 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-10 | covered | C9 (TURN-SIG-09) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-08 | partial (strength) | C18 (TURN-SIGN-09) | MUST NOT | SHOULD NOT | weaker |
| TURN-SIGN-09 | covered | C17 (TURN-SIGN-08) | SHOULD | SHOULD NOT | same |
| TURN-PROC-01 | covered | C29 (TURN-PROC-09) | MUST | MUST NOT | same |
| TURN-PROC-04 | partial (strength) | C31 (TURN-PROC-11) | SHOULD | MUST | stronger |
| TURN-PROC-05 | covered | C32 (TURN-PROC-12) | MUST | MUST NOT | same |
| TURN-USER-05 | partial (strength) | C56 (TURN-USER-05) | MUST NOT | SHOULD NOT | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-10 | C9 (TURN-SIG-09) | REQUIREMENT | PERMISSION |
| TURN-SIGN-08 | C18 (TURN-SIGN-09) | REQUIREMENT | ADVICE |
| TURN-PROC-04 | C31 (TURN-PROC-11) | ADVICE | INSTRUCTION |
| TURN-USER-05 | C56 (TURN-USER-05) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIGN-09 | C17 (TURN-SIGN-08) | safe left turn | time to slow down or stop |
| TURN-PROC-04 | C31 (TURN-PROC-11) | sooner | proper lane; as soon as possible |
| TURN-RT-03 | C40 (TURN-RT-04) | swinging wide | as close as possible |
| TURN-USER-04 | C55 (TURN-USER-04) | slow down; merge with the bicycle traffic | (none) |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-06 | C5 (TURN-SIG-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIGN-10 | C20 (TURN-SIGN-11) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TURN | (no gold equivalent) |
| RIGHT TURN ON RED | (no gold equivalent) |
| YIELD | YIELD |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| MOTORCYCLE | MOTORCYCLE |
| CENTER LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
