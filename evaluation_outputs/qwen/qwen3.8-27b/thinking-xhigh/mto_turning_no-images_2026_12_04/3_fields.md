# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_turning_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 58 of 98 (48 covered, 10 partial), 63 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.5% |
| | same polarity (positive vs NOT) | 90.5% |
| | same strength (MUST > SHOULD > MAY) | 92.1% |
| | stronger · weaker · not a valid modal | 0 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 3 |
| force | exact | 85.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 95.2% |
| evidence | block precision · recall · Jaccard | 91.5% · 82.9% · 77.3% |
| | section precision · recall · Jaccard | 94.7% · 91.1% · 86.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 60.5% · 67.9% |
| penalty | gold penalties kept | 5 of 6 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 6 of 15 (40.0%) |
| | extracted terms with no gold equivalent | 3 of 9 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-25 | covered | C48 (TURN-PROC-01) | MUST | MUST NOT | same |
| TURN-RT-10 | covered | C33 (TURN-RED-01) | MUST | MAY | weaker |
| TURN-LT-16 | covered | C34 (TURN-RED-02) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C45 (TURN-LT-02) | MUST NOT | MUST | same |
| TURN-LTL-04 | covered | C46 (TURN-LT-03) | MUST NOT | MUST | same |
| TURN-SIG-06 | covered | C39 (TURN-SIG-05) | MUST | MUST NOT | same |
| TURN-SIG-08 | partial (strength) | C41 (TURN-SIG-07) | MUST | MAY | weaker |
| TURN-SIG-11 | partial (strength) | C41 (TURN-SIG-07) | MUST | MAY | weaker |
| TURN-SIG-12 | covered | C39 (TURN-SIG-05) | MUST | MUST NOT | same |
| TURN-SIGN-04 | partial (condition) | C11 (TURN-GEN-11) | MUST | MAY ONLY | weaker |
| TURN-RBT-01 | covered | C60 (TURN-RND-01) | MUST NOT | MUST | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-03 | C4 (TURN-GEN-04) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C14 (TURN-RGT-03) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C33 (TURN-RED-01) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C23 (TURN-LFT-03) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C34 (TURN-RED-02) | REQUIREMENT | PERMISSION |
| TURN-SIG-08 | C41 (TURN-SIG-07) | INSTRUCTION | PERMISSION |
| TURN-SIG-11 | C41 (TURN-SIG-07) | INSTRUCTION | PERMISSION |
| TURN-SIGN-04 | C11 (TURN-GEN-11) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before |
| TURN-RT-04 | C12 (TURN-RGT-01), C15 (TURN-RGT-04) | other smaller vehicles | the way is clear; as far to the right of the road as possible |
| TURN-RT-06 | C13 (TURN-RGT-02) | approaching | (none) |
| TURN-RT-07 | C17 (TURN-RGT-06), C20 (TURN-RGT-09) | cannot be used for other reasons | it is safe |
| TURN-RT-11 | C18 (TURN-RGT-07) | there is a risk of being pushed into PEDESTRIANS | (none) |
| TURN-RT-12 | C19 (TURN-RGT-08) | large intersection | (none) |
| TURN-RT-14 | C20 (TURN-RGT-09) | cannot be used for other reasons | (none) |
| TURN-LT-03 | C22 (TURN-LFT-02) | approaching | (none) |
| TURN-LT-14 | C32 (TURN-LFT-12) | normal traffic speed | when it is safe |
| TURN-LTL-03 | C45 (TURN-LT-02) | carefully | the way is clear; shortly before |
| TURN-SIG-11 | C41 (TURN-SIG-07) | with caution | when it is safe |
| TURN-UT-05 | C55 (TURN-UTR-03) | near | (none) |
| TURN-UT-08 | C58 (TURN-TP3-01) | near | (none) |
| TURN-UT-10 | C59 (TURN-TP3-02) | slowly; smoothly; sharply | the way is clear |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-02 | C36 (TURN-SIG-02) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| MOTORCYCLE | (no gold equivalent) |
| LEFT-TURN LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| ROUNDABOUT | (no gold equivalent) |
