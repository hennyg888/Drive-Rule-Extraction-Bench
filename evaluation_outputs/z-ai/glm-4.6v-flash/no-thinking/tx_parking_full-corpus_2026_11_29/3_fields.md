# Field agreement: tx_parking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 28 of 59 (3 covered, 25 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 64.3% |
| | same polarity (positive vs NOT) | 96.4% |
| | same strength (MUST > SHOULD > MAY) | 67.9% |
| | stronger · weaker · not a valid modal | 0 · 9 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 10 |
| force | exact | 39.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 63.7% · 49.2% · 34.6% |
| | section precision · recall · Jaccard | 96.4% · 82.1% · 82.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 5.0% · 8.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 0 of 9 (0.0%) |
| | extracted terms with no gold equivalent | 2 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-01 | partial (strength) | C18 (PARK-NO-PARKING-03) | MUST | SHOULD | weaker |
| PARK-PAR-03 | partial (strength) | C18 (PARK-NO-PARKING-03) | MUST | SHOULD | weaker |
| PARK-PAR-04 | partial (strength) | C18 (PARK-NO-PARKING-03) | MUST | SHOULD | weaker |
| PARK-PAR-07 | partial (strength) | C18 (PARK-NO-PARKING-03) | MUST | SHOULD | weaker |
| PARK-PAR-08 | partial (strength) | C18 (PARK-NO-PARKING-03) | MUST | SHOULD | weaker |
| PARK-HILL-01 | partial (exception) | C17 (PARK-NO-PARKING-02) | MUST | MUST NOT | same |
| PARK-HILL-04 | partial (strength) | C19 (PARK-NO-PARKING-04) | MUST | SHOULD | weaker |
| PARK-LEAVE-01 | partial (strength) | C20 (PARK-NO-PARKING-05) | MUST | SHOULD | weaker |
| PARK-LEAVE-02 | partial (strength) | C20 (PARK-NO-PARKING-05) | MUST | SHOULD | weaker |
| PARK-LEAVE-03 | partial (strength) | C20 (PARK-NO-PARKING-05) | MUST | SHOULD | weaker |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-NO-PARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-NO-PARK-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-NO-PARK-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARK-NO-PARK-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARK-NO-PARK-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARK-NO-PARK-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C8 (PARK-NO-STAND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C9 (PARK-NO-STAND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C10 (PARK-NO-STAND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C11 (PARK-NO-STAND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C12 (PARK-NO-STAND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C14 (PARK-NO-PARK-08) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-06 | C18 (PARK-NO-PARKING-03) | ADVICE | INSTRUCTION |
| PARK-PAR-08 | C18 (PARK-NO-PARKING-03) | REQUIREMENT | INSTRUCTION |
| PARK-LEAVE-01 | C20 (PARK-NO-PARKING-05) | INSTRUCTION | ADVICE |
| PARK-LEAVE-02 | C20 (PARK-NO-PARKING-05) | INSTRUCTION | ADVICE |
| PARK-LEAVE-03 | C20 (PARK-NO-PARKING-05) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-NP-02 | C7 (PARK-NO-PARK-07) | 6.115, 8.23 | 8.11 | 0.0% |
| PARK-PAR-03 | C18 (PARK-NO-PARKING-03) | 8.39, 8.46 | 8.44, 8.45, 8.48, 8.49, 8.51 | 50.0% |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C17 (PARK-NO-PARKING-02) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-NO-PARK-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-NO-PARK-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-NO-PARK-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-NO-PARK-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-NO-PARK-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-NO-PARK-06) | or the like | (none) |
| PARK-PAR-01 | C18 (PARK-NO-PARKING-03) | large enough for the car | make sure not to interfere with oncoming traffic; about six inches from the curb |
| PARK-PAR-03 | C18 (PARK-NO-PARKING-03) | slowly | make sure not to interfere with oncoming traffic; about six inches from the curb |
| PARK-PAR-04 | C18 (PARK-NO-PARKING-03) | slowly | make sure not to interfere with oncoming traffic; about six inches from the curb |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| UNATTENDED VEHICLE | (no gold equivalent) |
| SAFETY ZONE | (no gold equivalent) |
