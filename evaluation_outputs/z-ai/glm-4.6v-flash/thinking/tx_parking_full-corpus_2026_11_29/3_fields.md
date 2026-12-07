# Field agreement: tx_parking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · parking · full-corpus |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 16 of 59 (8 covered, 8 partial), 16 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 18.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 0.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 0.0% · 0.0% · 0.0% |
| | section precision · recall · Jaccard | 93.8% · 84.4% · 84.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 9 (11.1%) |
| | extracted terms with no gold equivalent | 9 of 10 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROHIBITED-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-PROHIBITED-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-PROHIBITED-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C4 (PARK-PROHIBITED-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C5 (PARK-PROHIBITED-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C6 (PARK-PROHIBITED-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C7 (PARK-PROHIBITED-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C9 (PARK-PROHIBITED-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C10 (PARK-PROHIBITED-10) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C11 (PARK-PROHIBITED-11) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-PROHIBITED-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C13 (PARK-PROHIBITED-13) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C15 (PARK-PROHIBITED-15) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (16)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROHIBITED-01) | DRIVER | driver | yes (DRIVER) |
| PARK-NPSS-02 | C2 (PARK-PROHIBITED-02) | DRIVER | driver | yes (DRIVER) |
| PARK-NPSS-03 | C3 (PARK-PROHIBITED-03) | DRIVER | driver | yes (DRIVER) |
| PARK-NPSS-04 | C4 (PARK-PROHIBITED-04) | DRIVER | driver | yes (DRIVER) |
| PARK-NPSS-05 | C5 (PARK-PROHIBITED-05) | DRIVER | driver | yes (DRIVER) |
| PARK-NPSS-06 | C6 (PARK-PROHIBITED-06) | DRIVER | driver | yes (DRIVER) |
| PARK-NPSS-07 | C7 (PARK-PROHIBITED-07) | DRIVER | driver | yes (DRIVER) |
| PARK-NPSS-08 | C8 (PARK-PROHIBITED-08) | DRIVER | driver | yes (DRIVER) |
| PARK-NPS-01 | C9 (PARK-PROHIBITED-09) | DRIVER | driver | yes (DRIVER) |
| PARK-NPS-02 | C10 (PARK-PROHIBITED-10) | DRIVER | driver | yes (DRIVER) |
| PARK-NPS-03 | C11 (PARK-PROHIBITED-11) | DRIVER | driver | yes (DRIVER) |
| PARK-NPS-04 | C12 (PARK-PROHIBITED-12) | DRIVER | driver | yes (DRIVER) |
| PARK-NPS-05 | C13 (PARK-PROHIBITED-13) | DRIVER | driver | yes (DRIVER) |
| PARK-NPS-06 | C14 (PARK-PROHIBITED-14) | DRIVER | driver | yes (DRIVER) |
| PARK-NP-01 | C15 (PARK-PROHIBITED-15) | DRIVER | driver | yes (DRIVER) |
| PARK-NP-02 | C14 (PARK-PROHIBITED-14) | DRIVER | driver | yes (DRIVER) |

## Evidence with no cited block in common (16)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROHIBITED-01) | 8.12, 8.3, 8.4 | 8.2 | 100.0% |
| PARK-NPSS-02 | C2 (PARK-PROHIBITED-02) | 8.12, 8.3, 8.5 | 8.2 | 100.0% |
| PARK-NPSS-03 | C3 (PARK-PROHIBITED-03) | 8.12, 8.3, 8.6 | 8.2 | 100.0% |
| PARK-NPSS-04 | C4 (PARK-PROHIBITED-04) | 8.12, 8.3, 8.7 | 8.2 | 100.0% |
| PARK-NPSS-05 | C5 (PARK-PROHIBITED-05) | 8.12, 8.3, 8.8 | 8.2 | 100.0% |
| PARK-NPSS-06 | C6 (PARK-PROHIBITED-06) | 8.12, 8.3, 8.9 | 8.2 | 100.0% |
| PARK-NPSS-07 | C7 (PARK-PROHIBITED-07) | 5.49, 8.10, 8.3 | 8.2 | 50.0% |
| PARK-NPSS-08 | C8 (PARK-PROHIBITED-08) | 6.115, 8.11, 8.12, 8.3 | 8.2 | 50.0% |
| PARK-NPS-01 | C9 (PARK-PROHIBITED-09) | 8.14, 8.15 | 8.13 | 100.0% |
| PARK-NPS-02 | C10 (PARK-PROHIBITED-10) | 8.14, 8.16 | 8.13 | 100.0% |
| PARK-NPS-03 | C11 (PARK-PROHIBITED-11) | 8.14, 8.17 | 8.13 | 100.0% |
| PARK-NPS-04 | C12 (PARK-PROHIBITED-12) | 8.14, 8.18 | 8.13 | 100.0% |
| PARK-NPS-05 | C13 (PARK-PROHIBITED-13) | 8.14, 8.19 | 8.13 | 100.0% |
| PARK-NPS-06 | C14 (PARK-PROHIBITED-14) | 6.115, 8.14, 8.20 | 8.13 | 50.0% |
| PARK-NP-01 | C15 (PARK-PROHIBITED-15) | 8.22 | 8.21 | 100.0% |
| PARK-NP-02 | C14 (PARK-PROHIBITED-14) | 6.115, 8.23 | 8.13 | 0.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-PROHIBITED-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-PROHIBITED-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-PROHIBITED-03) | or the like | (none) |
| PARK-NPSS-04 | C4 (PARK-PROHIBITED-04) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C5 (PARK-PROHIBITED-05) | would obstruct traffic; or the like | (none) |
| PARK-NPSS-06 | C6 (PARK-PROHIBITED-06) | or the like | (none) |
| PARK-NPSS-08 | C8 (PARK-PROHIBITED-08) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| SAFETY ZONE | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| STREET EXCAVATION | (no gold equivalent) |
| RAILROAD TRACK | (no gold equivalent) |
| OFFICIAL SIGN | (no gold equivalent) |
| PUBLIC DRIVEWAY | (no gold equivalent) |
| FIRE STATION | (no gold equivalent) |
| RAILROAD CROSSING RAIL | (no gold equivalent) |
