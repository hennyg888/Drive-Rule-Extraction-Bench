# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 58 of 64 (55 covered, 3 partial), 61 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 96.7% |
| | same polarity (positive vs NOT) | 98.4% |
| | same strength (MUST > SHOULD > MAY) | 98.4% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 93.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.4% |
| evidence | block precision · recall · Jaccard | 78.1% · 88.9% · 70.5% |
| | section precision · recall · Jaccard | 92.7% · 100.0% · 92.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 61.1% · 57.6% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 4 of 6 (66.7%) |
| | extracted terms with no gold equivalent | 3 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | partial (strength) | C18 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C20 (PARK-CURB-01) | MUST | MUST NOT | same |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-06 | C18 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-05 | C24 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C25 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C24 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C12 (PARK-MAN-12) | look carefully | safe |
| PARK-PAR-05 | C9 (PARK-MAN-09) | if needed | (none) |
| PARK-CURB-02 | C21 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C23 (PARK-CURB-04) | usually | an exception to the usual attendance requirement applies |
| PARK-PROH-13 | C40 (PARK-LOC-15) | specifically permitted | an emergency |
| PARK-NOSTP-01 | C46 (PARK-STOP-05) | not enough space | (none) |
| PARK-NOSTP-02 | C72 (PARK-RAIL-06) | enough room | (none) |
| PARK-EMER-03 | C74 (PARK-EMER-02) | where people can see the DRIVER and the vehicle from behind | if possible |
| PARK-EMER-07 | C77 (PARK-EMER-05), C86 (PARK-EMER-14) | emergency; not enough space | necessary; less safe; safely; safer to wait outside |
| PARK-EMER-14 | C82 (PARK-EMER-10) | when it is safer to do so | high winds |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| YIELD | (no gold equivalent) |
