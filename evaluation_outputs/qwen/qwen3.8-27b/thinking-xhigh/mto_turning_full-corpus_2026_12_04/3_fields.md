# Field agreement: mto_turning_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 64 of 98 (58 covered, 6 partial), 69 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.0% |
| | same polarity (positive vs NOT) | 94.2% |
| | same strength (MUST > SHOULD > MAY) | 91.3% |
| | stronger · weaker · not a valid modal | 0 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 1 |
| force | exact | 87.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 95.7% |
| evidence | block precision · recall · Jaccard | 94.8% · 68.6% · 66.6% |
| | section precision · recall · Jaccard | 97.1% · 81.8% · 81.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 63.8% · 76.8% |
| penalty | gold penalties kept | 3 of 11 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 8 of 15 (53.3%) |
| | extracted terms with no gold equivalent | 14 of 22 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-04 | covered | C53 (TURN-YIELD-06) | MUST | SHOULD | weaker |
| TURN-RT-10 | covered | C35 (TURN-RED-01) | MUST | MAY | weaker |
| TURN-LT-07 | covered | C26 (TURN-LEFT-05) | MUST NOT | MUST | same |
| TURN-LT-16 | covered | C36 (TURN-RED-02) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C32 (TURN-LEFT-11) | MUST NOT | MUST | same |
| TURN-LTL-05 | covered | C68 (TURN-SIGN-06) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-04 | covered | C69 (TURN-MARK-01) | MUST | MAY ONLY | weaker |
| TURN-USER-01 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD | weaker |
| TURN-UT-04 | covered | C58 (TURN-UTURN-02) | MUST NOT | MUST | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-03 | C55 (TURN-YIELD-08) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C14 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-04 | C53 (TURN-YIELD-06) | INSTRUCTION | ADVICE |
| TURN-RT-10 | C35 (TURN-RED-01) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C22 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C36 (TURN-RED-02) | REQUIREMENT | PERMISSION |
| TURN-SIGN-04 | C69 (TURN-MARK-01) | REQUIREMENT | PERMISSION |
| TURN-USER-01 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C5 (TURN-GEN-05) | safely | the way is clear; enough space |
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before |
| TURN-RT-04 | C18 (TURN-RIGHT-05), C16 (TURN-RIGHT-03), C53 (TURN-YIELD-06) | other smaller vehicles | (none) |
| TURN-RT-07 | C17 (TURN-RIGHT-04), C21 (TURN-RIGHT-08) | it is safe; cannot be used for other reasons | (none) |
| TURN-RT-11 | C19 (TURN-RIGHT-06) | there is a risk of being pushed into PEDESTRIANS | (none) |
| TURN-RT-12 | C20 (TURN-RIGHT-07) | large intersection | (none) |
| TURN-RT-14 | C21 (TURN-RIGHT-08) | cannot be used for other reasons | (none) |
| TURN-LTL-03 | C32 (TURN-LEFT-11) | carefully | shortly before; the way is clear |
| TURN-SIG-06 | C42 (TURN-LIGHT-06) | cannot stop safely | it can be done safely; caution |
| TURN-SIG-12 | C42 (TURN-LIGHT-06) | cannot stop safely | it can be done safely; caution |
| TURN-UT-05 | C59 (TURN-UTURN-03) | near | (none) |
| TURN-UT-07 | C60 (TURN-UTURN-04) | quickly and sharply | traffic is clear in both directions |
| TURN-UT-08 | C61 (TURN-AROUND-01) | near | (none) |
| TURN-UT-10 | C62 (TURN-AROUND-02) | slowly; smoothly; sharply | the way is clear in both directions |

## Gold penalties not kept (8)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-26 | C54 (TURN-YIELD-07) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C14 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-LT-01 | C22 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-SIG-02 | C38 (TURN-LIGHT-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-01 | C63 (TURN-SIGN-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-02 | C66 (TURN-SIGN-04) | Two demerit points for prohibited turns. |
| TURN-SIGN-03 | C65 (TURN-SIGN-03) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C64 (TURN-SIGN-02) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | (no gold equivalent) |
| UNCONTROLLED INTERSECTION | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ONE-WAY ROAD | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| GREEN LIGHT | (no gold equivalent) |
| RED LIGHT | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| YELLOW ARROW | (no gold equivalent) |
| FLASHING GREEN LIGHT | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| BIKE LANE | BIKE LANE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| TURN SIGNAL | (no gold equivalent) |
| HAND SIGNAL | (no gold equivalent) |
