# Field agreement: tx_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 55 of 60 (51 covered, 4 partial), 58 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 94.8% |
| | same polarity (positive vs NOT) | 96.5% |
| | same strength (MUST > SHOULD > MAY) | 96.5% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 2 |
| force | exact | 93.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 67.1% · 89.8% · 60.9% |
| | section precision · recall · Jaccard | 76.8% · 98.9% · 76.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 73.6% · 70.5% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 5 of 10 (50.0%) |
| | extracted terms with no gold equivalent | 2 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-PROC-01 | covered | C5 (TURN-PREP-05) | MUST | MUST NOT | same |
| TURN-PROC-04 | partial (strength) | C7 (TURN-PREP-07) | SHOULD | MUST | stronger |
| TURN-USER-05 | partial (strength) | C70 (TURN-SPEC-10) | MUST NOT | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-05 | C17 (TURN-ROW-06) | REQUIREMENT | INSTRUCTION |
| TURN-PROC-04 | C7 (TURN-PREP-07) | ADVICE | INSTRUCTION |
| TURN-LT-04 | C17 (TURN-ROW-06) | REQUIREMENT | INSTRUCTION |
| TURN-USER-05 | C70 (TURN-SPEC-10) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-03 | C7 (TURN-PREP-07) | proper lane | as soon as possible; sooner when traffic is moving faster |
| TURN-PROC-04 | C7 (TURN-PREP-07) | proper lane | as soon as possible; sooner when traffic is moving faster |
| TURN-PROC-05 | C8 (TURN-PREP-08) | proper lane | one-half block |
| TURN-IND-02 | C1 (TURN-PREP-01) | in plenty of time | easily see it |
| TURN-RT-03 | C52 (TURN-RGHT-04) | swinging wide | as close as possible |
| TURN-LT-01 | C53 (TURN-LEFT-01) | center lane | well ahead of the turning point; when safe |
| TURN-USER-02 | C55 (TURN-LEFT-03), C68 (TURN-SPEC-08) | carefully | (none) |
| TURN-USER-04 | C70 (TURN-SPEC-10) | slow down; merge with the bicycle traffic | a safe right turn |
| TURN-USER-07 | C66 (TURN-SPEC-06) | a possibility | might make a right turn |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
