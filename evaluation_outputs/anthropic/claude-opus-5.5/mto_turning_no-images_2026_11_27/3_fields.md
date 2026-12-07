# Field agreement: mto_turning_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_turning_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 84 of 98 (70 covered, 14 partial), 90 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.6% |
| | same polarity (positive vs NOT) | 92.2% |
| | same strength (MUST > SHOULD > MAY) | 95.6% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 12 · 1 |
| force | exact | 88.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.7% |
| evidence | block precision · recall · Jaccard | 97.6% · 84.9% · 83.0% |
| | section precision · recall · Jaccard | 97.6% · 88.5% · 86.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 68.1% · 86.6% |
| penalty | gold penalties kept | 4 of 8 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 11 of 15 (73.3%) |
| | extracted terms with no gold equivalent | 2 of 13 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (13)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C23 (TURN-RT-08) | MAY | MAY ONLY | same |
| TURN-RT-10 | covered | C23 (TURN-RT-08) | MUST | MAY ONLY | weaker |
| TURN-RT-13 | covered | C61 (TURN-USER-03) | MUST | MUST NOT | same |
| TURN-LT-08 | covered | C36 (TURN-LT-08) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C42 (TURN-LT-14) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C42 (TURN-LT-14) | MUST | MAY ONLY | weaker |
| TURN-LT-17 | covered | C62 (TURN-USER-04) | MUST | MUST NOT | same |
| TURN-LTL-04 | covered | C47 (TURN-LTL-04) | MUST NOT | MUST | same |
| TURN-SIG-05 | covered | C53 (TURN-SIG-05) | MUST NOT | MUST | same |
| TURN-SIG-07 | covered | C55 (TURN-SIG-07) | MAY | MAY ONLY | same |
| TURN-SIGN-03 | covered | C23 (TURN-RT-08) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-04 | partial (condition) | C15 (TURN-GEN-15) | MUST | MAY ONLY | weaker |
| TURN-RBT-01 | covered | C69 (TURN-RAB-01) | MUST NOT | MUST | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-GEN-02) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-14 | C83 (TURN-PROC-10) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C16 (TURN-RT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C23 (TURN-RT-08) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C29 (TURN-LT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C42 (TURN-LT-14) | REQUIREMENT | PERMISSION |
| TURN-LT-16 | C43 (TURN-LT-15) | REQUIREMENT | INSTRUCTION |
| TURN-SIGN-03 | C23 (TURN-RT-08) | REQUIREMENT | PERMISSION |
| TURN-SIGN-04 | C15 (TURN-GEN-15) | REQUIREMENT | PERMISSION |
| TURN-UT-04 | C66 (TURN-UT-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (18)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C1 (TURN-GEN-01) | the way is clear; safely | enough space |
| TURN-GEN-02 | C2 (TURN-GEN-02) | the correct signal | well before |
| TURN-GEN-07 | C74 (TURN-PROC-01) | if necessary | (none) |
| TURN-GEN-11 | C80 (TURN-PROC-07) | the way is not clear | (none) |
| TURN-GEN-13 | C82 (TURN-PROC-09) | enough space | (none) |
| TURN-GEN-15 | C84 (TURN-PROC-11) | the way to be clear | (none) |
| TURN-GEN-16 | C84 (TURN-PROC-11) | the way is clear; just before | (none) |
| TURN-GEN-17 | C86 (TURN-PROC-13) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-GEN-19 | C89 (TURN-PROC-16) | it becomes safe to start the turn | (none) |
| TURN-GEN-20 | C90 (TURN-PROC-17) | gradually; steady speed; without slowing down other traffic | slow enough to keep full control |
| TURN-GEN-23 | C94 (TURN-PROC-21) | smoothly; light traffic; normal traffic speed | moderately; more quickly |
| TURN-RT-04 | C19 (TURN-RT-04) | other smaller vehicles | (none) |
| TURN-RT-07 | C21 (TURN-RT-06) | cannot be used for other reasons | it is safe |
| TURN-RT-14 | C28 (TURN-RT-13) | cannot be used for other reasons | (none) |
| TURN-LT-14 | C41 (TURN-LT-13) | normal traffic speed | when it is safe to do so |
| TURN-LTL-03 | C46 (TURN-LTL-03) | carefully | (none) |
| TURN-UT-07 | C68 (TURN-UT-06) | quickly and sharply | traffic is clear |
| TURN-TOW-02 | C73 (TURN-TRL-03) | slowly | well into |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-RT-06 | C22 (TURN-RT-07) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-03 | C31 (TURN-LT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C50 (TURN-SIG-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-03 | C23 (TURN-RT-08) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| LEFT-TURN LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN LIGHT | ADVANCE GREEN LIGHT |
| FULLY PROTECTED LEFT-TURN INTERSECTION | FULLY PROTECTED LEFT TURN |
| U-TURN | U-TURN |
| BIKE LANE | BIKE LANE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| LARGE VEHICLE | LARGE VEHICLE |
| ROUNDABOUT | (no gold equivalent) |
