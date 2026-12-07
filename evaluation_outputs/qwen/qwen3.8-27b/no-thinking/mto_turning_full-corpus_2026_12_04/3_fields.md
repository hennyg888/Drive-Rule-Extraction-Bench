# Field agreement: mto_turning_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 12 of 98 (9 covered, 3 partial), 12 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.7% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 91.7% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 66.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 54.7% · 54.7% |
| | section precision · recall · Jaccard | 100.0% · 56.9% · 56.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 100.0% |
| penalty | gold penalties kept | 0 of 5 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 15 (6.7%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-04 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C5 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-04 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |
| TURN-LT-01 | C8 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | well before; the correct signal | (none) |
| TURN-RT-01 | C5 (TURN-RIGHT-01) | close to | (none) |
| TURN-RT-04 | C4 (TURN-GEN-04) | other smaller vehicles | (none) |
| TURN-RT-06 | C2 (TURN-GEN-02) | approaching | (none) |
| TURN-RT-09 | C7 (TURN-RIGHT-03) | the way is clear | (none) |
| TURN-LT-03 | C3 (TURN-GEN-03) | approaching | (none) |
| TURN-LT-15 | C10 (TURN-LEFT-03) | the way is clear | (none) |

## Gold penalties not kept (5)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-RT-01 | C5 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C2 (TURN-GEN-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C8 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C3 (TURN-GEN-03) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ONE-WAY ROAD | (no gold equivalent) |
