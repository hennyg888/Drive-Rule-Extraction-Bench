# Format corrections: ca_overtaking_full-corpus_2026_11_18

Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the semantic evaluation. No rule's meaning is changed. Format errors are counted in `1_format_report.md`, on the extraction as written.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_full-corpus_2026_11_18.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Corrected copy | `evaluation_outputs/anthropic/claude-opus-5.5/ca_overtaking_full-corpus_2026_11_18/1b_format_corrected.json` |
| JSON | valid |
| Rules | 42 in, 42 out (0 changed, 0 dropped) |
| Corrected | 2026-12-05T21:18:52 |

## Changes

None: the corrected copy has the same content as the extraction.

## Left as they are

Format errors stage 1 found that are not corrected, on purpose:

| Check | Errors | Why it is left |
|---|---:|---|
| 6. Evidence | 1 | stage 3 counts ids not in the corpus as wrong citations |
