# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 56 of 85 (40 covered, 16 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.1% |
| | same polarity (positive vs NOT) | 83.6% |
| | same strength (MUST > SHOULD > MAY) | 89.5% |
| | stronger · weaker · not a valid modal | 3 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 6 |
| force | exact | 53.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 95.5% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.6% · 26.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 19 (36.8%) |
| | extracted terms with no gold equivalent | 1 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (16)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-06 | covered | C1 (TURN-PREP-01) | MUST | MUST NOT | same |
| TURN-RT-07 | covered | C15 (TURN-RT-02) | MUST | MAY | weaker |
| TURN-RT-07 | covered | C16 (TURN-RT-03) | MUST | MAY | weaker |
| TURN-LT-05 | covered | C1 (TURN-PREP-01) | MUST | MUST NOT | same |
| TURN-LT-09 | partial (strength) | C22 (TURN-LFT-03) | MUST | SHOULD | weaker |
| TURN-CTL-02 | covered | C27 (TURN-MARK-02) | MUST | MUST NOT | same |
| TURN-SIGNL-07 | covered | C6 (TURN-CTRL-01) | MUST NOT | MUST | same |
| TURN-SIGNL-09 | covered | C6 (TURN-CTRL-01) | MAY | MUST | stronger |
| TURN-UT-01 | partial (condition) | C35 (TURN-UT-04) | MUST | MAY | weaker |
| TURN-UT-03 | covered | C34 (TURN-UT-03) | MAY | MUST NOT | stronger |
| TURN-UT-05 | covered | C31 (TURN-MARK-06) | MAY | MUST NOT | stronger |
| TURN-UT-06 | covered | C6 (TURN-CTRL-01) | MUST NOT | MUST | same |
| TURN-YLD-04 | partial (condition) | C45 (TURN-USER-06) | MUST | MUST NOT | same |
| TURN-USER-02 | partial (action) | C46 (TURN-USER-07) | MUST | MUST NOT | same |
| TURN-BIKE-01 | partial (action) | C17 (TURN-RT-04) | MUST NOT | MUST | same |
| TURN-BIKE-03 | partial (action) | C43 (TURN-USER-04) | MUST | MUST NOT | same |

## Force differences (31)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C2 (TURN-PREP-02) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C2 (TURN-PREP-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C14 (TURN-RT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-06 | C1 (TURN-PREP-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C14 (TURN-RT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C15 (TURN-RT-02) | INSTRUCTION | PERMISSION |
| TURN-RT-07 | C16 (TURN-RT-03) | INSTRUCTION | PERMISSION |
| TURN-RT-08 | C14 (TURN-RT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C20 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-05 | C1 (TURN-PREP-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C20 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C22 (TURN-LFT-03) | INSTRUCTION | ADVICE |
| TURN-LT-10 | C20 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C20 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-02 | C27 (TURN-MARK-02) | INSTRUCTION | REQUIREMENT |
| TURN-MARK-02 | C31 (TURN-MARK-06) | INSTRUCTION | REQUIREMENT |
| TURN-SIGNL-09 | C6 (TURN-CTRL-01) | PERMISSION | REQUIREMENT |
| TURN-UT-01 | C35 (TURN-UT-04) | INSTRUCTION | PERMISSION |
| TURN-UT-03 | C34 (TURN-UT-03) | PERMISSION | REQUIREMENT |
| TURN-UT-05 | C31 (TURN-MARK-06) | PERMISSION | REQUIREMENT |
| TURN-UT-08 | C31 (TURN-MARK-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C32 (TURN-UT-01) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C37 (TURN-UT-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C38 (TURN-UT-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C39 (TURN-UT-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C33 (TURN-UT-02) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C23 (TURN-LFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C40 (TURN-USER-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-04 | C45 (TURN-USER-06) | REQUIREMENT | INSTRUCTION |
| TURN-BIKE-02 | C17 (TURN-RT-04) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-03 | C17 (TURN-RT-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-PREP-02) | about 100 feet | may be affected |
| TURN-RT-06 | C5 (TURN-PREP-05), C1 (TURN-PREP-01) | when it is safe | reasonable safety |
| TURN-RT-09 | C15 (TURN-RT-02) | it is safe | (none) |
| TURN-LT-01 | C20 (TURN-LFT-01) | close to | (none) |
| TURN-LT-05 | C5 (TURN-PREP-05), C1 (TURN-PREP-01) | when it is safe | reasonable safety |
| TURN-LT-07 | C25 (TURN-LFT-06) | safe to start the turn | (none) |
| TURN-LT-11 | C21 (TURN-LFT-02) | any lane that is open | (none) |
| TURN-CTL-05 | C28 (TURN-MARK-03) | when it is safe | (none) |
| TURN-UT-03 | C34 (TURN-UT-03) | residential district | (none) |
| TURN-YLD-05 | C42 (TURN-USER-03) | with caution | close enough to constitute an immediate hazard; reasonable safety |
| TURN-USER-01 | C46 (TURN-USER-07) | approaching | (none) |
| TURN-BIKE-02 | C17 (TURN-RT-04), C4 (TURN-PREP-04) | when it is safe | safely |
| TURN-BIKE-03 | C43 (TURN-USER-04), C17 (TURN-RT-04) | in the path toward the turn | immediately in front; safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| U-TURN | U-TURN |
| INTERSECTION | INTERSECTION |
| BIKE LANE | BIKE LANE |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| CROSSWALK | CROSSWALK |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
