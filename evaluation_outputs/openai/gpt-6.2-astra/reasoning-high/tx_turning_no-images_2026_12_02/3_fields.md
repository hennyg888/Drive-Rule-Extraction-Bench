# Field agreement: tx_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 60 of 60 (49 covered, 11 partial), 65 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.7% |
| | same polarity (positive vs NOT) | 95.4% |
| | same strength (MUST > SHOULD > MAY) | 90.8% |
| | stronger · weaker · not a valid modal | 2 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 6 |
| force | exact | 89.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 71.9% · 88.2% · 63.3% |
| | section precision · recall · Jaccard | 81.0% · 98.2% · 79.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 77.6% · 81.5% |
| penalty | gold penalties kept | 4 of 5 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 10 (60.0%) |
| | extracted terms with no gold equivalent | 3 of 9 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-02 | partial (strength) | C8 (TURN-LIGHT-04) | MAY | MAY ONLY | same |
| TURN-SIG-06 | covered | C9 (TURN-LIGHT-05) | MUST | MAY | weaker |
| TURN-SIG-10 | partial (strength) | C17 (TURN-LIGHT-13) | MUST NOT | MAY | weaker |
| TURN-SIGN-01 | covered | C24 (TURN-SIGN-07) | MUST | MUST NOT | same |
| TURN-SIGN-07 | partial (strength) | C27 (TURN-LANE-01) | MUST NOT | SHOULD NOT | weaker |
| TURN-PROC-04 | partial (strength) | C39 (TURN-PROC-03) | SHOULD | MUST | stronger |
| TURN-USER-05 | partial (strength) | C78 (TURN-SHARE-07) | MUST NOT | SHOULD | weaker |
| TURN-COND-01 | partial (strength) | C67 (TURN-ROAD-11) | SHOULD | MUST | stronger |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-06 | C9 (TURN-LIGHT-05) | REQUIREMENT | PERMISSION |
| TURN-SIG-10 | C17 (TURN-LIGHT-13) | REQUIREMENT | PERMISSION |
| TURN-SIGN-07 | C27 (TURN-LANE-01) | REQUIREMENT | ADVICE |
| TURN-PROC-04 | C39 (TURN-PROC-03) | ADVICE | INSTRUCTION |
| TURN-LT-04 | C1 (TURN-ROW-01) | REQUIREMENT | INSTRUCTION |
| TURN-USER-05 | C78 (TURN-SHARE-07) | INSTRUCTION | ADVICE |
| TURN-COND-01 | C67 (TURN-ROAD-11) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-08 | C15 (TURN-LIGHT-11) | safely | safe to enter |
| TURN-PROC-03 | C39 (TURN-PROC-03) | proper lane | as soon as possible; sooner |
| TURN-PROC-04 | C39 (TURN-PROC-03) | proper lane | as soon as possible; sooner |
| TURN-PROC-05 | C40 (TURN-PROC-04) | proper lane | (none) |
| TURN-IND-02 | C32 (TURN-SIG-01) | in plenty of time | easily see it |
| TURN-RT-03 | C48 (TURN-RIGHT-04) | swinging wide | as close as possible |
| TURN-LT-01 | C50 (TURN-LEFT-01) | center lane | well ahead; when it is safe |
| TURN-USER-04 | C78 (TURN-SHARE-07) | merge with the bicycle traffic | slow down |
| TURN-COND-01 | C67 (TURN-ROAD-11) | take precautions; start slowing down before reaching the turn | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIGN-10 | C18 (TURN-SIGN-01) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| U-TURN | U-TURN |
| BLIND SPOT | (no gold equivalent) |
| LEFT-TURN CENTER LANE | SHARED LEFT-TURN LANE |
| MODERN ROUNDABOUT | (no gold equivalent) |
| GAP | (no gold equivalent) |
