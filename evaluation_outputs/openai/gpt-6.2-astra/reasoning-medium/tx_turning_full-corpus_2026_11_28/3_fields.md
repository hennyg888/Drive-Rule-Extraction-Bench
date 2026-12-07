# Field agreement: tx_turning_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 60 of 60 (53 covered, 7 partial), 64 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 95.3% |
| | same strength (MUST > SHOULD > MAY) | 90.6% |
| | stronger · weaker · not a valid modal | 2 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 3 |
| force | exact | 89.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 73.4% · 88.3% · 65.1% |
| | section precision · recall · Jaccard | 78.3% · 97.7% · 77.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 74.4% · 75.3% |
| penalty | gold penalties kept | 3 of 5 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 10 (50.0%) |
| | extracted terms with no gold equivalent | 4 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-03 | covered | C18 (TURN-CTRL-02) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C19 (TURN-CTRL-03) | MUST | MAY | weaker |
| TURN-SIG-06 | covered | C20 (TURN-CTRL-04) | MUST | MAY | weaker |
| TURN-SIG-10 | partial (strength) | C26 (TURN-CTRL-10) | MUST NOT | MAY | weaker |
| TURN-PROC-01 | covered | C3 (TURN-PREP-03) | MUST | MUST NOT | same |
| TURN-PROC-04 | partial (strength) | C5 (TURN-PREP-05) | SHOULD | MUST | stronger |
| TURN-PROC-08 | covered | C7 (TURN-PREP-07) | MUST NOT | MUST | same |
| TURN-COND-01 | partial (strength) | C77 (TURN-COND-07) | SHOULD | MUST | stronger |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C18 (TURN-CTRL-02) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C19 (TURN-CTRL-03) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C20 (TURN-CTRL-04) | REQUIREMENT | PERMISSION |
| TURN-SIG-10 | C26 (TURN-CTRL-10) | REQUIREMENT | PERMISSION |
| TURN-PROC-04 | C5 (TURN-PREP-05) | ADVICE | INSTRUCTION |
| TURN-USER-06 | C62 (TURN-USER-13) | INSTRUCTION | REQUIREMENT |
| TURN-COND-01 | C77 (TURN-COND-07) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIGN-10 | C27 (TURN-LANE-01) | if necessary | (none) |
| TURN-PROC-03 | C5 (TURN-PREP-05) | proper lane | as soon as possible; sooner |
| TURN-PROC-04 | C5 (TURN-PREP-05) | proper lane | as soon as possible; sooner |
| TURN-PROC-05 | C6 (TURN-PREP-06) | proper lane | (none) |
| TURN-IND-02 | C10 (TURN-SIG-01) | in plenty of time | easily visible |
| TURN-RT-03 | C40 (TURN-RIGHT-03) | swinging wide | as close as possible |
| TURN-LT-01 | C43 (TURN-LEFT-02) | when it is safe; center lane | well ahead; safely |
| TURN-USER-02 | C56 (TURN-USER-07) | carefully | (none) |
| TURN-USER-04 | C59 (TURN-USER-10) | merge with the bicycle traffic | slow down |
| TURN-COND-01 | C77 (TURN-COND-07) | take precautions | before reaching the TURN |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIGN-10 | C27 (TURN-LANE-01) | A fine of $1 to $200, doubled in a work zone with workers present. |
| TURN-SIGN-12 | C27 (TURN-LANE-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| TURN | (no gold equivalent) |
| YIELD | YIELD |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| GAP | (no gold equivalent) |
