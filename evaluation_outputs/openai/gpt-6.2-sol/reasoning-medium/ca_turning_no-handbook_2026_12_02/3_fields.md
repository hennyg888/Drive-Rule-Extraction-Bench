# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 56 of 85 (42 covered, 14 partial), 68 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.3% |
| | same polarity (positive vs NOT) | 91.2% |
| | same strength (MUST > SHOULD > MAY) | 91.2% |
| | stronger · weaker · not a valid modal | 2 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 2 |
| force | exact | 55.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.1% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 34.4% · 19.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 10 of 19 (52.6%) |
| | extracted terms with no gold equivalent | 1 of 11 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-05 | covered | C19 (TURN-RGHT-08) | MUST | MAY | weaker |
| TURN-RT-12 | covered | C19 (TURN-RGHT-08) | MUST | MAY | weaker |
| TURN-LT-07 | partial (strength) | C25 (TURN-LEFT-06) | MUST | SHOULD | weaker |
| TURN-LT-09 | partial (strength) | C23 (TURN-LEFT-04) | MUST | SHOULD | weaker |
| TURN-CTL-02 | covered | C28 (TURN-MARK-03) | MUST | MUST NOT | same |
| TURN-SIGNL-02 | covered | C36 (TURN-LGHT-05) | MUST NOT | MUST | same |
| TURN-SIGNL-07 | covered | C2 (TURN-GEN-02) | MUST NOT | MUST | same |
| TURN-UT-03 | covered | C64 (TURN-UTRN-05) | MAY | MUST NOT | stronger |
| TURN-UT-05 | covered | C30 (TURN-MARK-05) | MAY | MUST NOT | stronger |
| TURN-UT-06 | covered | C2 (TURN-GEN-02) | MUST NOT | MUST | same |

## Force differences (30)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C4 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C4 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C12 (TURN-RGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-05 | C19 (TURN-RGHT-08) | REQUIREMENT | PERMISSION |
| TURN-RT-07 | C13 (TURN-RGHT-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-08 | C12 (TURN-RGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-12 | C19 (TURN-RGHT-08) | REQUIREMENT | PERMISSION |
| TURN-LT-01 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-07 | C25 (TURN-LEFT-06) | INSTRUCTION | ADVICE |
| TURN-LT-09 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C23 (TURN-LEFT-04) | INSTRUCTION | ADVICE |
| TURN-LT-10 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C20 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-01 | C27 (TURN-MARK-02) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-02 | C28 (TURN-MARK-03) | INSTRUCTION | REQUIREMENT |
| TURN-MARK-02 | C30 (TURN-MARK-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-01 | C60 (TURN-UTRN-01) | INSTRUCTION | REQUIREMENT |
| TURN-UT-01 | C63 (TURN-UTRN-04) | INSTRUCTION | REQUIREMENT |
| TURN-UT-03 | C64 (TURN-UTRN-05) | PERMISSION | REQUIREMENT |
| TURN-UT-05 | C30 (TURN-MARK-05) | PERMISSION | REQUIREMENT |
| TURN-UT-08 | C30 (TURN-MARK-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C65 (TURN-UTRN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C68 (TURN-UTRN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C66 (TURN-UTRN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C67 (TURN-UTRN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C62 (TURN-UTRN-03) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C43 (TURN-YLD-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C52 (TURN-USER-01) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-02 | C56 (TURN-USER-05) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-03 | C56 (TURN-USER-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C4 (TURN-SIG-01) | about 100 feet | may be affected |
| TURN-SIG-03 | C6 (TURN-SIG-03) | almost through | just after |
| TURN-SIG-04 | C7 (TURN-SIG-04) | no longer needed | (none) |
| TURN-RT-09 | C14 (TURN-RGHT-03) | it is safe | (none) |
| TURN-SIGNL-01 | C33 (TURN-LGHT-02) | it is safe | closely enough to constitute an immediate hazard |
| TURN-SIGNL-03 | C34 (TURN-LGHT-03) | it is safe | closely enough to constitute an immediate hazard |
| TURN-SIGNL-05 | C39 (TURN-LGHT-08) | with caution | (none) |
| TURN-UT-03 | C64 (TURN-UTRN-05) | residential district | (none) |
| TURN-YLD-05 | C47 (TURN-YLD-05) | with caution | closely enough to constitute an immediate hazard; reasonable safety |
| TURN-BIKE-02 | C56 (TURN-USER-05) | when it is safe | (none) |
| TURN-BIKE-03 | C56 (TURN-USER-05) | safely; in the path toward the turn | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| BICYCLE LANE | BIKE LANE |
