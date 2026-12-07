# Field agreement: tx_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 35 of 60 (32 covered, 3 partial), 41 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 70.7% |
| | same polarity (positive vs NOT) | 90.2% |
| | same strength (MUST > SHOULD > MAY) | 78.0% |
| | stronger · weaker · not a valid modal | 4 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 11 · 1 |
| force | exact | 58.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.6% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 16.7% · 10.0% |
| penalty | gold penalties kept | 0 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 10 (40.0%) |
| | extracted terms with no gold equivalent | 3 of 7 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-02 | covered | C25 (TURN-LITE-06) | MAY | MAY ONLY | same |
| TURN-SIG-03 | covered | C24 (TURN-LITE-05) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C25 (TURN-LITE-06) | MUST | MAY ONLY | weaker |
| TURN-SIG-06 | covered | C22 (TURN-LITE-03) | MUST | MAY | weaker |
| TURN-SIG-09 | covered | C21 (TURN-LITE-02) | SHOULD | MAY | weaker |
| TURN-SIGN-01 | covered | C3 (TURN-GEN-03) | MUST | MUST NOT | same |
| TURN-SIGN-05 | covered | C7 (TURN-LANE-03) | MAY | MUST | stronger |
| TURN-SIGN-08 | covered | C9 (TURN-LANE-05) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-13 | covered | C4 (TURN-GEN-04) | MAY | MUST NOT | stronger |
| TURN-RT-03 | covered | C45 (TURN-PROC-04) | MUST | MUST NOT | same |
| TURN-LT-05 | partial (action) | C6 (TURN-LANE-02) | SHOULD | MUST | stronger |
| TURN-LT-07 | covered | C6 (TURN-LANE-02) | SHOULD | MUST | stronger |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C24 (TURN-LITE-05) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C25 (TURN-LITE-06) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C22 (TURN-LITE-03) | REQUIREMENT | PERMISSION |
| TURN-SIG-09 | C21 (TURN-LITE-02) | ADVICE | PERMISSION |
| TURN-SIGN-05 | C7 (TURN-LANE-03) | PERMISSION | REQUIREMENT |
| TURN-SIGN-08 | C9 (TURN-LANE-05) | REQUIREMENT | PERMISSION |
| TURN-SIGN-13 | C4 (TURN-GEN-04) | PERMISSION | REQUIREMENT |
| TURN-PROC-06 | C5 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-06 | C6 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-10 | C5 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-10 | C6 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C14 (TURN-SIGN-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C5 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C5 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C6 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-05 | C6 (TURN-LANE-02) | ADVICE | REQUIREMENT |
| TURN-LT-07 | C6 (TURN-LANE-02) | ADVICE | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C20 (TURN-LITE-01) | it is safe to do so | (none) |
| TURN-SIG-07 | C21 (TURN-LITE-02) | carefully | cautiously |
| TURN-SIG-08 | C21 (TURN-LITE-02) | safely | cautiously |
| TURN-SIG-09 | C21 (TURN-LITE-02) | use caution | cautiously |
| TURN-PROC-03 | C42 (TURN-PROC-01) | proper lane; as soon as possible | well ahead of the turn; when it is safe to do so |
| TURN-PROC-06 | C5 (TURN-LANE-01), C6 (TURN-LANE-02) | well in advance | as closely as practicable |
| TURN-PROC-07 | C43 (TURN-PROC-02) | reasonable turning speed | (none) |
| TURN-PROC-10 | C5 (TURN-LANE-01), C6 (TURN-LANE-02) | proper lane | as closely as practicable |
| TURN-RT-03 | C5 (TURN-LANE-01), C45 (TURN-PROC-04) | as close as possible | as closely as practicable; ordinary right turn; swing wide |
| TURN-LT-01 | C42 (TURN-PROC-01), C6 (TURN-LANE-02) | center lane | well ahead of the turn; when it is safe to do so |
| TURN-LT-05 | C6 (TURN-LANE-02) | interfere the least | (none) |
| TURN-USER-07 | C46 (TURN-PROC-05) | a possibility | setting up for a wide right turn |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C28 (TURN-YLD-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C22 (TURN-LITE-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIGN-12 | C31 (TURN-YLD-04) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C28 (TURN-YLD-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
| ROADWAY | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
