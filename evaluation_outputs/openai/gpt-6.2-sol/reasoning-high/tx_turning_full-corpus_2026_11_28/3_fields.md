# Field agreement: tx_turning_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_turning_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 59 of 60 (57 covered, 2 partial), 64 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.8% |
| | same polarity (positive vs NOT) | 96.9% |
| | same strength (MUST > SHOULD > MAY) | 93.8% |
| | stronger · weaker · not a valid modal | 1 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 1 |
| force | exact | 93.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.9% |
| evidence | block precision · recall · Jaccard | 64.5% · 88.4% · 59.6% |
| | section precision · recall · Jaccard | 75.6% · 98.8% · 75.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 77.6% · 84.0% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 5 of 10 (50.0%) |
| | extracted terms with no gold equivalent | 4 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-05 | covered | C29 (TURN-CTRL-13) | MUST | MAY | weaker |
| TURN-SIG-10 | covered | C38 (TURN-CTRL-22) | MUST NOT | MAY ONLY | weaker |
| TURN-PROC-04 | covered | C65 (TURN-PROC-03) | SHOULD | MUST | stronger |
| TURN-USER-05 | partial (strength) | C103 (TURN-USER-08) | MUST NOT | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-05 | C29 (TURN-CTRL-13) | REQUIREMENT | PERMISSION |
| TURN-SIG-10 | C38 (TURN-CTRL-22) | REQUIREMENT | PERMISSION |
| TURN-PROC-04 | C65 (TURN-PROC-03) | ADVICE | INSTRUCTION |
| TURN-USER-05 | C103 (TURN-USER-08) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-08 | C35 (TURN-CTRL-19) | safely | it is safe to enter the intersection |
| TURN-SIGN-10 | C41 (TURN-LANE-01), C9 (TURN-YLD-09) | if necessary | (none) |
| TURN-PROC-04 | C65 (TURN-PROC-03) | sooner | proper turn lane; as soon as possible; allowing an earlier move when traffic is moving faster |
| TURN-RT-03 | C73 (TURN-PROC-11) | swinging wide | as close as possible |
| TURN-LT-01 | C75 (TURN-PROC-13), C64 (TURN-PROC-02) | center lane | when safe; well ahead of the turning point; when it is safe |
| TURN-USER-02 | C99 (TURN-USER-04) | carefully | (none) |
| TURN-USER-04 | C103 (TURN-USER-08) | slow down; merge with the bicycle traffic | (none) |
| TURN-COND-01 | C86 (TURN-COND-05) | start slowing down before reaching the turn | take precautions for reduced traction |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | YIELD |
| CROSSWALK | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| CENTER TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
