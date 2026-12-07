# Field agreement: mto_turning_full-corpus_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 91 of 98 (86 covered, 5 partial), 98 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.8% |
| | same polarity (positive vs NOT) | 93.9% |
| | same strength (MUST > SHOULD > MAY) | 96.9% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 2 |
| force | exact | 88.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 94.9% |
| evidence | block precision · recall · Jaccard | 55.3% · 90.1% · 52.9% |
| | section precision · recall · Jaccard | 67.0% · 92.3% · 64.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 69.2% · 56.4% |
| penalty | gold penalties kept | 11 of 11 |
| | penalties added (none in gold) | 11 |
| vocabulary | gold terms mapped | 9 of 15 (60.0%) |
| | extracted terms with no gold equivalent | 2 of 11 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-04 | covered | C18 (TURN-YIELD-05) | MUST | SHOULD | weaker |
| TURN-RT-10 | partial (strength) | C50 (TURN-LIGHT-02) | MUST | MAY | weaker |
| TURN-LT-05 | covered | C35 (TURN-LEFT-03) | MUST NOT | MUST | same |
| TURN-LT-07 | covered | C37 (TURN-LEFT-05) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C37 (TURN-LEFT-05) | MUST NOT | MUST | same |
| TURN-LT-16 | partial (strength) | C51 (TURN-LIGHT-03) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C44 (TURN-LANE-02) | MUST NOT | MUST | same |
| TURN-SIG-05 | covered | C54 (TURN-LIGHT-06) | MUST NOT | MUST | same |
| TURN-RBT-01 | covered | C65 (TURN-ROUND-01) | MUST NOT | MUST | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-08 | C1 (TURN-PREP-01) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-25 | C1 (TURN-PREP-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C28 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-04 | C18 (TURN-YIELD-05) | INSTRUCTION | ADVICE |
| TURN-RT-07 | C28 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C50 (TURN-LIGHT-02) | INSTRUCTION | PERMISSION |
| TURN-RT-14 | C28 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C33 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C51 (TURN-LIGHT-03) | REQUIREMENT | PERMISSION |
| TURN-USER-01 | C15 (TURN-YIELD-02) | INSTRUCTION | REQUIREMENT |
| TURN-UT-04 | C63 (TURN-UTURN-05) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (17)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C3 (TURN-PREP-03) | enough space; the way is clear; safely | (none) |
| TURN-GEN-02 | C1 (TURN-PREP-01) | the correct signal | well before turning |
| TURN-GEN-07 | C3 (TURN-PREP-03) | if necessary | (none) |
| TURN-GEN-09 | C4 (TURN-PREP-04) | steadily | more slowly |
| TURN-GEN-13 | C11 (TURN-WAIT-04) | enough space | (none) |
| TURN-GEN-15 | C12 (TURN-WAIT-05) | the way to be clear | (none) |
| TURN-GEN-16 | C12 (TURN-WAIT-05) | the way is clear; just before | (none) |
| TURN-GEN-17 | C12 (TURN-WAIT-05) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-GEN-20 | C25 (TURN-MOVE-06), C27 (TURN-MOVE-08) | slow enough to keep full control; gradually; without slowing down other traffic | safe to start; moderately; normal traffic speed |
| TURN-GEN-23 | C27 (TURN-MOVE-08) | smoothly | moderately; normal traffic speed |
| TURN-RT-04 | C29 (TURN-RIGHT-02), C18 (TURN-YIELD-05) | other smaller vehicles | (none) |
| TURN-RT-07 | C28 (TURN-RIGHT-01) | it is safe; cannot be used for other reasons | the way is clear; as far right as possible; close to the right side |
| TURN-RT-08 | C30 (TURN-RIGHT-03) | extra care | safe |
| TURN-RT-11 | C31 (TURN-RIGHT-04) | there is a risk of being pushed into PEDESTRIANS | (none) |
| TURN-RT-14 | C26 (TURN-MOVE-07), C28 (TURN-RIGHT-01) | cannot be used for other reasons | the way is clear; as far right as possible; close to the right side |
| TURN-SIG-06 | C54 (TURN-LIGHT-06) | cannot stop safely | safe to do so; with caution |
| TURN-SIG-12 | C54 (TURN-LIGHT-06) | cannot stop safely | safe to do so; with caution |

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
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| U-TURN | U-TURN |
| STOP POSITION | (no gold equivalent) |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| PROTECTED LEFT SIGNAL | FULLY PROTECTED LEFT TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
