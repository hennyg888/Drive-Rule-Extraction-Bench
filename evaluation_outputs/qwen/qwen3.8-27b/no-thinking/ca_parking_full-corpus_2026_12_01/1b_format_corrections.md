# Format corrections: ca_parking_full-corpus_2026_12_01

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Corrected copy | `evaluation_outputs/qwen/qwen3.8-27b/no-thinking/ca_parking_full-corpus_2026_12_01/1b_format_corrected.json` |
| JSON | valid |
| Rules | 25 in, 25 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:18:59 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 4. Ids | 15 | stage 2 renumbers rules C1 … Cn |
| 5. Force/modal | 1 | changing the force or modal would change the rule's meaning; stage 2 judges it |
