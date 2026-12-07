# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 23 of 85 (16 covered, 7 partial), 27 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.6% |
| | same polarity (positive vs NOT) | 92.6% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 74.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 95.7% · 39.6% · 39.6% |
| | section precision · recall · Jaccard | 95.7% · 73.9% · 73.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 14.3% · 50.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 19 (15.8%) |
| | extracted terms with no gold equivalent | 4 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-07 | partial (exception) | C6 (TURN-RIGHT-06) | MUST | MUST NOT | same |
| TURN-LT-02 | covered | C12 (TURN-LEFT-03) | MUST | MUST NOT | same |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-LT-04 | C13 (TURN-LEFT-04) | REQUIREMENT | INSTRUCTION |
| TURN-UT-07 | C21 (TURN-U-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C22 (TURN-U-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C23 (TURN-U-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C24 (TURN-U-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C25 (TURN-U-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C26 (TURN-U-10) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-RIGHT-01), C10 (TURN-LEFT-01) | 9.28, 9.33, 9.38 | 10.115, 10.93 | 0.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-RT-01 | C2 (TURN-RIGHT-02) | close to | (none) |
| TURN-LT-06 | C14 (TURN-LEFT-05) | too soon | (none) |
| TURN-LT-07 | C15 (TURN-LEFT-06) | safe to start the turn | (none) |
| TURN-SIGNL-01 | C7 (TURN-RIGHT-07) | it is safe | (none) |
| TURN-SIGNL-03 | C16 (TURN-LEFT-07) | it is safe | (none) |
| TURN-UT-03 | C18 (TURN-U-02) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| DESIGNATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| NO TURN ON RED SIGN | (no gold equivalent) |
| RED ARROW | (no gold equivalent) |
