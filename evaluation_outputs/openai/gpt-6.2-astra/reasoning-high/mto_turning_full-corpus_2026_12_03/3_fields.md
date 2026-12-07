# Field agreement: mto_turning_full-corpus_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 91 of 98 (85 covered, 6 partial), 100 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.0% |
| | same polarity (positive vs NOT) | 94.0% |
| | same strength (MUST > SHOULD > MAY) | 96.0% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 12 · 0 |
| force | exact | 92.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.0% |
| evidence | block precision · recall · Jaccard | 57.7% · 92.3% · 55.9% |
| | section precision · recall · Jaccard | 69.2% · 92.7% · 66.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 68.8% · 58.6% |
| penalty | gold penalties kept | 11 of 11 |
| | penalties added (none in gold) | 10 |
| vocabulary | gold terms mapped | 10 of 15 (66.7%) |
| | extracted terms with no gold equivalent | 3 of 13 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-08 | covered | C31 (TURN-RIGHT-02) | MUST | MAY ONLY | weaker |
| TURN-RT-09 | covered | C53 (TURN-CTRL-03) | MAY | MAY ONLY | same |
| TURN-RT-10 | covered | C53 (TURN-CTRL-03) | MUST | MAY ONLY | weaker |
| TURN-LT-05 | covered | C40 (TURN-LEFT-04) | MUST NOT | MUST | same |
| TURN-LT-07 | covered | C42 (TURN-LEFT-06) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C42 (TURN-LEFT-06) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C54 (TURN-CTRL-04) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C54 (TURN-CTRL-04) | MUST | MAY ONLY | weaker |
| TURN-LTL-04 | covered | C49 (TURN-LEFT-13) | MUST NOT | MUST | same |
| TURN-SIG-02 | covered | C61 (TURN-LIGHT-01) | MUST | MAY | weaker |
| TURN-SIG-05 | covered | C66 (TURN-LIGHT-06) | MUST NOT | MUST | same |
| TURN-RBT-01 | covered | C83 (TURN-RND-01) | MUST NOT | MUST | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-08 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-25 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C32 (TURN-RIGHT-03) | REQUIREMENT | INSTRUCTION |
| TURN-RT-08 | C31 (TURN-RIGHT-02) | INSTRUCTION | PERMISSION |
| TURN-RT-10 | C53 (TURN-CTRL-03) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C38 (TURN-LEFT-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C54 (TURN-CTRL-04) | REQUIREMENT | PERMISSION |
| TURN-SIG-02 | C61 (TURN-LIGHT-01) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C7 (TURN-PREP-01) | the way is clear; safely | enough space |
| TURN-GEN-02 | C1 (TURN-SIG-01) | the correct signal | well before |
| TURN-GEN-07 | C8 (TURN-PREP-02) | if necessary | (none) |
| TURN-GEN-15 | C28 (TURN-STOP-06) | the way to be clear | (none) |
| TURN-GEN-16 | C28 (TURN-STOP-06), C14 (TURN-YLD-01) | the way is clear; just before | (none) |
| TURN-GEN-17 | C28 (TURN-STOP-06) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-RT-04 | C30 (TURN-RIGHT-01) | other smaller vehicles | (none) |
| TURN-RT-06 | C19 (TURN-YLD-06) | approaching | (none) |
| TURN-RT-07 | C32 (TURN-RIGHT-03) | it is safe; cannot be used for other reasons | the way is clear; as far right as possible; close to the right side |
| TURN-RT-08 | C31 (TURN-RIGHT-02) | safely; extra care | safe to enter |
| TURN-RT-14 | C36 (TURN-RIGHT-07) | cannot be used for other reasons | (none) |
| TURN-LT-03 | C18 (TURN-YLD-05), C19 (TURN-YLD-06) | approaching | (none) |
| TURN-LT-10 | C43 (TURN-LEFT-07), C76 (TURN-EXEC-04) | when possible | smooth arc; normal traffic speed; safe to do so |
| TURN-LT-12 | C45 (TURN-LEFT-09), C76 (TURN-EXEC-04) | when possible | normal traffic speed; safe to do so |
| TURN-SIG-06 | C66 (TURN-LIGHT-06) | cannot stop safely | safe to do so; with caution |
| TURN-SIG-12 | C66 (TURN-LIGHT-06) | cannot stop safely | safe to do so; with caution |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| YIELD | RIGHT-OF-WAY |
| CROSSWALK | CROSSWALK |
| STOP POSITION | (no gold equivalent) |
| BIKE LANE | BIKE LANE |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| PROTECTED LEFT-TURN SIGNAL | FULLY PROTECTED LEFT TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
