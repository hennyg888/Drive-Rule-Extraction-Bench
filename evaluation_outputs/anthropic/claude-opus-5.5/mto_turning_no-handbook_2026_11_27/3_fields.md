# Field agreement: mto_turning_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_turning_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 55 of 98 (39 covered, 16 partial), 74 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.1% |
| | same polarity (positive vs NOT) | 94.6% |
| | same strength (MUST > SHOULD > MAY) | 86.5% |
| | stronger · weaker · not a valid modal | 3 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 6 |
| force | exact | 66.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 21.7% · 22.2% |
| penalty | gold penalties kept | 11 of 12 |
| | penalties added (none in gold) | 10 |
| vocabulary | gold terms mapped | 9 of 15 (60.0%) |
| | extracted terms with no gold equivalent | 9 of 18 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-02 | partial (condition) | C10 (TURN-SIG-05) | MUST | SHOULD | weaker |
| TURN-GEN-05 | partial (strength) | C3 (TURN-GEN-03) | MUST | SHOULD | weaker |
| TURN-GEN-08 | partial (strength) | C10 (TURN-SIG-05) | MUST | SHOULD | weaker |
| TURN-GEN-25 | partial (strength) | C10 (TURN-SIG-05) | MUST | SHOULD | weaker |
| TURN-RT-10 | partial (action) | C33 (TURN-SIGL-05) | MUST | MAY | weaker |
| TURN-RT-13 | covered | C48 (TURN-USER-01) | MUST | MUST NOT | same |
| TURN-LT-05 | covered | C21 (TURN-LFT-05) | MUST NOT | MUST | same |
| TURN-LT-16 | covered | C34 (TURN-SIGL-06) | MUST | MAY | weaker |
| TURN-SIG-01 | covered | C29 (TURN-SIGL-01) | MAY | MUST | stronger |
| TURN-SIG-04 | covered | C30 (TURN-SIGL-02) | MAY | MUST | stronger |
| TURN-SIG-05 | covered | C32 (TURN-SIGL-04) | MUST NOT | MUST | same |
| TURN-SIG-08 | partial (strength) | C22 (TURN-LFT-06) | MUST | MAY | weaker |
| TURN-SIG-09 | covered | C30 (TURN-SIGL-02) | MAY | MUST | stronger |
| TURN-RBT-01 | covered | C52 (TURN-RBT-02) | MUST NOT | MUST | same |

## Force differences (25)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C10 (TURN-SIG-05) | REQUIREMENT | ADVICE |
| TURN-GEN-05 | C3 (TURN-GEN-03) | INSTRUCTION | ADVICE |
| TURN-GEN-08 | C10 (TURN-SIG-05) | INSTRUCTION | ADVICE |
| TURN-GEN-25 | C10 (TURN-SIG-05) | INSTRUCTION | ADVICE |
| TURN-GEN-26 | C39 (TURN-YLD-04) | REQUIREMENT | INSTRUCTION |
| TURN-RT-02 | C12 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-06 | C37 (TURN-YLD-02) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C33 (TURN-SIGL-05) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C20 (TURN-LFT-04) | REQUIREMENT | INSTRUCTION |
| TURN-LT-02 | C17 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-03 | C37 (TURN-YLD-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-10 | C17 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C17 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C18 (TURN-LFT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C18 (TURN-LFT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C34 (TURN-SIGL-06) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C25 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-05 | C27 (TURN-LANE-03) | REQUIREMENT | INSTRUCTION |
| TURN-SIG-01 | C29 (TURN-SIGL-01) | PERMISSION | REQUIREMENT |
| TURN-SIG-04 | C30 (TURN-SIGL-02) | PERMISSION | REQUIREMENT |
| TURN-SIG-05 | C32 (TURN-SIGL-04) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-06 | C32 (TURN-SIGL-04) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-08 | C22 (TURN-LFT-06) | INSTRUCTION | PERMISSION |
| TURN-SIG-09 | C30 (TURN-SIGL-02) | PERMISSION | REQUIREMENT |
| TURN-UT-04 | C45 (TURN-UTRN-06) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (19)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C4 (TURN-GEN-04) | enough space; the way is clear; safely | (none) |
| TURN-GEN-02 | C6 (TURN-SIG-01), C10 (TURN-SIG-05) | the correct signal | may be affected; well before the turn; so early |
| TURN-GEN-03 | C1 (TURN-GEN-01) | the way is clear | can be made in safety |
| TURN-GEN-16 | C4 (TURN-GEN-04) | the way is clear; just before | (none) |
| TURN-GEN-17 | C4 (TURN-GEN-04) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-RT-02 | C12 (TURN-RGT-01) | the way is clear; as far to the right of the road as possible | as close as practicable |
| TURN-RT-04 | C15 (TURN-RGT-04) | other smaller vehicles | (none) |
| TURN-RT-06 | C29 (TURN-SIGL-01), C37 (TURN-YLD-02) | approaching | (none) |
| TURN-RT-07 | C13 (TURN-RGT-02) | cannot be used for other reasons | it is safe |
| TURN-RT-08 | C16 (TURN-RGT-05) | safely; extra care | (none) |
| TURN-RT-09 | C33 (TURN-SIGL-05) | the way is clear | (none) |
| TURN-RT-10 | C33 (TURN-SIGL-05) | the way is clear | (none) |
| TURN-RT-13 | C48 (TURN-USER-01) | well back | (none) |
| TURN-LT-02 | C17 (TURN-LFT-01), C4 (TURN-GEN-04) | the way is clear | (none) |
| TURN-LT-03 | C19 (TURN-LFT-03), C29 (TURN-SIGL-01), C37 (TURN-YLD-02) | approaching | so close to it as to constitute an immediate hazard |
| TURN-LT-10 | C17 (TURN-LFT-01), C20 (TURN-LFT-04) | when possible | it is safe |
| TURN-LT-12 | C18 (TURN-LFT-02), C20 (TURN-LFT-04) | when possible | as close as practicable; it is safe |
| TURN-LT-15 | C34 (TURN-SIGL-06) | the way is clear | (none) |
| TURN-LT-16 | C34 (TURN-SIGL-06) | the way is clear | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIGN-03 | C35 (TURN-SIGL-07) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| SCHOOL CROSSING GUARD | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| BICYCLE LANE | BIKE LANE |
| ONE-WAY HIGHWAY | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| LANE DESIGNATION SIGN | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| ROUNDABOUT | (no gold equivalent) |
