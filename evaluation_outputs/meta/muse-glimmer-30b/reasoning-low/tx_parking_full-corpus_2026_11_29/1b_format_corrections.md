# Format corrections: tx_parking_full-corpus_2026_11_29

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · parking · full-corpus |
| Corrected copy | `evaluation_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_full-corpus_2026_11_29/1b_format_corrected.json` |
| JSON | valid |
| Rules | 23 in, 23 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:18:55 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 4. Ids | 23 | stage 2 renumbers rules C1 … Cn |
| 5. Force/modal | 1 | changing the force or modal would change the rule's meaning; stage 2 judges it |
