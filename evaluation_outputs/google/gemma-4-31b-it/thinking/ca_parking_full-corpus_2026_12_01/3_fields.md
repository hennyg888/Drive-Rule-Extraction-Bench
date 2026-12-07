# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 27 of 64 (20 covered, 7 partial), 29 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 72.4% |
| | same polarity (positive vs NOT) | 93.1% |
| | same strength (MUST > SHOULD > MAY) | 72.4% |
| | stronger · weaker · not a valid modal | 1 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 6 |
| force | exact | 65.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 96.5% |
| | same head term (after vocabulary mapping) | 96.5% |
| | whole actor | 96.5% |
| evidence | block precision · recall · Jaccard | 100.0% · 46.6% · 46.6% |
| | section precision · recall · Jaccard | 100.0% · 96.3% · 96.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 42.9% · 60.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 6 (50.0%) |
| | extracted terms with no gold equivalent | 3 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C2 (PARK-PROC-02) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C8 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C9 (PARK-CURB-02) | MUST | MAY | weaker |
| PARK-CURB-04 | partial (strength) | C11 (PARK-CURB-04) | MUST | SHOULD | weaker |
| PARK-CURB-05 | covered | C13 (PARK-CURB-06) | MUST NOT | MAY | weaker |
| PARK-CURB-06 | partial (condition) | C14 (PARK-CURB-07) | MUST NOT | MAY ONLY | weaker |
| PARK-EMER-05 | partial (strength) | C29 (PARK-SIT-02) | MUST | SHOULD | weaker |
| PARK-EMER-07 | partial (exception) | C30 (PARK-SIT-03) | MUST | SHOULD | weaker |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C2 (PARK-PROC-02) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C8 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C9 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-04 | C11 (PARK-CURB-04) | REQUIREMENT | ADVICE |
| PARK-CURB-05 | C12 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C13 (PARK-CURB-06) | INSTRUCTION | PERMISSION |
| PARK-CURB-06 | C14 (PARK-CURB-07) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C12 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-EMER-05 | C29 (PARK-SIT-02) | INSTRUCTION | ADVICE |
| PARK-EMER-07 | C30 (PARK-SIT-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-CURB-05 | C13 (PARK-CURB-06) | DRIVER | BUS | no (DRIVER vs BUS) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C6 (PARK-PROC-06) | a few inches | (none) |
| PARK-CURB-04 | C11 (PARK-CURB-04) | usually | (none) |
| PARK-PROH-13 | C27 (PARK-PROH-13) | emergency; specifically permitted | (none) |
| PARK-EMER-07 | C28 (PARK-SIT-01), C30 (PARK-SIT-03) | emergency; not enough space; safely stay away | completely off the pavement |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| CURB | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| BUS | (no gold equivalent) |
