# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 71 of 85 (59 covered, 12 partial), 84 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.4% |
| | same polarity (positive vs NOT) | 91.7% |
| | same strength (MUST > SHOULD > MAY) | 84.5% |
| | stronger · weaker · not a valid modal | 4 · 9 · 0 |
| | differing pairs that stage 2 judged covered · partial | 13 · 6 |
| force | exact | 57.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.4% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 31.8% · 20.1% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 9 of 19 (47.4%) |
| | extracted terms with no gold equivalent | 4 of 13 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (19)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-03 | partial (strength) | C6 (TURN-PREP-06) | SHOULD | MUST | stronger |
| TURN-RT-05 | covered | C45 (TURN-SIG-09) | MUST | MAY | weaker |
| TURN-RT-08 | covered | C15 (TURN-RGT-06) | MUST | MAY | weaker |
| TURN-RT-12 | covered | C45 (TURN-SIG-09) | MUST | MAY | weaker |
| TURN-LT-06 | partial (strength) | C22 (TURN-LFT-05) | MUST | SHOULD | weaker |
| TURN-LT-09 | partial (strength) | C22 (TURN-LFT-05) | MUST | SHOULD | weaker |
| TURN-LT-12 | partial (strength) | C22 (TURN-LFT-05) | MUST | SHOULD | weaker |
| TURN-CTL-02 | covered | C26 (TURN-LANE-02) | MUST | MUST NOT | same |
| TURN-SIGNL-03 | covered | C39 (TURN-SIG-03) | MAY | MAY ONLY | same |
| TURN-SIGNL-07 | covered | C8 (TURN-PREP-08) | MUST NOT | MUST | same |
| TURN-SIGNL-09 | covered | C8 (TURN-PREP-08) | MAY | MUST | stronger |
| TURN-SIGNL-10 | covered | C41 (TURN-SIG-05) | MUST | MAY | weaker |
| TURN-UT-01 | partial (condition) | C47 (TURN-UTRN-02) | MUST | MAY ONLY | weaker |
| TURN-UT-03 | covered | C49 (TURN-UTRN-04) | MAY | MUST NOT | stronger |
| TURN-UT-04 | partial (condition) | C47 (TURN-UTRN-02) | MAY | MAY ONLY | same |
| TURN-UT-05 | covered | C30 (TURN-LANE-06) | MAY | MUST NOT | stronger |
| TURN-USER-01 | covered | C60 (TURN-USER-02) | MUST NOT | MUST | same |
| TURN-BIKE-01 | covered | C55 (TURN-BIKE-02) | MUST NOT | MAY ONLY | weaker |
| TURN-BIKE-03 | covered | C56 (TURN-BIKE-03) | MUST | MUST NOT | same |

## Force differences (36)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-PREP-02) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-03 | C6 (TURN-PREP-06) | ADVICE | INSTRUCTION |
| TURN-RT-01 | C10 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C33 (TURN-YLD-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-05 | C45 (TURN-SIG-09) | REQUIREMENT | PERMISSION |
| TURN-RT-07 | C10 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-08 | C10 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-08 | C15 (TURN-RGT-06) | INSTRUCTION | PERMISSION |
| TURN-RT-12 | C45 (TURN-SIG-09) | REQUIREMENT | PERMISSION |
| TURN-LT-01 | C18 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C21 (TURN-LFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C22 (TURN-LFT-05) | INSTRUCTION | ADVICE |
| TURN-LT-09 | C18 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C22 (TURN-LFT-05) | INSTRUCTION | ADVICE |
| TURN-LT-10 | C18 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C18 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C22 (TURN-LFT-05) | INSTRUCTION | ADVICE |
| TURN-LT-13 | C18 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-01 | C26 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-02 | C26 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-MARK-02 | C30 (TURN-LANE-06) | INSTRUCTION | REQUIREMENT |
| TURN-SIGNL-09 | C8 (TURN-PREP-08) | PERMISSION | REQUIREMENT |
| TURN-SIGNL-10 | C41 (TURN-SIG-05) | REQUIREMENT | PERMISSION |
| TURN-UT-01 | C47 (TURN-UTRN-02) | INSTRUCTION | PERMISSION |
| TURN-UT-03 | C49 (TURN-UTRN-04) | PERMISSION | REQUIREMENT |
| TURN-UT-05 | C30 (TURN-LANE-06) | PERMISSION | REQUIREMENT |
| TURN-UT-08 | C30 (TURN-LANE-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C50 (TURN-UTRN-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C52 (TURN-UTRN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C51 (TURN-UTRN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C48 (TURN-UTRN-03) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C31 (TURN-YLD-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C33 (TURN-YLD-03) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-01 | C55 (TURN-BIKE-02) | REQUIREMENT | PERMISSION |
| TURN-BIKE-02 | C54 (TURN-BIKE-01) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-03 | C54 (TURN-BIKE-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C3 (TURN-PREP-03), C2 (TURN-PREP-02) | about 100 feet | may be affected |
| TURN-SIG-03 | C6 (TURN-PREP-06) | shortly after; almost through | just beyond |
| TURN-SIG-04 | C7 (TURN-PREP-07) | no longer needed | (none) |
| TURN-RT-09 | C15 (TURN-RGT-06) | it is safe | as close as practicable |
| TURN-LT-06 | C21 (TURN-LFT-04), C22 (TURN-LFT-05) | too soon | (none) |
| TURN-LT-11 | C23 (TURN-LFT-06) | any lane that is open | safe to enter |
| TURN-CTL-05 | C27 (TURN-LANE-03) | when it is safe | (none) |
| TURN-SIGNL-01 | C38 (TURN-SIG-02) | it is safe | close enough to constitute an immediate hazard |
| TURN-SIGNL-03 | C39 (TURN-SIG-03) | it is safe | close enough to constitute an immediate hazard |
| TURN-SIGNL-04 | C44 (TURN-SIG-08) | cannot stop safely | able to do so safely; cautiously |
| TURN-SIGNL-05 | C43 (TURN-SIG-07) | with caution | the turn is safe |
| TURN-UT-03 | C49 (TURN-UTRN-04) | residential district | (none) |
| TURN-YLD-05 | C36 (TURN-YLD-06) | with caution | close enough to constitute an immediate hazard; reasonably safe to enter |
| TURN-USER-01 | C60 (TURN-USER-02) | approaching | (none) |
| TURN-BIKE-02 | C54 (TURN-BIKE-01) | when it is safe | safely |
| TURN-BIKE-03 | C56 (TURN-BIKE-03), C54 (TURN-BIKE-01) | in the path toward the turn | safely |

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
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| DIVIDED HIGHWAY | (no gold equivalent) |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
