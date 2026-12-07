# Format corrections: mto_parking_full-corpus_2026_12_04

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Corrected copy | `evaluation_outputs/google/gemma-4-31b-it/no-thinking/mto_parking_full-corpus_2026_12_04/1b_format_corrected.json` |
| JSON | valid |
| Rules | 18 in, 18 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:18:53 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 3. Statement | 1 | stage 2 reads the statement as written; rebuilding it from the fields could drop words |
| 5. Force/modal | 1 | changing the force or modal would change the rule's meaning; stage 2 judges it |
| 6. Evidence | 1 | stage 3 counts ids not in the corpus as wrong citations |
