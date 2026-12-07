# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 37 of 85 (23 covered, 14 partial), 42 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.5% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 90.5% |
| | stronger · weaker · not a valid modal | 3 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 0 |
| force | exact | 66.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 95.0% · 47.1% · 46.5% |
| | section precision · recall · Jaccard | 97.3% · 80.2% · 80.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.4% · 66.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 19 (21.1%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-12 | covered | C9 (TURN-RIGHT-09) | MUST | MAY | weaker |
| TURN-LT-11 | covered | C18 (TURN-LEFT-09) | MAY | MUST | stronger |
| TURN-LT-11 | covered | C20 (TURN-LEFT-11) | MAY | MUST | stronger |
| TURN-SIGNL-03 | covered | C13 (TURN-LEFT-04) | MAY | MUST | stronger |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-03 | C34 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-12 | C9 (TURN-RIGHT-09) | REQUIREMENT | PERMISSION |
| TURN-LT-04 | C13 (TURN-LEFT-04) | REQUIREMENT | INSTRUCTION |
| TURN-LT-11 | C18 (TURN-LEFT-09) | PERMISSION | INSTRUCTION |
| TURN-LT-11 | C20 (TURN-LEFT-11) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-03 | C13 (TURN-LEFT-04) | PERMISSION | INSTRUCTION |
| TURN-UT-07 | C27 (TURN-UTURN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C28 (TURN-UTURN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C29 (TURN-UTURN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C30 (TURN-UTURN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C31 (TURN-UTURN-10) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C32 (TURN-UTURN-11) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C33 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-USER-01 | C35 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C3 (TURN-RIGHT-03), C12 (TURN-LEFT-03) | 9.28, 9.33, 9.38 | 10.115, 10.93 | 0.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C3 (TURN-RIGHT-03), C12 (TURN-LEFT-03) | about 100 feet | (none) |
| TURN-LT-06 | C14 (TURN-LEFT-05) | too soon | (none) |
| TURN-LT-11 | C18 (TURN-LEFT-09), C20 (TURN-LEFT-11) | any lane that is open | (none) |
| TURN-SIGNL-01 | C6 (TURN-RIGHT-06) | it is safe | (none) |
| TURN-SIGNL-03 | C16 (TURN-LEFT-07), C13 (TURN-LEFT-04) | it is safe | (none) |
| TURN-UT-03 | C23 (TURN-UTURN-02) | residential district | (none) |
| TURN-USER-01 | C35 (TURN-GEN-03) | approaching | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| BICYCLIST | BICYCLIST |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DRIVER | DRIVER |
| LIMIT LINE | LIMIT LINE |
