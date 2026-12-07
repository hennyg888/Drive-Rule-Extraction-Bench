# Format corrections: tx_turning_no-images_2026_12_01

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_turning_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · turning · no-images |
| Corrected copy | `evaluation_outputs/meta/muse-glimmer-30b/reasoning-low/tx_turning_no-images_2026_12_01/1b_format_corrected.json` |
| JSON | valid |
| Rules | 20 in, 20 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:18:55 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 3. Statement | 1 | stage 2 reads the statement as written; rebuilding it from the fields could drop words |
