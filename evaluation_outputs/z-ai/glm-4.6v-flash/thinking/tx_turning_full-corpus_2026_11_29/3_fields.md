# Field agreement: tx_turning_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 14 of 60 (11 covered, 3 partial), 16 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.2% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 81.2% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 2 |
| force | exact | 75.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 37.1% · 62.5% · 27.3% |
| | section precision · recall · Jaccard | 100.0% · 87.6% · 87.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 2 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-05 | partial (strength) | C2 (TURN-PROC-02) | SHOULD | MUST | stronger |
| TURN-LT-06 | covered | C2 (TURN-PROC-02) | MAY | MUST | stronger |
| TURN-LT-07 | partial (strength) | C4 (TURN-SPEC-01) | SHOULD | MUST | stronger |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-LT-04 | C2 (TURN-PROC-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-05 | C2 (TURN-PROC-02) | ADVICE | INSTRUCTION |
| TURN-LT-06 | C2 (TURN-PROC-02) | PERMISSION | INSTRUCTION |
| TURN-LT-07 | C4 (TURN-SPEC-01) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-07 | C1 (TURN-PROC-01), C2 (TURN-PROC-02) | reasonable turning speed | (none) |
| TURN-RT-01 | C1 (TURN-PROC-01) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C1 (TURN-PROC-01) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C2 (TURN-PROC-02) | well ahead; when it is safe; center lane | (none) |
| TURN-LT-05 | C2 (TURN-PROC-02) | interfere the least | (none) |
| TURN-LT-06 | C2 (TURN-PROC-02) | if necessary | (none) |
| TURN-LT-08 | C5 (TURN-SPEC-02) | interfere the least | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-LT-04 | C2 (TURN-PROC-02) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
