# Field agreement: tx_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 35 of 60 (28 covered, 7 partial), 39 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 74.4% |
| | same polarity (positive vs NOT) | 92.3% |
| | same strength (MUST > SHOULD > MAY) | 79.5% |
| | stronger · weaker · not a valid modal | 3 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 9 · 1 |
| force | exact | 61.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 92.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 17.9% · 11.1% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 10 (50.0%) |
| | extracted terms with no gold equivalent | 4 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-03 | covered | C31 (TURN-CTRL-06) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C32 (TURN-CTRL-07) | MUST | MAY | weaker |
| TURN-SIG-05 | covered | C26 (TURN-CTRL-01) | MUST | MAY | weaker |
| TURN-SIG-06 | covered | C28 (TURN-CTRL-03) | MUST | MAY | weaker |
| TURN-SIG-09 | covered | C27 (TURN-CTRL-02) | SHOULD | MAY | weaker |
| TURN-SIGN-01 | covered | C25 (TURN-LANE-07) | MUST | MUST NOT | same |
| TURN-SIGN-05 | covered | C20 (TURN-LANE-02) | MAY | MUST | stronger |
| TURN-SIGN-13 | covered | C24 (TURN-LANE-06) | MAY | MUST NOT | stronger |
| TURN-LT-05 | partial (action) | C16 (TURN-PATH-03) | SHOULD | MUST | stronger |
| TURN-USER-05 | covered | C42 (TURN-USER-01) | MUST NOT | MUST | same |

## Force differences (15)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C31 (TURN-CTRL-06) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C32 (TURN-CTRL-07) | REQUIREMENT | PERMISSION |
| TURN-SIG-05 | C26 (TURN-CTRL-01) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C28 (TURN-CTRL-03) | REQUIREMENT | PERMISSION |
| TURN-SIG-09 | C27 (TURN-CTRL-02) | ADVICE | PERMISSION |
| TURN-SIGN-05 | C20 (TURN-LANE-02) | PERMISSION | REQUIREMENT |
| TURN-SIGN-13 | C24 (TURN-LANE-06) | PERMISSION | REQUIREMENT |
| TURN-PROC-06 | C14 (TURN-PATH-01) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-06 | C15 (TURN-PATH-02) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C7 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C14 (TURN-PATH-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C14 (TURN-PATH-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C15 (TURN-PATH-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-03 | C15 (TURN-PATH-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-05 | C16 (TURN-PATH-03) | ADVICE | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C26 (TURN-CTRL-01) | it is safe to do so | (none) |
| TURN-SIG-07 | C27 (TURN-CTRL-02) | carefully | cautiously |
| TURN-SIG-08 | C27 (TURN-CTRL-02) | safely | cautiously |
| TURN-SIG-09 | C27 (TURN-CTRL-02) | use caution | cautiously |
| TURN-PROC-03 | C3 (TURN-PREP-03) | proper lane | as soon as possible |
| TURN-PROC-05 | C4 (TURN-PREP-04) | proper lane | safely; at the last moment |
| TURN-PROC-06 | C14 (TURN-PATH-01), C15 (TURN-PATH-02) | well in advance | as closely as practicable |
| TURN-RT-01 | C14 (TURN-PATH-01) | well ahead; when it is safe | as closely as practicable |
| TURN-RT-03 | C14 (TURN-PATH-01) | as close as possible; swinging wide | as closely as practicable |
| TURN-LT-01 | C15 (TURN-PATH-02) | well ahead; when it is safe; center lane | (none) |
| TURN-LT-05 | C16 (TURN-PATH-03) | interfere the least | if practicable |
| TURN-USER-07 | C44 (TURN-USER-03) | a possibility | large vehicle |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C26 (TURN-CTRL-01), C34 (TURN-YLD-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C28 (TURN-CTRL-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C34 (TURN-YLD-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| INTERSECTION | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| YIELD | YIELD |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
