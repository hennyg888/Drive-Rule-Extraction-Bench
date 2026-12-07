# Format corrections: mto_parking_no-images_2026_12_04

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Corrected copy | `evaluation_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_parking_no-images_2026_12_04/1b_format_corrected.json` |
| JSON | valid |
| Rules | 15 in, 15 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:19:00 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 3. Statement | 15 | stage 2 reads the statement as written; rebuilding it from the fields could drop words |
| 4. Ids | 30 | stage 2 renumbers rules C1 … Cn |
| 7. Vague terms | 1 | stage 3 matches vague terms loosely |
