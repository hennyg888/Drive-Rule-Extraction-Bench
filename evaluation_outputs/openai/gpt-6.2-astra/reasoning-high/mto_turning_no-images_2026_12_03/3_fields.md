# Field agreement: mto_turning_no-images_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 90 of 98 (86 covered, 4 partial), 99 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.9% |
| | same polarity (positive vs NOT) | 89.9% |
| | same strength (MUST > SHOULD > MAY) | 96.0% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 12 · 1 |
| force | exact | 88.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 95.0% |
| evidence | block precision · recall · Jaccard | 58.2% · 91.8% · 56.4% |
| | section precision · recall · Jaccard | 72.5% · 92.6% · 69.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 82.3% · 63.3% |
| penalty | gold penalties kept | 10 of 10 |
| | penalties added (none in gold) | 15 |
| vocabulary | gold terms mapped | 10 of 15 (66.7%) |
| | extracted terms with no gold equivalent | 1 of 11 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (13)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-10 | covered | C50 (TURN-CTRL-02) | MUST | MAY | weaker |
| TURN-LT-05 | covered | C40 (TURN-WAIT-03) | MUST NOT | MUST | same |
| TURN-LT-07 | covered | C30 (TURN-LT-05) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C30 (TURN-LT-05) | MUST NOT | MUST | same |
| TURN-LT-16 | covered | C51 (TURN-CTRL-03) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C36 (TURN-LT-11) | MUST NOT | MUST | same |
| TURN-SIG-05 | covered | C59 (TURN-CTRL-11) | MUST NOT | MUST | same |
| TURN-SIGN-01 | covered | C52 (TURN-CTRL-04) | MUST NOT | MUST | same |
| TURN-SIGN-03 | covered | C52 (TURN-CTRL-04) | MUST NOT | MUST | same |
| TURN-SIGN-03 | covered | C50 (TURN-CTRL-02) | MUST NOT | MAY | weaker |
| TURN-SIGN-04 | partial (condition) | C65 (TURN-CTRL-17) | MUST | MAY ONLY | weaker |
| TURN-RBT-01 | covered | C78 (TURN-RND-01) | MUST NOT | MUST | same |
| TURN-UT-03 | covered | C52 (TURN-CTRL-04) | MUST NOT | MUST | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-08 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-25 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C23 (TURN-RT-03) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C50 (TURN-CTRL-02) | INSTRUCTION | PERMISSION |
| TURN-RT-10 | C55 (TURN-CTRL-07) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C27 (TURN-LT-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C51 (TURN-CTRL-03) | REQUIREMENT | PERMISSION |
| TURN-LTL-05 | C37 (TURN-LT-12) | REQUIREMENT | INSTRUCTION |
| TURN-SIGN-03 | C50 (TURN-CTRL-02) | REQUIREMENT | PERMISSION |
| TURN-SIGN-04 | C65 (TURN-CTRL-17) | REQUIREMENT | PERMISSION |
| TURN-UT-04 | C88 (TURN-UT-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C7 (TURN-APP-03) | safely | the way is clear; enough space |
| TURN-GEN-02 | C1 (TURN-SIG-01) | the correct signal | well before |
| TURN-GEN-07 | C10 (TURN-APP-06) | if necessary | (none) |
| TURN-GEN-16 | C46 (TURN-WAIT-09), C6 (TURN-APP-02) | just before | the way to be clear |
| TURN-GEN-17 | C48 (TURN-WAIT-11) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-GEN-20 | C73 (TURN-EXEC-08) | steady speed; without slowing down other traffic | slow enough to keep full control; gradually |
| TURN-RT-04 | C21 (TURN-RT-01) | other smaller vehicles | (none) |
| TURN-RT-07 | C23 (TURN-RT-03) | it is safe; cannot be used for other reasons | the way is clear; close to the right side |
| TURN-RT-08 | C22 (TURN-RT-02) | safely | extra care; safe to do so |
| TURN-RT-14 | C23 (TURN-RT-03), C74 (TURN-EXEC-09) | cannot be used for other reasons | the way is clear; close to the right side |
| TURN-UT-01 | C85 (TURN-UT-01) | not possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | BLIND SPOT |
| BIKE LANE | BIKE LANE |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| U-TURN | U-TURN |
