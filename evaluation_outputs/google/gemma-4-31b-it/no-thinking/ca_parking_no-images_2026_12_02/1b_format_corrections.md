# Format corrections: ca_parking_no-images_2026_12_02

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Corrected copy | `evaluation_outputs/google/gemma-4-31b-it/no-thinking/ca_parking_no-images_2026_12_02/1b_format_corrected.json` |
| JSON | valid |
| Rules | 27 in, 27 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:18:53 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 4. Ids | 1 | stage 2 renumbers rules C1 … Cn |
| 5. Force/modal | 2 | changing the force or modal would change the rule's meaning; stage 2 judges it |
