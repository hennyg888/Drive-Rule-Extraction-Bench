# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 60 of 85 (44 covered, 16 partial), 72 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.2% |
| | same polarity (positive vs NOT) | 91.7% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 4 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 8 |
| force | exact | 54.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.2% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 33.3% · 21.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 9 of 19 (47.4%) |
| | extracted terms with no gold equivalent | 5 of 14 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (15)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-05 | partial (condition) | C19 (TURN-RGHT-07) | MUST | MAY | weaker |
| TURN-RT-07 | partial (exception) | C15 (TURN-RGHT-03) | MUST | MAY | weaker |
| TURN-LT-06 | partial (strength) | C21 (TURN-LEFT-02) | MUST | MUST NOT | same |
| TURN-LT-06 | partial (strength) | C27 (TURN-LEFT-08) | MUST | MUST NOT | same |
| TURN-LT-06 | partial (strength) | C23 (TURN-LEFT-04) | MUST | SHOULD | weaker |
| TURN-LT-09 | partial (strength) | C23 (TURN-LEFT-04) | MUST | SHOULD | weaker |
| TURN-LT-11 | partial (condition) | C22 (TURN-LEFT-03) | MAY | MUST | stronger |
| TURN-LT-12 | partial (strength) | C23 (TURN-LEFT-04) | MUST | SHOULD | weaker |
| TURN-CTL-02 | covered | C30 (TURN-LANE-03) | MUST | MUST NOT | same |
| TURN-SIGNL-06 | covered | C41 (TURN-CTRL-07) | MAY | MAY ONLY | same |
| TURN-SIGNL-07 | covered | C2 (TURN-GEN-02) | MUST NOT | MUST | same |
| TURN-SIGNL-09 | covered | C2 (TURN-GEN-02) | MAY | MUST | stronger |
| TURN-UT-03 | covered | C65 (TURN-UTRN-05) | MAY | MUST NOT | stronger |
| TURN-UT-04 | covered | C41 (TURN-CTRL-07) | MAY | MAY ONLY | same |
| TURN-UT-05 | covered | C34 (TURN-LANE-07) | MAY | MUST NOT | stronger |

## Force differences (33)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C4 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C5 (TURN-SIG-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C13 (TURN-RGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-05 | C19 (TURN-RGHT-07) | REQUIREMENT | PERMISSION |
| TURN-RT-07 | C13 (TURN-RGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C15 (TURN-RGHT-03) | INSTRUCTION | PERMISSION |
| TURN-RT-08 | C13 (TURN-RGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C21 (TURN-LEFT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C23 (TURN-LEFT-04) | INSTRUCTION | ADVICE |
| TURN-LT-09 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C23 (TURN-LEFT-04) | INSTRUCTION | ADVICE |
| TURN-LT-10 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C22 (TURN-LEFT-03) | PERMISSION | REQUIREMENT |
| TURN-LT-12 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C23 (TURN-LEFT-04) | INSTRUCTION | ADVICE |
| TURN-LT-13 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-01 | C29 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-02 | C30 (TURN-LANE-03) | INSTRUCTION | REQUIREMENT |
| TURN-MARK-02 | C34 (TURN-LANE-07) | INSTRUCTION | REQUIREMENT |
| TURN-SIGNL-09 | C2 (TURN-GEN-02) | PERMISSION | REQUIREMENT |
| TURN-UT-01 | C61 (TURN-UTRN-01) | INSTRUCTION | REQUIREMENT |
| TURN-UT-03 | C65 (TURN-UTRN-05) | PERMISSION | REQUIREMENT |
| TURN-UT-05 | C34 (TURN-LANE-07) | PERMISSION | REQUIREMENT |
| TURN-UT-08 | C34 (TURN-LANE-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C66 (TURN-UTRN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C69 (TURN-UTRN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C67 (TURN-UTRN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C68 (TURN-UTRN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C64 (TURN-UTRN-04) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C47 (TURN-YLD-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C56 (TURN-USER-01) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-02 | C58 (TURN-USER-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C5 (TURN-SIG-02) | about 100 feet | (none) |
| TURN-SIG-04 | C12 (TURN-SIG-09) | no longer needed | (none) |
| TURN-RT-09 | C15 (TURN-RGHT-03) | it is safe | (none) |
| TURN-LT-06 | C21 (TURN-LEFT-02), C27 (TURN-LEFT-08), C23 (TURN-LEFT-04) | too soon | (none) |
| TURN-LT-11 | C22 (TURN-LEFT-03) | any lane that is open | (none) |
| TURN-SIGNL-01 | C36 (TURN-CTRL-02) | it is safe | reasonable safety; closely enough to constitute an immediate hazard |
| TURN-SIGNL-03 | C37 (TURN-CTRL-03) | it is safe | reasonable safety; closely enough to constitute an immediate hazard |
| TURN-SIGNL-05 | C42 (TURN-CTRL-08) | with caution | safe gap |
| TURN-UT-03 | C65 (TURN-UTRN-05) | residential district | (none) |
| TURN-YLD-05 | C54 (TURN-YLD-08) | with caution | closely enough to constitute an immediate hazard; reasonable safety |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| BICYCLE LANE | BIKE LANE |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| DIVIDING SECTION | (no gold equivalent) |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
| TERMINATING HIGHWAY | (no gold equivalent) |
