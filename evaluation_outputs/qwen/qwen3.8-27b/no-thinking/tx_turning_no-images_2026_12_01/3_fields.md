# Field agreement: tx_turning_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 21 of 60 (14 covered, 7 partial), 21 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 81.0% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 76.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 98.4% · 68.3% · 67.5% |
| | section precision · recall · Jaccard | 100.0% · 83.0% · 83.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 100.0% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-05 | covered | C12 (TURN-SIG-03) | MUST | MAY | weaker |
| TURN-SIG-06 | covered | C13 (TURN-SIG-04) | MUST | MAY | weaker |
| TURN-SIGN-08 | partial (strength) | C18 (TURN-LANE-01) | MUST NOT | SHOULD NOT | weaker |
| TURN-LT-08 | partial (strength) | C9 (TURN-LFT-04) | MUST | SHOULD | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-05 | C12 (TURN-SIG-03) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C13 (TURN-SIG-04) | REQUIREMENT | PERMISSION |
| TURN-SIGN-08 | C18 (TURN-LANE-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-05 | C7 (TURN-LFT-02) | ADVICE | INSTRUCTION |
| TURN-LT-07 | C8 (TURN-LFT-03) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-07 | C14 (TURN-SIG-05) | carefully | (none) |
| TURN-PROC-03 | C2 (TURN-GEN-02) | proper lane; as soon as possible | (none) |
| TURN-PROC-05 | C2 (TURN-GEN-02) | proper lane | (none) |
| TURN-PROC-10 | C4 (TURN-GEN-04) | proper lane | (none) |
| TURN-RT-03 | C5 (TURN-RGT-01) | as close as possible; swinging wide | (none) |
| TURN-LT-05 | C7 (TURN-LFT-02) | interfere the least | (none) |
| TURN-LT-08 | C9 (TURN-LFT-04) | interfere the least | (none) |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C12 (TURN-SIG-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C13 (TURN-SIG-04) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C6 (TURN-LFT-01) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
