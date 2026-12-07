# Field agreement: tx_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 58 of 60 (54 covered, 4 partial), 60 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.3% |
| | same polarity (positive vs NOT) | 93.3% |
| | same strength (MUST > SHOULD > MAY) | 93.3% |
| | stronger · weaker · not a valid modal | 2 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 2 |
| force | exact | 91.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 71.0% · 86.7% · 61.4% |
| | section precision · recall · Jaccard | 81.2% · 96.9% · 79.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 69.9% · 72.6% |
| penalty | gold penalties kept | 4 of 5 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 6 of 10 (60.0%) |
| | extracted terms with no gold equivalent | 2 of 8 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-06 | covered | C26 (TURN-SIG-05) | MUST | MAY | weaker |
| TURN-SIG-10 | covered | C42 (TURN-MARK-11) | MUST NOT | MUST | same |
| TURN-PROC-01 | covered | C6 (TURN-PREP-06) | MUST | MUST NOT | same |
| TURN-PROC-04 | covered | C8 (TURN-PREP-08) | SHOULD | MUST | stronger |
| TURN-PROC-08 | covered | C9 (TURN-PREP-09) | MUST NOT | MUST | same |
| TURN-USER-05 | partial (strength) | C50 (TURN-USER-07) | MUST NOT | SHOULD | weaker |
| TURN-COND-01 | partial (strength) | C60 (TURN-COND-05) | SHOULD | MUST | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-06 | C26 (TURN-SIG-05) | REQUIREMENT | PERMISSION |
| TURN-PROC-04 | C8 (TURN-PREP-08) | ADVICE | INSTRUCTION |
| TURN-LT-04 | C16 (TURN-PATH-06) | REQUIREMENT | INSTRUCTION |
| TURN-USER-05 | C50 (TURN-USER-07) | INSTRUCTION | ADVICE |
| TURN-COND-01 | C60 (TURN-COND-05) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIGN-09 | C41 (TURN-MARK-10) | safe left turn | time to slow down or stop |
| TURN-SIGN-10 | C32 (TURN-MARK-01) | if necessary | (none) |
| TURN-PROC-03 | C8 (TURN-PREP-08) | proper lane | as soon as possible |
| TURN-PROC-04 | C8 (TURN-PREP-08) | proper lane; sooner | as soon as possible |
| TURN-PROC-05 | C8 (TURN-PREP-08) | proper lane | as soon as possible |
| TURN-IND-02 | C2 (TURN-PREP-02) | in plenty of time | easily see |
| TURN-RT-03 | C13 (TURN-PATH-03) | swinging wide | as close as possible |
| TURN-LT-01 | C14 (TURN-PATH-04) | center lane | well ahead; when safe |
| TURN-USER-02 | C48 (TURN-USER-05) | carefully | (none) |
| TURN-USER-04 | C50 (TURN-USER-07) | merge with the bicycle traffic | slow down |
| TURN-USER-07 | C46 (TURN-USER-03) | a possibility | might make a right turn |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-06 | C26 (TURN-SIG-05) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| ROUNDABOUT | (no gold equivalent) |
