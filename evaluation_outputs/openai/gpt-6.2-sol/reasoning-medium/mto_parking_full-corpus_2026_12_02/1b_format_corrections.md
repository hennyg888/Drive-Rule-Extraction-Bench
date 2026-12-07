# Format corrections: mto_parking_full-corpus_2026_12_02

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · parking · full-corpus |
| Corrected copy | `evaluation_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_full-corpus_2026_12_02/1b_format_corrected.json` |
| JSON | valid |
| Rules | 89 in, 89 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:18:58 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 3. Statement | 1 | stage 2 reads the statement as written; rebuilding it from the fields could drop words |
