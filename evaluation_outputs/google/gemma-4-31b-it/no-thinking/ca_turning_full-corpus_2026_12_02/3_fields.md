# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 25 of 85 (17 covered, 8 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 69.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 98.0% · 45.6% · 45.6% |
| | section precision · recall · Jaccard | 100.0% · 85.3% · 85.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 19 (21.1%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-LT-04 | C13 (TURN-LEFT-04) | REQUIREMENT | INSTRUCTION |
| TURN-UT-07 | C23 (TURN-UTURN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C24 (TURN-UTURN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C25 (TURN-UTURN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C26 (TURN-UTURN-10) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C27 (TURN-UTURN-11) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C28 (TURN-UTURN-12) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-04 | C29 (TURN-BICYCLIST-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C3 (TURN-RIGHT-03), C12 (TURN-LEFT-03) | about 100 feet | (none) |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | close to | (none) |
| TURN-LT-01 | C10 (TURN-LEFT-01) | close to | (none) |
| TURN-LT-06 | C14 (TURN-LEFT-05) | too soon | (none) |
| TURN-LT-07 | C15 (TURN-LEFT-06) | safe to start the turn | (none) |
| TURN-SIGNL-01 | C6 (TURN-RIGHT-06) | it is safe | (none) |
| TURN-SIGNL-03 | C16 (TURN-LEFT-07) | it is safe | (none) |
| TURN-UT-03 | C19 (TURN-UTURN-03) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| BICYCLIST | BICYCLIST |
| LIMIT LINE | LIMIT LINE |
| DRIVER | DRIVER |
| U-TURN | U-TURN |
