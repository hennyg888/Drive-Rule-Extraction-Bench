# Field agreement: mto_turning_no-images_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 91 of 98 (68 covered, 23 partial), 100 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.0% |
| | same polarity (positive vs NOT) | 95.0% |
| | same strength (MUST > SHOULD > MAY) | 96.0% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 11 · 0 |
| force | exact | 89.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 73.0% |
| evidence | block precision · recall · Jaccard | 62.8% · 88.2% · 59.6% |
| | section precision · recall · Jaccard | 79.4% · 89.7% · 73.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 78.2% · 63.9% |
| penalty | gold penalties kept | 11 of 12 |
| | penalties added (none in gold) | 6 |
| vocabulary | gold terms mapped | 9 of 15 (60.0%) |
| | extracted terms with no gold equivalent | 3 of 12 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C30 (TURN-SIG-03) | MAY | MAY ONLY | same |
| TURN-RT-10 | covered | C30 (TURN-SIG-03) | MUST | MAY ONLY | weaker |
| TURN-LT-07 | covered | C54 (TURN-USER-07) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C54 (TURN-USER-07) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C31 (TURN-SIG-04) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C31 (TURN-SIG-04) | MUST | MAY ONLY | weaker |
| TURN-LTL-04 | covered | C26 (TURN-LANE-12) | MUST NOT | MUST | same |
| TURN-SIG-02 | covered | C33 (TURN-SIG-06) | MUST | MAY | weaker |
| TURN-SIG-07 | covered | C40 (TURN-SIG-13) | MAY | MAY ONLY | same |
| TURN-SIGN-03 | covered | C30 (TURN-SIG-03) | MUST NOT | MAY ONLY | weaker |
| TURN-RBT-01 | covered | C56 (TURN-RND-01) | MUST NOT | MUST | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-01 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-14 | C86 (TURN-TEST-11) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-17 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C16 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C16 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C30 (TURN-SIG-03) | INSTRUCTION | PERMISSION |
| TURN-LT-02 | C18 (TURN-LANE-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C31 (TURN-SIG-04) | REQUIREMENT | PERMISSION |
| TURN-SIG-02 | C33 (TURN-SIG-06) | REQUIREMENT | PERMISSION |
| TURN-SIGN-03 | C30 (TURN-SIG-03) | REQUIREMENT | PERMISSION |
| TURN-UT-04 | C72 (TURN-UT-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-USER-01 | C4 (TURN-GEN-04) | 6.22 | 16.41, 7.1 | 0.0% |

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before turning |
| TURN-GEN-07 | C76 (TURN-TEST-01) | if necessary | (none) |
| TURN-GEN-16 | C4 (TURN-GEN-04), C89 (TURN-TEST-14) | just before | the way is clear |
| TURN-GEN-17 | C3 (TURN-GEN-03), C89 (TURN-TEST-14) | another vehicle could overtake the DRIVER while turning | the way is clear; enough space to complete the turn safely; the way is clear |
| TURN-GEN-20 | C93 (TURN-TEST-18) | gradually; steady speed; without slowing down other traffic | safe to start; slow enough to keep full control |
| TURN-RT-04 | C12 (TURN-YLD-03) | other smaller vehicles | (none) |
| TURN-RT-06 | C10 (TURN-YLD-01) | approaching | (none) |
| TURN-RT-07 | C16 (TURN-LANE-02), C94 (TURN-TEST-19) | cannot be used for other reasons | close to the right side of the road; the way is clear; as far right as possible; it is safe |
| TURN-RT-08 | C15 (TURN-LANE-01) | safely | take extra care; it is safe |
| TURN-RT-14 | C94 (TURN-TEST-19) | cannot be used for other reasons | (none) |
| TURN-LT-03 | C11 (TURN-YLD-02) | approaching | (none) |
| TURN-SIG-06 | C39 (TURN-SIG-12) | cannot stop safely | able to do so safely; with caution |
| TURN-SIG-12 | C39 (TURN-SIG-12) | cannot stop safely | able to do so safely; with caution |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-02 | C33 (TURN-SIG-06) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| BIKE LANE | BIKE LANE |
| STOP LINE | STOP LINE |
| CROSSWALK | CROSSWALK |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| SNOWMOBILE OPERATOR | (no gold equivalent) |
