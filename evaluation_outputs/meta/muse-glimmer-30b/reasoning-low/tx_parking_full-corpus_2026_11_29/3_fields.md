# Field agreement: tx_parking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 23 of 59 (19 covered, 4 partial), 30 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.7% |
| | same polarity (positive vs NOT) | 76.7% |
| | same strength (MUST > SHOULD > MAY) | 76.7% |
| | stronger · weaker · not a valid modal | 0 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 0 |
| force | exact | 30.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 58.3% · 58.3% |
| | section precision · recall · Jaccard | 100.0% · 84.8% · 84.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 5 of 9 (55.6%) |
| | extracted terms with no gold equivalent | 0 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-NPSS-01 | covered | C23 (PARK-EXCEPTION-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-02 | covered | C23 (PARK-EXCEPTION-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-03 | covered | C23 (PARK-EXCEPTION-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-04 | covered | C23 (PARK-EXCEPTION-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-05 | covered | C23 (PARK-EXCEPTION-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-06 | covered | C23 (PARK-EXCEPTION-01) | MUST NOT | MAY | weaker |
| PARK-NPSS-08 | covered | C23 (PARK-EXCEPTION-01) | MUST NOT | MAY | weaker |

## Force differences (21)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROHIBIT-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-01 | C23 (PARK-EXCEPTION-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-PROHIBIT-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C23 (PARK-EXCEPTION-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-PROHIBIT-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C23 (PARK-EXCEPTION-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARK-PROHIBIT-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C23 (PARK-EXCEPTION-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARK-PROHIBIT-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C23 (PARK-EXCEPTION-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARK-PROHIBIT-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C23 (PARK-EXCEPTION-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C7 (PARK-PROHIBIT-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARK-PROHIBIT-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARK-PROHIBIT-10) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARK-PROHIBIT-11) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-PROHIBIT-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARK-PROHIBIT-13) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARK-PROHIBIT-15) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C21 (PARK-OUTSIDE-01) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C18 (PARK-DISABLED-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C19 (PARK-UNATTENDED-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PARK-PROHIBIT-01), C23 (PARK-EXCEPTION-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-PROHIBIT-02), C23 (PARK-EXCEPTION-01) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-PROHIBIT-03), C23 (PARK-EXCEPTION-01) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-PROHIBIT-04), C23 (PARK-EXCEPTION-01) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-PROHIBIT-05), C23 (PARK-EXCEPTION-01) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-PROHIBIT-06), C23 (PARK-EXCEPTION-01) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-PROHIBIT-08), C23 (PARK-EXCEPTION-01) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | PARK |
| STOP | STOP |
| STAND | STAND |
| DRIVER | DRIVER |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
