# Field agreement: mto_turning_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 49 of 98 (36 covered, 13 partial), 54 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 88.9% |
| | same strength (MUST > SHOULD > MAY) | 92.6% |
| | stronger · weaker · not a valid modal | 1 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 5 |
| force | exact | 61.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 94.4% |
| evidence | block precision · recall · Jaccard | 88.6% · 54.9% · 51.8% |
| | section precision · recall · Jaccard | 95.6% · 81.3% · 80.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 78.6% |
| penalty | gold penalties kept | 0 of 8 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 15 (33.3%) |
| | extracted terms with no gold equivalent | 3 of 8 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-06 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD NOT | weaker |
| TURN-RT-10 | partial (action) | C10 (TURN-RIGHT-05) | MUST | MAY | weaker |
| TURN-LT-06 | partial (strength) | C15 (TURN-LEFT-04) | SHOULD | MUST | stronger |
| TURN-LT-16 | partial (action) | C24 (TURN-LEFT-13) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C22 (TURN-LEFT-11) | MUST NOT | MUST | same |
| TURN-SIG-06 | covered | C49 (TURN-LGT-04) | MUST | MUST NOT | same |
| TURN-SIG-12 | partial (strength) | C49 (TURN-LGT-04) | MUST | MUST NOT | same |
| TURN-RBT-01 | covered | C25 (TURN-RND-01) | MUST NOT | MUST | same |
| TURN-UT-04 | covered | C35 (TURN-U3P-01) | MUST NOT | MUST | same |

## Force differences (21)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-05 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-06 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |
| TURN-GEN-24 | C45 (TURN-INT-07) | ADVICE | INSTRUCTION |
| TURN-RT-02 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C7 (TURN-RIGHT-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-04 | C8 (TURN-RIGHT-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-04 | C42 (TURN-INT-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-05 | C9 (TURN-RIGHT-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-08 | C44 (TURN-INT-06) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C10 (TURN-RIGHT-05) | INSTRUCTION | PERMISSION |
| TURN-RT-10 | C11 (TURN-RIGHT-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C13 (TURN-LEFT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C15 (TURN-LEFT-04) | ADVICE | REQUIREMENT |
| TURN-LT-07 | C16 (TURN-LEFT-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C24 (TURN-LEFT-13) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C21 (TURN-LEFT-10) | INSTRUCTION | REQUIREMENT |
| TURN-RBT-01 | C26 (TURN-RND-02) | INSTRUCTION | REQUIREMENT |
| TURN-RBT-03 | C33 (TURN-RND-09) | INSTRUCTION | REQUIREMENT |
| TURN-RBT-04 | C34 (TURN-RND-10) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C38 (TURN-U3P-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-02 | C40 (TURN-INT-02), C41 (TURN-INT-03) | 19.3, 22.116, 22.96 | 7.20 | 0.0% |
| TURN-SIG-04 | C48 (TURN-LGT-03) | 19.21, 19.22 | 19.20 | 100.0% |

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before |
| TURN-RT-02 | C2 (TURN-GEN-02) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-04 | C8 (TURN-RIGHT-03), C42 (TURN-INT-04) | other smaller vehicles | (none) |
| TURN-RT-06 | C41 (TURN-INT-03) | approaching | (none) |
| TURN-RT-08 | C44 (TURN-INT-06) | extra care | safely |
| TURN-LT-02 | C2 (TURN-GEN-02), C13 (TURN-LEFT-02) | the way is clear | (none) |
| TURN-LT-03 | C40 (TURN-INT-02) | approaching | (none) |
| TURN-LT-10 | C17 (TURN-LEFT-06) | when possible | smooth arc |
| TURN-LT-12 | C19 (TURN-LEFT-08) | when possible | (none) |
| TURN-LTL-03 | C22 (TURN-LEFT-11) | carefully | shortly before; the way is clear |
| TURN-SIG-06 | C49 (TURN-LGT-04) | cannot stop safely | (none) |
| TURN-SIG-12 | C49 (TURN-LGT-04) | cannot stop safely; with caution | (none) |

## Gold penalties not kept (8)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-GEN-04 | C39 (TURN-INT-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C6 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C41 (TURN-INT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C12 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C40 (TURN-INT-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C40 (TURN-INT-02), C41 (TURN-INT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-UT-03 | C37 (TURN-U3P-03) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BICYCLE | (no gold equivalent) |
| LEFT-TURN LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
