# Field agreement: mto_turning_no-images_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 86 of 98 (82 covered, 4 partial), 93 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.2% |
| | same polarity (positive vs NOT) | 93.5% |
| | same strength (MUST > SHOULD > MAY) | 96.8% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 0 |
| force | exact | 90.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 94.6% |
| evidence | block precision · recall · Jaccard | 57.4% · 89.6% · 55.1% |
| | section precision · recall · Jaccard | 69.9% · 91.5% · 66.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 69.1% · 54.8% |
| penalty | gold penalties kept | 10 of 10 |
| | penalties added (none in gold) | 9 |
| vocabulary | gold terms mapped | 9 of 15 (60.0%) |
| | extracted terms with no gold equivalent | 3 of 12 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-10 | covered | C47 (TURN-SIG-01) | MUST | MAY | weaker |
| TURN-LT-05 | covered | C33 (TURN-LT-03) | MUST NOT | MUST | same |
| TURN-LT-07 | covered | C35 (TURN-LT-05) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C35 (TURN-LT-05) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C48 (TURN-SIG-02) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C48 (TURN-SIG-02) | MUST | MAY ONLY | weaker |
| TURN-LTL-04 | covered | C37 (TURN-LT-07) | MUST NOT | MUST | same |
| TURN-SIG-02 | covered | C49 (TURN-SIG-03) | MUST | MAY | weaker |
| TURN-SIG-05 | covered | C52 (TURN-SIG-06) | MUST NOT | MUST | same |
| TURN-RBT-01 | covered | C68 (TURN-RND-01) | MUST NOT | MUST | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-08 | C2 (TURN-APP-02) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-25 | C2 (TURN-APP-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C24 (TURN-RT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C47 (TURN-SIG-01) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C31 (TURN-LT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C48 (TURN-SIG-02) | REQUIREMENT | PERMISSION |
| TURN-LTL-05 | C38 (TURN-LT-08) | REQUIREMENT | INSTRUCTION |
| TURN-SIG-02 | C49 (TURN-SIG-03) | REQUIREMENT | PERMISSION |
| TURN-UT-04 | C75 (TURN-UT-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C1 (TURN-APP-01) | the way is clear; safely | enough space |
| TURN-GEN-02 | C2 (TURN-APP-02) | the correct signal | well before |
| TURN-GEN-07 | C1 (TURN-APP-01) | if necessary | enough space |
| TURN-GEN-13 | C15 (TURN-WAIT-04) | enough space | (none) |
| TURN-GEN-15 | C17 (TURN-WAIT-06) | the way to be clear | (none) |
| TURN-GEN-16 | C17 (TURN-WAIT-06) | the way is clear; just before | (none) |
| TURN-GEN-17 | C19 (TURN-WAIT-08) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-GEN-20 | C44 (TURN-MOVE-05) | slow enough to keep full control; steady speed; without slowing down other traffic | safe to start; gradually |
| TURN-RT-04 | C25 (TURN-RT-02) | other smaller vehicles | (none) |
| TURN-RT-07 | C45 (TURN-MOVE-06), C24 (TURN-RT-01) | it is safe; cannot be used for other reasons | the way is clear; close to the right side; as far right as possible |
| TURN-RT-08 | C26 (TURN-RT-03) | extra care | safe |
| TURN-RT-11 | C28 (TURN-RT-05) | there is a risk of being pushed into PEDESTRIANS | (none) |
| TURN-RT-14 | C30 (TURN-RT-07), C45 (TURN-MOVE-06) | cannot be used for other reasons | (none) |
| TURN-SIG-06 | C52 (TURN-SIG-06) | cannot stop safely | safe to do so; with caution |
| TURN-SIG-12 | C52 (TURN-SIG-06) | cannot stop safely | safe to do so; with caution |
| TURN-UT-01 | C72 (TURN-UT-01) | not possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | BLIND SPOT |
| STOP POSITION | (no gold equivalent) |
| BIKE LANE | BIKE LANE |
| BIKE BOX | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| PROTECTED LEFT SIGNAL | FULLY PROTECTED LEFT TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| U-TURN | U-TURN |
