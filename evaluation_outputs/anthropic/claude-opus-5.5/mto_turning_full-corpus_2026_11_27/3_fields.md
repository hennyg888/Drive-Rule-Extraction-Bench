# Field agreement: mto_turning_full-corpus_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_turning_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 95 of 98 (84 covered, 11 partial), 99 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.9% |
| | same polarity (positive vs NOT) | 99.0% |
| | same strength (MUST > SHOULD > MAY) | 95.0% |
| | stronger · weaker · not a valid modal | 0 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 2 |
| force | exact | 89.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.0% |
| evidence | block precision · recall · Jaccard | 97.9% · 87.5% · 85.7% |
| | section precision · recall · Jaccard | 98.1% · 91.8% · 90.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 58.7% · 96.0% |
| penalty | gold penalties kept | 8 of 11 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 14 of 15 (93.3%) |
| | extracted terms with no gold equivalent | 0 of 14 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C40 (TURN-RT-09) | MAY | MAY ONLY | same |
| TURN-RT-10 | covered | C40 (TURN-RT-09) | MUST | MAY ONLY | weaker |
| TURN-LT-08 | covered | C52 (TURN-LT-08) | MUST NOT | MUST | same |
| TURN-LT-09 | partial (strength) | C53 (TURN-LT-09) | MUST | SHOULD | weaker |
| TURN-LT-15 | covered | C59 (TURN-LT-15) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C59 (TURN-LT-15) | MUST | MAY ONLY | weaker |
| TURN-SIG-07 | covered | C75 (TURN-SIG-07) | MAY | MAY ONLY | same |
| TURN-SIGN-04 | covered | C84 (TURN-SIGN-05) | MUST | MAY ONLY | weaker |
| TURN-USER-01 | partial (strength) | C87 (TURN-USER-01) | MUST | SHOULD | weaker |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-GEN-02) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-14 | C20 (TURN-GEN-20) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C32 (TURN-RT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C40 (TURN-RT-09) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C45 (TURN-LT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-09 | C53 (TURN-LT-09) | INSTRUCTION | ADVICE |
| TURN-LT-16 | C59 (TURN-LT-15) | REQUIREMENT | PERMISSION |
| TURN-LT-16 | C60 (TURN-LT-16) | REQUIREMENT | INSTRUCTION |
| TURN-LTL-05 | C67 (TURN-LTL-05) | REQUIREMENT | INSTRUCTION |
| TURN-USER-01 | C87 (TURN-USER-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (27)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C1 (TURN-GEN-01) | safely | enough space; the way is clear |
| TURN-GEN-02 | C2 (TURN-GEN-02) | the correct signal | well before |
| TURN-GEN-07 | C13 (TURN-GEN-13) | if necessary | (none) |
| TURN-GEN-11 | C17 (TURN-GEN-17) | the way is not clear | (none) |
| TURN-GEN-15 | C21 (TURN-GEN-21) | the way to be clear | (none) |
| TURN-GEN-16 | C22 (TURN-GEN-22) | just before | the way is clear |
| TURN-GEN-17 | C24 (TURN-GEN-24) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-GEN-19 | C26 (TURN-GEN-26) | it becomes safe to start the turn | (none) |
| TURN-GEN-20 | C27 (TURN-GEN-27) | gradually; steady speed; without slowing down other traffic | slow enough to keep full control |
| TURN-GEN-23 | C30 (TURN-GEN-30) | smoothly; light traffic; normal traffic speed | moderately; more quickly |
| TURN-RT-02 | C33 (TURN-RT-02) | as far to the right of the road as possible | the way is clear |
| TURN-RT-04 | C35 (TURN-RT-04) | other smaller vehicles | (none) |
| TURN-RT-07 | C38 (TURN-RT-07) | it is safe; cannot be used for other reasons | (none) |
| TURN-RT-08 | C39 (TURN-RT-08) | extra care | safely |
| TURN-RT-11 | C42 (TURN-RT-11) | there is a risk of being pushed into PEDESTRIANS | (none) |
| TURN-RT-14 | C38 (TURN-RT-07) | cannot be used for other reasons | (none) |
| TURN-LT-14 | C58 (TURN-LT-14) | normal traffic speed | when it is safe to do so |
| TURN-LTL-03 | C65 (TURN-LTL-03) | carefully | (none) |
| TURN-SIG-11 | C79 (TURN-SIG-11) | with caution | (none) |
| TURN-SIG-12 | C74 (TURN-SIG-06) | with caution | cannot stop safely |
| TURN-UT-01 | C88 (TURN-UT-01) | not possible | (none) |
| TURN-UT-07 | C94 (TURN-UT-07) | quickly and sharply | traffic is clear |
| TURN-UT-09 | C96 (TURN-UT-09) | as far as possible off the travelled part of the road | (none) |
| TURN-UT-10 | C97 (TURN-UT-10) | slowly; smoothly; sharply | the way is clear |
| TURN-UT-12 | C99 (TURN-UT-12) | the way is clear | (none) |
| TURN-TOW-01 | C100 (TURN-TOW-01) | a sharp turn | well ahead of the curb |
| TURN-TOW-02 | C101 (TURN-TOW-02) | slowly | well into the intersection |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-RT-06 | C37 (TURN-RT-06) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-03 | C47 (TURN-LT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C70 (TURN-SIG-02) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| STOP LINE | STOP LINE |
| CROSSWALK | CROSSWALK |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN LIGHT | ADVANCE GREEN LIGHT |
| FULLY PROTECTED LEFT TURN | FULLY PROTECTED LEFT TURN |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| LARGE VEHICLE | LARGE VEHICLE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
