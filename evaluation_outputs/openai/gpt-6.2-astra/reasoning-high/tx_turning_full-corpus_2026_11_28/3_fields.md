# Field agreement: tx_turning_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 60 of 60 (55 covered, 5 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.0% |
| | same polarity (positive vs NOT) | 97.0% |
| | same strength (MUST > SHOULD > MAY) | 92.5% |
| | stronger · weaker · not a valid modal | 3 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 1 |
| force | exact | 91.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 62.2% · 88.7% · 55.1% |
| | section precision · recall · Jaccard | 72.8% · 99.2% · 72.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 81.4% · 87.3% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 10 (70.0%) |
| | extracted terms with no gold equivalent | 2 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-06 | covered | C28 (TURN-LIGHT-05) | MUST | MAY | weaker |
| TURN-SIG-10 | partial (strength) | C35 (TURN-LIGHT-12) | MUST NOT | MAY | weaker |
| TURN-PROC-04 | covered | C5 (TURN-PREP-05) | SHOULD | MUST | stronger |
| TURN-USER-04 | covered | C67 (TURN-USER-05) | SHOULD | MUST | stronger |
| TURN-USER-05 | covered | C67 (TURN-USER-05) | MUST NOT | MUST | same |
| TURN-COND-01 | covered | C80 (TURN-COND-07) | SHOULD | MUST | stronger |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-06 | C28 (TURN-LIGHT-05) | REQUIREMENT | PERMISSION |
| TURN-SIG-10 | C35 (TURN-LIGHT-12) | REQUIREMENT | PERMISSION |
| TURN-PROC-04 | C5 (TURN-PREP-05) | ADVICE | INSTRUCTION |
| TURN-USER-04 | C67 (TURN-USER-05) | ADVICE | INSTRUCTION |
| TURN-USER-06 | C69 (TURN-USER-07) | INSTRUCTION | REQUIREMENT |
| TURN-COND-01 | C80 (TURN-COND-07) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C29 (TURN-LIGHT-06) | it is safe to do so | safe to make the turn |
| TURN-SIGN-10 | C36 (TURN-LANE-01), C21 (TURN-ROW-03) | if necessary | (none) |
| TURN-PROC-04 | C5 (TURN-PREP-05) | sooner | proper lane; as soon as possible |
| TURN-RT-03 | C50 (TURN-RIGHT-04) | swinging wide | as close as possible |
| TURN-LT-01 | C52 (TURN-LEFT-01) | center lane | well ahead; when it is safe |
| TURN-USER-02 | C65 (TURN-USER-03) | carefully | (none) |
| TURN-USER-04 | C67 (TURN-USER-05), C68 (TURN-USER-06) | merge with the bicycle traffic | slow down |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| RIGHT OF WAY | RIGHT-OF-WAY |
| BLIND SPOT | (no gold equivalent) |
| PROTECTED LEFT TURN | PROTECTED LEFT TURN |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
