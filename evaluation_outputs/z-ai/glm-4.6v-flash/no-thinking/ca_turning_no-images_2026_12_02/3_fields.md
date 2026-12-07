# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 26 of 85 (16 covered, 10 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 64.3% |
| | same polarity (positive vs NOT) | 96.4% |
| | same strength (MUST > SHOULD > MAY) | 89.3% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 2 |
| force | exact | 57.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 43.0% · 39.4% · 23.5% |
| | section precision · recall · Jaccard | 96.2% · 69.2% · 69.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 9.1% · 2.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 19 (26.3%) |
| | extracted terms with no gold equivalent | 1 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-11 | covered | C4 (TURN-RIGHT-04) | MAY | MAY ONLY | same |
| TURN-RT-12 | covered | C4 (TURN-RIGHT-04) | MUST | MAY ONLY | weaker |
| TURN-SIGNL-01 | partial (condition) | C2 (TURN-RIGHT-02) | MAY | MAY ONLY | same |
| TURN-SIGNL-03 | partial (condition) | C6 (TURN-LEFT-02) | MAY | MAY ONLY | same |
| TURN-UT-01 | covered | C7 (TURN-U-TURN-01) | MUST | MAY ONLY | weaker |
| TURN-UT-02 | covered | C7 (TURN-U-TURN-01) | MAY | MAY ONLY | same |
| TURN-UT-03 | covered | C7 (TURN-U-TURN-01) | MAY | MAY ONLY | same |
| TURN-UT-04 | covered | C7 (TURN-U-TURN-01) | MAY | MAY ONLY | same |
| TURN-UT-05 | covered | C7 (TURN-U-TURN-01) | MAY | MAY ONLY | same |
| TURN-UT-06 | covered | C7 (TURN-U-TURN-01) | MUST NOT | MAY ONLY | weaker |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C1 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-11 | C4 (TURN-RIGHT-04) | PERMISSION | INSTRUCTION |
| TURN-RT-12 | C4 (TURN-RIGHT-04) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C5 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-SIGNL-01 | C2 (TURN-RIGHT-02) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-02 | C3 (TURN-RIGHT-03) | REQUIREMENT | INSTRUCTION |
| TURN-SIGNL-03 | C6 (TURN-LEFT-02) | PERMISSION | INSTRUCTION |
| TURN-UT-02 | C7 (TURN-U-TURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-03 | C7 (TURN-U-TURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-04 | C7 (TURN-U-TURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-05 | C7 (TURN-U-TURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-06 | C7 (TURN-U-TURN-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-RIGHT-01), C5 (TURN-LEFT-01) | 9.28, 9.33, 9.38 | 10.108, 10.111, 10.85, 10.88 | 0.0% |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-RT-01 | C1 (TURN-RIGHT-01) | close to | about 100 feet; look both ways |
| TURN-RT-06 | C1 (TURN-RIGHT-01) | when it is safe | about 100 feet; look both ways |
| TURN-LT-01 | C5 (TURN-LEFT-01) | close to | about 100 feet; look both ways |
| TURN-LT-05 | C5 (TURN-LEFT-01) | when it is safe | about 100 feet; look both ways |
| TURN-LT-06 | C5 (TURN-LEFT-01) | too soon | about 100 feet; look both ways |
| TURN-LT-07 | C5 (TURN-LEFT-01) | safe to start the turn | about 100 feet; look both ways |
| TURN-LT-08 | C5 (TURN-LEFT-01) | smoothly | about 100 feet; look both ways |
| TURN-SIGNL-01 | C2 (TURN-RIGHT-02) | it is safe | (none) |
| TURN-SIGNL-03 | C6 (TURN-LEFT-02) | it is safe | complete stop; look both ways |
| TURN-UT-03 | C7 (TURN-U-TURN-01) | residential district | no vehicles are approaching; clearly |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| DOUBLE YELLOW LINES | BARRIER |
| DOUBLE SOLID WHITE LINES | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
