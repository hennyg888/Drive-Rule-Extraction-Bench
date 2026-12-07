# Field agreement: tx_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_parking_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · parking · no-images |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 37 of 59 (28 covered, 9 partial), 46 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 69.6% |
| | same polarity (positive vs NOT) | 76.1% |
| | same strength (MUST > SHOULD > MAY) | 76.1% |
| | stronger · weaker · not a valid modal | 2 · 9 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 4 |
| force | exact | 32.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 93.2% · 63.5% · 60.4% |
| | section precision · recall · Jaccard | 97.3% · 89.2% · 86.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 16.7% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 4 of 9 (44.4%) |
| | extracted terms with no gold equivalent | 2 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-01 | partial (strength) | C2 (PARK-GEN-02) | MUST | SHOULD | weaker |
| PARK-GEN-02 | covered | C1 (PARK-GEN-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C34 (PARK-UNAT-03) | MUST NOT | MAY | weaker |
| PARK-NPSS-01 | covered | C3 (PARK-GEN-03) | MUST NOT | MAY | weaker |
| PARK-NPSS-02 | covered | C3 (PARK-GEN-03) | MUST NOT | MAY | weaker |
| PARK-NPSS-03 | covered | C3 (PARK-GEN-03) | MUST NOT | MAY | weaker |
| PARK-NPSS-04 | covered | C3 (PARK-GEN-03) | MUST NOT | MAY | weaker |
| PARK-NPSS-05 | covered | C3 (PARK-GEN-03) | MUST NOT | MAY | weaker |
| PARK-NPSS-06 | covered | C3 (PARK-GEN-03) | MUST NOT | MAY | weaker |
| PARK-NPSS-08 | covered | C3 (PARK-GEN-03) | MUST NOT | MAY | weaker |
| PARK-DIS-01 | partial (exception) | C26 (PARK-DISA-02) | MUST NOT | MUST | same |
| PARK-DIS-03 | covered | C27 (PARK-DISA-03) | MUST NOT | MUST | same |
| PARK-ENF-01 | partial (strength) | C39 (PARK-LAW-01) | SHOULD | MUST | stronger |
| PARK-ENF-02 | partial (strength) | C40 (PARK-LAW-02) | SHOULD | MUST | stronger |

## Force differences (31)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C2 (PARK-GEN-02) | INSTRUCTION | ADVICE |
| PARK-GEN-02 | C1 (PARK-GEN-01) | REQUIREMENT | INSTRUCTION |
| PARK-GEN-03 | C34 (PARK-UNAT-03) | REQUIREMENT | PERMISSION |
| PARK-NPSS-01 | C4 (PARK-PROH-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-01 | C3 (PARK-GEN-03) | INSTRUCTION | PERMISSION |
| PARK-NPSS-02 | C5 (PARK-PROH-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C3 (PARK-GEN-03) | INSTRUCTION | PERMISSION |
| PARK-NPSS-03 | C6 (PARK-PROH-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-GEN-03) | INSTRUCTION | PERMISSION |
| PARK-NPSS-04 | C7 (PARK-PROH-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C3 (PARK-GEN-03) | INSTRUCTION | PERMISSION |
| PARK-NPSS-05 | C8 (PARK-PROH-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C3 (PARK-GEN-03) | INSTRUCTION | PERMISSION |
| PARK-NPSS-06 | C9 (PARK-PROH-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C3 (PARK-GEN-03) | INSTRUCTION | PERMISSION |
| PARK-NPSS-07 | C10 (PARK-PROH-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-08 | C3 (PARK-GEN-03) | REQUIREMENT | PERMISSION |
| PARK-NPS-01 | C12 (PARK-PROH-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C13 (PARK-PROH-10) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C14 (PARK-PROH-11) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C15 (PARK-PROH-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C16 (PARK-PROH-13) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C18 (PARK-PROH-15) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C20 (PARK-HWY-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C21 (PARK-HWY-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C22 (PARK-HWY-03) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C23 (PARK-HWY-04) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-05 | C23 (PARK-HWY-04) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C31 (PARK-DISA-07) | INSTRUCTION | REQUIREMENT |
| PARK-ENF-01 | C39 (PARK-LAW-01) | ADVICE | INSTRUCTION |
| PARK-ENF-02 | C40 (PARK-LAW-02) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-DIS-02 | C25 (PARK-DISA-01) | 8.38 | 8.31 | 100.0% |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C32 (PARK-UNAT-01), C34 (PARK-UNAT-03) | similar device | (none) |
| PARK-NPSS-01 | C4 (PARK-PROH-01), C3 (PARK-GEN-03) | or the like | (none) |
| PARK-NPSS-02 | C5 (PARK-PROH-02), C3 (PARK-GEN-03) | or the like | (none) |
| PARK-NPSS-03 | C6 (PARK-PROH-03), C3 (PARK-GEN-03) | or the like | (none) |
| PARK-NPSS-04 | C7 (PARK-PROH-04), C3 (PARK-GEN-03) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C8 (PARK-PROH-05), C3 (PARK-GEN-03) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C9 (PARK-PROH-06), C3 (PARK-GEN-03) | or the like | (none) |
| PARK-NPSS-08 | C11 (PARK-PROH-08), C3 (PARK-GEN-03) | or the like | (none) |
| PARK-PAR-03 | C36 (PARK-PROC-02) | will not interfere with oncoming traffic; slowly | (none) |
| PARK-ENF-01 | C39 (PARK-LAW-01) | slow down; safely; as far to the right of the main traffic lane as possible; nearby; well-lighted; high volume traffic | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| SIT | (no gold equivalent) |
| SIT_IDLING | STAND |
| DISABLED_SPACE | DISABLED PARKING SPACE |
| DISABLED_CREDENTIAL | (no gold equivalent) |
| DRIVER | DRIVER |
| BICYCLIST | CYCLIST |
