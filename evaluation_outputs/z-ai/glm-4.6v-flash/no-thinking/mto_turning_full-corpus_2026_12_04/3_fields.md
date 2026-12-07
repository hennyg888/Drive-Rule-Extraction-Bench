# Field agreement: mto_turning_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 10 of 98 (3 covered, 7 partial), 10 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 20.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 40.0% |
| | stronger · weaker · not a valid modal | 0 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 7 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 30.0% · 30.0% · 30.0% |
| | section precision · recall · Jaccard | 80.0% · 58.3% · 58.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 56.2% · 50.0% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 15 (6.7%) |
| | extracted terms with no gold equivalent | 3 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-03 | partial (strength) | C1 (TURN-RT-01) | MUST | SHOULD | weaker |
| TURN-RT-06 | partial (strength) | C1 (TURN-RT-01) | MUST | SHOULD | weaker |
| TURN-RT-09 | partial (exception) | C2 (TURN-RT-02) | MAY | MAY ONLY | same |
| TURN-RT-10 | partial (action) | C2 (TURN-RT-02) | MUST | MAY ONLY | weaker |
| TURN-LT-03 | partial (strength) | C3 (TURN-LT-01) | MUST | SHOULD | weaker |
| TURN-LT-15 | covered | C4 (TURN-LT-02) | MAY | MAY ONLY | same |
| TURN-LT-16 | partial (action) | C4 (TURN-LT-02) | MUST | MAY ONLY | weaker |
| TURN-UT-07 | partial (strength) | C6 (TURN-U-02) | MUST | SHOULD | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-06 | C1 (TURN-RT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-09 | C2 (TURN-RT-02) | PERMISSION | INSTRUCTION |
| TURN-LT-03 | C3 (TURN-LT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-15 | C4 (TURN-LT-02) | PERMISSION | INSTRUCTION |
| TURN-LT-16 | C4 (TURN-LT-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (7)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-RT-03 | C1 (TURN-RT-01) | 9.10 | 9.9 | 100.0% |
| TURN-RT-06 | C1 (TURN-RT-01) | 19.3, 22.116, 22.96, 7.19, 7.20 | 9.9 | 0.0% |
| TURN-RT-09 | C2 (TURN-RT-02) | 19.11, 9.12, 9.8 | 9.11 | 33.3% |
| TURN-RT-10 | C2 (TURN-RT-02) | 19.11, 9.12 | 9.11 | 50.0% |
| TURN-LT-03 | C3 (TURN-LT-01) | 19.3, 22.116, 22.96, 7.19, 7.20 | 9.15 | 0.0% |
| TURN-LT-15 | C4 (TURN-LT-02) | 19.11, 9.38 | 9.37 | 50.0% |
| TURN-LT-16 | C4 (TURN-LT-02) | 19.11, 9.38 | 9.37 | 50.0% |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-RT-06 | C1 (TURN-RT-01) | approaching | the way is clear |
| TURN-LT-03 | C3 (TURN-LT-01) | approaching | the way is clear |
| TURN-UT-05 | C5 (TURN-U-01) | near | at least 150 metres in both directions |
| TURN-UT-07 | C6 (TURN-U-02) | traffic is clear | quickly and sharply |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-RT-06 | C1 (TURN-RT-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-03 | C3 (TURN-LT-01) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
