# Field agreement: mto_parking_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · parking · full-corpus |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 24 of 90 (19 covered, 5 partial), 24 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 95.8% |
| | same polarity (positive vs NOT) | 95.8% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 48.4% · 48.4% |
| | section precision · recall · Jaccard | 100.0% · 78.8% · 78.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 40.0% · 66.7% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 2 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-RS-05 | partial (action) | C17 (PARK-ROADSIDE-01) | MUST NOT | MUST | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-03 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C3 (PARK-GEN-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C4 (PARK-GEN-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-06 | C5 (PARK-GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-07 | C6 (PARK-GEN-06) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C7 (PARK-GEN-07) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-09 | C7 (PARK-GEN-07) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C8 (PARK-GEN-08) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C9 (PARK-GEN-09) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-01 | C15 (PARK-PAR-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C15 (PARK-PAR-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C2 (PARK-GEN-02) | clear view; on a curve; on a hill | (none) |
| PARK-LOC-11 | C9 (PARK-GEN-09) | get in the way of | (none) |
| PARK-OUT-01 | C20 (PARK-LEAVE-01) | when it is safe | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-PULL-06 | C33 (STOP-POLICE-01) | Seven demerit points (failing to stop for police) and a licence suspension of at least five years; not obeying also risks a fine or prison. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
