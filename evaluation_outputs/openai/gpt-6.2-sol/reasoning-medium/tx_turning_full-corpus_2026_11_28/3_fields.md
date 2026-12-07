# Field agreement: tx_turning_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 59 of 60 (51 covered, 8 partial), 66 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 93.9% |
| | same strength (MUST > SHOULD > MAY) | 86.4% |
| | stronger · weaker · not a valid modal | 2 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 5 |
| force | exact | 84.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 63.3% · 84.1% · 56.7% |
| | section precision · recall · Jaccard | 70.3% · 95.2% · 68.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 56.4% · 59.0% |
| penalty | gold penalties kept | 0 of 5 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 10 (60.0%) |
| | extracted terms with no gold equivalent | 8 of 14 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-03 | covered | C16 (TURN-SIG-04) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C17 (TURN-SIG-05) | MUST | MAY | weaker |
| TURN-SIG-05 | covered | C23 (TURN-SIG-11) | MUST | MAY | weaker |
| TURN-SIG-06 | covered | C22 (TURN-SIG-10) | MUST | MAY | weaker |
| TURN-SIG-10 | partial (strength) | C28 (TURN-SIG-16) | MUST NOT | MAY | weaker |
| TURN-PROC-01 | covered | C48 (TURN-PROC-05) | MUST | MUST NOT | same |
| TURN-PROC-04 | partial (strength) | C50 (TURN-PROC-07) | SHOULD | MUST | stronger |
| TURN-PROC-08 | covered | C53 (TURN-PROC-10) | MUST NOT | MUST | same |
| TURN-USER-05 | partial (strength) | C87 (TURN-USER-06) | MUST NOT | SHOULD | weaker |
| TURN-USER-07 | partial (strength) | C83 (TURN-USER-02) | MUST NOT | SHOULD NOT | weaker |
| TURN-COND-01 | partial (strength) | C72 (TURN-HAZ-04) | SHOULD | MUST | stronger |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C16 (TURN-SIG-04) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C17 (TURN-SIG-05) | REQUIREMENT | PERMISSION |
| TURN-SIG-05 | C23 (TURN-SIG-11) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C22 (TURN-SIG-10) | REQUIREMENT | PERMISSION |
| TURN-SIG-10 | C28 (TURN-SIG-16) | REQUIREMENT | PERMISSION |
| TURN-PROC-04 | C50 (TURN-PROC-07) | ADVICE | INSTRUCTION |
| TURN-USER-05 | C87 (TURN-USER-06) | INSTRUCTION | ADVICE |
| TURN-USER-06 | C7 (TURN-YLD-07) | INSTRUCTION | REQUIREMENT |
| TURN-USER-07 | C83 (TURN-USER-02) | INSTRUCTION | ADVICE |
| TURN-COND-01 | C72 (TURN-HAZ-04) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C23 (TURN-SIG-11) | it is safe to do so | it is safe to make the intended TURN |
| TURN-SIG-08 | C26 (TURN-SIG-14) | safely | it is safe to enter the intersection |
| TURN-SIGN-10 | C29 (TURN-SGN-01), C9 (TURN-YLD-09) | if necessary | (none) |
| TURN-PROC-03 | C50 (TURN-PROC-07) | proper lane | as soon as possible; sooner when traffic is moving faster |
| TURN-PROC-04 | C50 (TURN-PROC-07) | proper lane | as soon as possible; sooner when traffic is moving faster |
| TURN-PROC-05 | C51 (TURN-PROC-08) | proper lane | (none) |
| TURN-PROC-09 | C54 (TURN-PROC-11) | proper turn lane | (none) |
| TURN-PROC-10 | C54 (TURN-PROC-11) | proper lane | (none) |
| TURN-IND-02 | C44 (TURN-PROC-01) | in plenty of time | others can easily see it |
| TURN-RT-03 | C60 (TURN-PATH-05) | swinging wide | as close as possible |
| TURN-LT-01 | C62 (TURN-PATH-07), C49 (TURN-PROC-06) | center lane | when it is safe; well ahead of the turning point; when it is safe |
| TURN-USER-02 | C85 (TURN-USER-04) | carefully | (none) |
| TURN-USER-04 | C87 (TURN-USER-06) | merge with the bicycle traffic | near the intended turn path; slow down |
| TURN-USER-07 | C83 (TURN-USER-02) | a possibility | may be preparing to make a right TURN |
| TURN-COND-01 | C72 (TURN-HAZ-04) | start slowing down before reaching the turn | winter driving conditions; take precautions |

## Gold penalties not kept (5)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C23 (TURN-SIG-11), C7 (TURN-YLD-07) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C22 (TURN-SIG-10) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIGN-10 | C29 (TURN-SGN-01), C9 (TURN-YLD-09) | A fine of $1 to $200, doubled in a work zone with workers present. |
| TURN-SIGN-12 | C9 (TURN-YLD-09) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C7 (TURN-YLD-07) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| YIELD | YIELD |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | (no gold equivalent) |
| CENTER LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| MODERN ROUNDABOUT | (no gold equivalent) |
| PEDESTRIAN HYBRID BEACON | (no gold equivalent) |
| WALK SIGNAL | (no gold equivalent) |
