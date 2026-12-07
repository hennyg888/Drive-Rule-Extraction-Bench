# Field agreement: mto_turning_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 15 of 98 (13 covered, 2 partial), 16 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.8% |
| | same polarity (positive vs NOT) | 93.8% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 87.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 93.3% · 54.6% · 54.6% |
| | section precision · recall · Jaccard | 93.3% · 64.4% · 64.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 31.2% · 100.0% |
| penalty | gold penalties kept | 0 of 6 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 15 (6.7%) |
| | extracted terms with no gold equivalent | 0 of 1 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-UT-04 | covered | C14 (TURN-U-02) | MUST NOT | MUST | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-RIGHT-02) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-02 | C7 (TURN-LEFT-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-UT-03 | C13 (TURN-U-01) | 18.20, 18.20-c, 22.136, 22.96 | 9.80 | 0.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-RIGHT-02), C7 (TURN-LEFT-02) | the correct signal | well before; well before |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | close to | (none) |
| TURN-RT-06 | C4 (TURN-RIGHT-04) | approaching | (none) |
| TURN-LT-03 | C8 (TURN-LEFT-03) | approaching | (none) |
| TURN-UT-05 | C15 (TURN-U-03) | near | (none) |
| TURN-UT-08 | C16 (TURN-U-04) | near | (none) |

## Gold penalties not kept (6)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C2 (TURN-RIGHT-02), C7 (TURN-LEFT-02) | Two demerit points for failing to signal. |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C4 (TURN-RIGHT-04) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C6 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C8 (TURN-LEFT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-UT-03 | C13 (TURN-U-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
