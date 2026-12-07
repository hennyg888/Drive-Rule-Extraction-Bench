# Field agreement: tx_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 41 of 60 (30 covered, 11 partial), 45 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.6% |
| | same polarity (positive vs NOT) | 97.8% |
| | same strength (MUST > SHOULD > MAY) | 80.0% |
| | stronger · weaker · not a valid modal | 4 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 5 |
| force | exact | 64.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 20.6% · 14.5% |
| penalty | gold penalties kept | 0 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 10 (50.0%) |
| | extracted terms with no gold equivalent | 6 of 11 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-02 | partial (strength) | C38 (TURN-LIGHT-07) | MAY | MAY ONLY | same |
| TURN-SIG-03 | covered | C37 (TURN-LIGHT-06) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C38 (TURN-LIGHT-07) | MUST | MAY ONLY | weaker |
| TURN-SIG-06 | covered | C34 (TURN-LIGHT-03) | MUST | MAY | weaker |
| TURN-SIG-09 | covered | C33 (TURN-LIGHT-02) | SHOULD | MAY | weaker |
| TURN-SIGN-05 | covered | C24 (TURN-MARK-02) | MAY | MUST | stronger |
| TURN-PROC-01 | covered | C1 (TURN-PREP-01) | MUST | MUST NOT | same |
| TURN-PROC-04 | partial (strength) | C3 (TURN-PREP-03) | SHOULD | MUST | stronger |
| TURN-PROC-05 | partial (strength) | C4 (TURN-PREP-04) | MUST | SHOULD | weaker |
| TURN-LT-05 | partial (action) | C19 (TURN-PATH-05) | SHOULD | MUST | stronger |
| TURN-LT-07 | partial (strength) | C20 (TURN-PATH-06) | SHOULD | MUST | stronger |

## Force differences (16)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C37 (TURN-LIGHT-06) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C38 (TURN-LIGHT-07) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C34 (TURN-LIGHT-03) | REQUIREMENT | PERMISSION |
| TURN-SIG-09 | C33 (TURN-LIGHT-02) | ADVICE | PERMISSION |
| TURN-SIGN-05 | C24 (TURN-MARK-02) | PERMISSION | REQUIREMENT |
| TURN-PROC-04 | C3 (TURN-PREP-03) | ADVICE | INSTRUCTION |
| TURN-PROC-05 | C4 (TURN-PREP-04) | INSTRUCTION | ADVICE |
| TURN-PROC-06 | C15 (TURN-PATH-01) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-06 | C18 (TURN-PATH-04) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C8 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C9 (TURN-SIG-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C15 (TURN-PATH-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C15 (TURN-PATH-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C9 (TURN-SIG-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-05 | C19 (TURN-PATH-05) | ADVICE | INSTRUCTION |
| TURN-LT-07 | C20 (TURN-PATH-06) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C32 (TURN-LIGHT-01) | it is safe to do so | (none) |
| TURN-SIG-07 | C33 (TURN-LIGHT-02) | carefully | cautiously |
| TURN-SIG-08 | C33 (TURN-LIGHT-02) | safely | cautiously |
| TURN-SIG-09 | C33 (TURN-LIGHT-02) | use caution | cautiously |
| TURN-PROC-03 | C3 (TURN-PREP-03) | proper lane | safely; as soon as possible; earlier in faster traffic |
| TURN-PROC-04 | C3 (TURN-PREP-03) | proper lane; sooner | safely; as soon as possible; earlier in faster traffic |
| TURN-PROC-05 | C4 (TURN-PREP-04) | proper lane | (none) |
| TURN-PROC-06 | C15 (TURN-PATH-01), C18 (TURN-PATH-04) | well in advance | as closely as practicable; as closely as practicable |
| TURN-RT-01 | C9 (TURN-SIG-02), C15 (TURN-PATH-01) | well ahead; when it is safe | as closely as practicable |
| TURN-RT-03 | C15 (TURN-PATH-01) | as close as possible; swinging wide | as closely as practicable |
| TURN-LT-01 | C9 (TURN-SIG-02), C19 (TURN-PATH-05) | well ahead; when it is safe; center lane | just to the right |
| TURN-LT-05 | C19 (TURN-PATH-05) | interfere the least | just to the right |
| TURN-LT-08 | C21 (TURN-PATH-07) | interfere the least | (none) |
| TURN-USER-07 | C62 (TURN-USER-05) | a possibility | (none) |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C43 (TURN-YLD-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C34 (TURN-LIGHT-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIGN-12 | C46 (TURN-YLD-04) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C43 (TURN-YLD-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| YIELD | YIELD |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| IMPROVED SHOULDER | (no gold equivalent) |
| U-TURN | U-TURN |
| IMMEDIATE HAZARD | (no gold equivalent) |
