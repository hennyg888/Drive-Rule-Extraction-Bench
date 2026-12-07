# Candidate extraction evaluation: plan

How every candidate extraction in `extraction_outputs\` is scored against the gold sets in `gold_set\`. This replaces Part B of `goldset_check_pipeline_plan.md`: Part A (gold set construction) stays as it is; this file is the evaluation protocol.

TODO:
simulate gold set rule matching with a few models in claude code and then run rest of pipeline to make sure that metrics are calibrated correctly before running large batch jobs
matching prompt revise
judgement rules generation from matching prompt, shorten judgement rules significantly or possibly remove entirely
test openrouter API, single, small batch
one group (handbook x modality) match batch test check

## Goal

Score each extraction with a few simple metrics that show the two independent variables:

- **the extractor**: 13 configurations (model × thinking or reasoning setting);
- **the input modality**: text and images (`full-corpus`), text only (`no-images`), and no handbook at all (`no-handbook`).

Handbook (MTO, CA, TX) and topic (overtaking, turning, parking) are blocks, not variables: results are averaged over the 9 handbook × topic pairs.

The main metric is **how well an extraction matches its gold set in meaning**. Semantic errors are the main detection interest; format errors are counted, but they never keep a rule out of the semantic evaluation. Everything else is secondary.

**The raw Opus drafts are contestants** like every other extraction. Each scope's `00_raw_rules.json` is the same file as the Opus 5.5 full-corpus extraction in `extraction_outputs\anthropic\claude-opus-5.5\`, so it is already among the 351 and is evaluated once, like the rest.

## What is evaluated

| | Count |
|---|---|
| Extractor configurations | 13 (Opus 5.5; GPT-6.2 Astra and Sol, medium and high; Gemma 4 31B, Qwen3.8 27B, GLM-4.6V-flash, with and without thinking; Muse Glimmer 30B, low and high) |
| Handbooks × topics | 3 × 3 = 9, one gold set each |
| Modalities | 3 |
| **Extractions** | **351** (all parse as JSON) |
| Extracted rules | 14,599 (5,476 full-corpus, 5,681 no-images, 3,442 no-handbook) |
| Gold rules | 52–98 per gold set, 643 in all |

Two facts shape the design:

- Output size varies by an order of magnitude (GLM-flash 7–15 rules, GPT-6.2 60–90), so metrics must be fair to both.
- No-handbook rules have no citations (0 of 3,442), by design.

## Pipeline

```
stage 1   format check        script, free: counts format errors on the extraction as written
stage 1b  format correction   script, free: repairs what blocks later stages, logs every change
stage 2   semantic match      1 Opus call per extraction, on the corrected rules
stage 3   field agreement     script, free (uses stage 2's matches)
          scoring + report    script, free
```

Each extraction is evaluated **once** with a frozen protocol (§Protocol freeze). The extractions themselves are never edited: stage 1b writes a corrected copy for the later stages, and nothing else is fixed.

**Not used:**

- **The atomic check** (one call per rule against its cited blocks). It is too costly: about 11k calls (≈ $280–550) for all extractions. It also cannot run on no-handbook rules (no citations), so it would not compare across modalities, and the meaning errors it finds also show up in stage 2. Its citation part is replaced by stage 3's evidence agreement.
- **Internal conflicts between candidate rules.** Extra or wrong rules already count against precision; whether they also contradict each other adds little.
- **Embedding or NLI matching.** Embeddings measure what a rule is about, not what it tells the driver to do: they miss MUST vs MUST NOT, a dropped exception, or a change of strength. Opus is the matching judge.

---

## Stage 1: format check (script)

`error_check_pipelines\candidate\check_format.py` (built), based on the goldset pipeline's `check_format.py` with these differences:

- **No vocabulary checks.** The goldset checks 7 and 8 (capitalized terms without a vocab entry, unused entries, vocab terms in lowercase) are dropped: they are about wording, not format, and stage 2 matches by meaning.
- **Each extraction is checked against its own prompt's schema**, read from its `.meta.json` (`formal-rules`, `no-image-rules` or `no-handbook-rules`; from the modality when there is no meta file). The no-handbook schema has a `region` field and no `evidence`, so the evidence check is reported as n/a there; no flag is needed.
- **Never refuses input.** When a file doesn't parse, the other checks run on what can be recovered from it, and the report says so.

The seven checks: 1 JSON parses; 2 schema; 3 statement is the fields filled into the grammar; 4 ids and numbering; 5 force allows the modal; 6 evidence (every rule cites, every cited id exists in the corpus, none twice; n/a for no-handbook); 7 vague terms appear in the statement.

**Metric: format validity** = share of rules with no format error. It is always measured on the extraction as written, before stage 1b.

First run (2026-12-05, all 351): every file parses; 936 of 14,599 rules have a format error (93.6% of rules valid; 83.6% as a mean over extractions). Most errors are ids (1,101), then statement vs fields (282), force vs modal (90), vague terms (20), evidence (7) and schema (2, both made-up modals such as "MUST YIELD"). GPT-6.2 is near 100%, GLM-4.6V-flash about 30%.

## Stage 1b: format correction (script)

`error_check_pipelines\candidate\correct_format.py` (built) writes `1b_format_corrected.json`, a copy that every later stage reads, and `1b_format_corrections.json` / `.md`, a log of each change (rule, field, change, before, after), a `rule_map` from corrected rules to their index in the extraction, and the stage 1 errors left as they are, with the reason. Its only purpose is that **no rule is dropped from the semantic evaluation because of a format error**. Format errors are still counted in full by stage 1.

Rules for what it may change:

- **Never change meaning.** It repairs structure only. It never changes a modal, force, actor, condition, action or exception, even where stage 1 flags them (e.g. a force that doesn't allow its modal): those are left for stage 2 to judge.
- **Repairs:**
  - broken or truncated JSON: text around it removed, a cut-off end closed (the incomplete last rule is dropped and logged);
  - rules or vocabulary under another key, or a bare list of rules: moved into `rules` / `vocabulary`; a rule given as a plain string kept as a statement-only rule;
  - missing fields: added empty; wrong types (a string where a list is expected, and the reverse) coerced;
  - force and modal spelled differently from the schema (case, `_` for a space): respelled;
  - an **empty** statement: built from the fields; a rule with neither statement nor action is dropped (nothing to evaluate).
- **Left alone, because later stages handle them:**
  - **a statement that differs from its fields** is kept as written, not rebuilt: stage 2 reads the statement, and the first run showed statements that hold more than their fields (e.g. "…, regardless of whether the shoulder is paved"), which a rebuild would drop;
  - bad or duplicate rule ids (stage 2 renumbers rules `C1 … Cn`);
  - a force that doesn't allow its modal, or a modal that isn't one of the six (changing either changes meaning; stage 2 judges it);
  - capitalization and vocabulary spelling (stage 2 matches by meaning);
  - invented citation ids (stage 3 counts them as wrong citations, so they lower evidence precision);
  - vague terms not found word for word (stage 3 matches them loosely).
- **Fallback:** if the script cannot recover a file at all, that file alone gets one cheap LLM repair call with the same rules ("fix the structure, change no wording"), and the log says so. None of the 351 extractions needs it today, since all parse.

Report per extraction: the number of rules corrected and of rules dropped (expected to be zero). First run: no extraction needed a structural correction and no rule was dropped, so for now the corrected copies have the same content as the extractions; the step is a safety net for later extractions.

## Stage 2: semantic match (one Opus call per extraction)

Judge: `anthropic/claude-opus-5-5`, effort medium, the same judge as gold set construction.

### Request layout and caching

In this order:

1. **Judge instructions** (`prompts\match\system.md`, `task.md`): the same for all 351 calls. Cache breakpoint 1.
2. **The gold set and its scope notes**: the gold set's vocabulary and, per rule, `id: statement` and the note; then the scope's `scope_notes.md` (§Scope notes). The same for the 39 extractions of one handbook × topic. Cache breakpoint 2. Calls run grouped by gold set so the cache stays warm.
3. **The extraction**: its vocabulary and, per rule, `C#: statement` and the note.

Shrinking both sets to statement + note drops title, topic, group, number, vague-term explanations and evidence. The statement already holds actor, modal, when, action and unless, so no meaning is lost, and input roughly halves.

**Renumbering:** extracted rules are renumbered `C1 … Cn` before the call (with a map back to their own ids), because extractions use the same id scheme as the gold set (`PASS-GEN-01` in both).

### The meaning test

As in the old §B4: *would a driving model following the extracted rule do the same thing, in the same situations, as one following the gold rule?* Different wording, conditions placed in other fields, other vocabulary names and different granularity are not differences.

### Matching is many-to-many

A gold rule can be covered by several extracted rules (a split), and one extracted rule can cover several gold rules (a merge). One-to-one matching would count a correct split as a match plus an extra, and a correct merge as a match plus a miss; it would measure agreement with Opus's grouping (the gold sets started from Opus drafts), not meaning.

Guards against the two risks of many-to-many:

| Risk | Guard |
|---|---|
| A broad rule ("the DRIVER MUST pass safely") claimed to cover many gold rules, inflating recall | A gold rule is **covered** only if its specific action, actor, conditions, exceptions and strength are all present; a general rule that only shares the topic does not count (see the 0.5 definition under Labels). The scoring script reports each extracted rule's fan-out (how many gold rules it covers) and the number of extracted rules with fan-out above 3, as a reported statistic (no manual check). |
| Duplicates inflating precision | An extracted rule that only repeats another extracted rule matched to the same gold rule is labelled `duplicate`, reported separately. |

A gold rule covered jointly by several extracted rules is covered (split) only if together they state the whole rule.

### Labels

Each **gold rule**:

- `covered` (scores 1): the meaning is there, in one rule or several together;
- `partial` (scores 0.5): the core is there, but one dimension is off;
- `missing` (scores 0): no extracted rule states it, or the only one contradicts it.

**The judge prompt states these scores**, so the judge knows where "partial" lies: a partial match is worth half a gold rule. The prompt defines it as: the extracted rule gives the same actor the same core behaviour in the same kind of situation, but one condition, exception, actor detail or strength is off, so a driver following it would act like the gold rule in most but not all cases. Anything less (only the topic matches, or a general rule like "pass safely" standing in for a specific one) is `missing`; anything that changes what the driver does in the main case is `missing` (and the extracted rule is a `conflict` if it contradicts it). Format is not judged in stage 2: wording, capitals and field placement don't affect the label.

Each **extracted rule**:

- `match`: covers or partly covers some gold rule;
- `conflict`: contradicts a gold rule (same actor and situation, incompatible instruction);
- `duplicate`: repeats another matched extracted rule;
- `out_of_scope`: outside the topic as the scope's rulings define it (§Scope notes);
- `extra`: in scope, but no gold equivalent.

For `partial` and `conflict`, the judge gives a **dimension** from a fixed list (condition, exception, actor, action, strength) and an **error type** from a fixed list taken from the error sets' headings (faithfulness, exceptions, granularity, …), with a short reason quoting both rules.

### Answer format

Short labels; a reason only where something differs:

```json
{"vocab_map": [{"cand": "OVERTAKER", "gold": "PASSER"}],
 "gold": [{"id": "PASS-GEN-01", "status": "covered|partial|missing", "by": ["C3"],
           "dim": "condition|exception|actor|action|strength", "type": "…", "why": "≤20 words"}],
 "cand": [{"id": "C7", "status": "match|conflict|duplicate|out_of_scope|extra",
           "gold": ["PASS-GEN-04"], "dim": "…", "type": "…", "why": "…"}]}
```

The vocabulary mapping (old §B3) is part of this call. The old §B5 (checking each unmatched rule against the handbook) is dropped.

**The evaluation is autonomous: no human step anywhere in it.** The gold set is the ground truth and is never revised during evaluation. An `extra` rule simply counts as unmatched in precision, even when it is a real rule the handbook (or, for no-handbook, the region's law) supports; this applies the same way to every extractor, so comparisons stay fair. The report lists `extra` rules that 3 or more extractors produce independently, as information about where the gold set may be incomplete, but nothing waits on it and no score depends on it.

### Scope notes from the triage records

Each scope's `allow_list.md` and `error_set.md` hold the human decisions behind its gold set. Most of them do not change a match label: wording and citation conventions, and set-specific rulings the gold rules already encode (the judge sees the gold rule's modal and conditions, so it needs no reason for them). Two kinds of ruling do bear on matching:

- **General rulings, the same for every gold set**, are in the judge's task (`prompts\match\task.md`), once: the force label and a penalty are not differences; emphasis, purpose clauses and list lead-ins are not conditions; MAY and MAY ONLY differ; a rule at the weaker of two handbook strengths is `partial` on strength, and a weaker repeat of a matched rule is a `duplicate`; rules only a human can carry out are always `out_of_scope`.
- **Scope rulings, per gold set**, are in a short `gold_set\<handbook>\<topic>\scope_notes.md` (5–7 items, about 130–220 tokens): subjects the gold set leaves out on purpose (`out_of_scope`), and subjects that belong to it although they may not seem to. They are the one thing the judge cannot infer from the gold set, and they decide whether an unmatched extracted rule is `out_of_scope` (**left out of the precision denominator** and reported separately, because the extraction prompt didn't tell extractors to skip such rules) or `extra` (counted against precision).

The scope notes are part of gold set construction (Part A) and are reviewed there, like the gold set; the evaluation takes them as given. They are cached with the gold set and frozen with the protocol. (They replace the longer `judgement_rules.md` drafted on 2026-12-05, which also restated the general rulings and set-specific conventions; those were about as long as the judge's task and mostly did not affect matching.)

### Built

`error_check_pipelines\candidate\run_match.py` with the judge prompts in `error_check_pipelines\candidate\prompts\match\` (`system.md`, `task.md`, `schema.json`; to be reviewed before the protocol is frozen).

- **Blind judging:** the request names neither the extractor nor the modality, so every extraction is judged the same way. The extraction prompt is not sent: the system prompt explains the rule grammar in three lines.
- **Request:** system prompt; the judge's task (cache breakpoint 1); the gold set (topic, region, vocabulary, `id: statement` and note per rule) and its `scope_notes.md` when present (cache breakpoint 2); the extraction (vocabulary, `Ck: statement` and note per rule, from `1b_format_corrected.json`). Requests are ordered by gold set (handbook × topic), then modality. The task part alone (~1.7k tokens with the system prompt) is likely under Opus's minimum cacheable length, so in practice the cached unit is instructions + gold set (~6–10k tokens).
- **Batch (default):** about half price, 1-hour cache TTL. One request per gold set first goes through the regular API to write that gold set's cache (its answer is kept); the rest go in one batch (OpenRouter's caching docs recommend exactly this, since requests in one batch don't reliably see each other's cache writes). The batch id is saved at once; `--resume <run folder>` collects the results after an interruption. The preset's `batch` setting picks the batch API:
  - `openrouter` (the default preset, `openrouter/claude-opus-5.5-messages`): OpenRouter's Batch API, `POST /api/v1/batches` with `endpoint: /v1/messages`, the model and provider routing (`only: [anthropic]`, so the cache stays at one provider) at the top level, and each request body an Anthropic Messages request. The regular requests use the anthropic SDK pointed at OpenRouter's Anthropic-compatible endpoint (`https://openrouter.ai/api`, `OPENROUTER_API_KEY` as a Bearer token; `drbench/models/claude.py` now takes `api_key_env` and `extra_body`). OpenRouter bills Claude cache reads at 0.1× input ($0.40/M for Opus 5.5) and batches at about half price; its batch status reports the batch's actual cost (`usage.cost`, saved in `meta.json`). An OpenRouter batch on Anthropic cannot be cancelled. Not yet confirmed by OpenRouter's docs: that its batches accept adaptive thinking, effort and structured output (documented for its regular Messages endpoint); the first small batch tests it.
  - `anthropic` (`anthropic/claude-opus-5-5`): Anthropic's Message Batches API; needs `ANTHROPIC_API_KEY`.
  - `fallbacks` (an Anthropic beta) is dropped from batch requests: both batch APIs reject it.
- **`--sync`:** the regular API for quick runs (one extraction or a few), 5-minute cache TTL, per gold set the first request alone and the rest in parallel. Any preset works here.
- **Answer checking:** the answer is normalized before it is saved: every gold rule and extracted rule exactly once and in order (one the judge leaves out is filled in: a gold rule as `missing`, an extracted rule from the gold rules' `by` lists), unknown ids dropped, `none` → null; every correction is listed in `_warnings` and at the top of `2_match.md`.
- **Outputs:** `2_match.json` (read by stage 3) and `2_match.md` (label counts, partial gold rules and conflicts with both statements, missing gold rules, duplicates, out of scope, extras, covered rules, vocabulary mapping) per extraction; the run folder `runs\<time>-eval-match-<label>\` has `meta.json` (model, prompt, gold set, scope notes and input hashes, batch id, per-call usage and cost), `jobs.json`, the prompt copy and per request `request.md`, `response.json`, `output.txt`, `reasoning.txt`. Extractions with a `2_match.json` are skipped unless `--force`; `--all` takes `--handbook`, `--topic`, `--modality` and `--extractor` filters; `--out-dir` writes one extraction's outputs elsewhere (e.g. for the validation against `test_validation`).
- **Dry run** (`--dry-run`, 2026-12-05, all 351): input ~6–18k tokens per request (avg ~10k); estimated **~$36** in batch mode, most of it output (the output size is a guess: about 45 tokens per gold rule and 35 per extracted rule, doubled for thinking). Tested offline: batch parameters (1-hour TTL on both breakpoints, no fallbacks, JSON schema), and a simulated answer with planted faults through normalization and on into stage 3.

### Full run (2026-12-06 15:53 → 2026-12-07 08:33)

All 351 extractions have a `2_match.json`: 340 in this run, 11 from the earlier single and batch tests. No request hit the 32k output cap and none failed, so nothing needed a retry.

- **Setup:** OpenRouter batch, 32k output cap, one batch per gold set, each after one cache-writing request through the regular API. The first 3 gold sets ran one after another (`runs\20261206-155318-eval-match-all`). The last 6 ran in two lanes, two batches at a time (`runs\<time>-eval-match-all-<handbook>-<topic>`).
- **Credit:** OpenRouter holds every request's full output cap while a batch runs (about $13 per 37-request batch), so the cap and the batch size limit how many batches run at once. A batch submission refused with 402 now waits 10 minutes and tries again; it was never needed in this run.
- **Cost:** **$33.10** = $30.81 for the batches (OpenRouter's billed `usage.cost`) + $2.29 for the 9 cache-writing requests. The tests and a failed first attempt added about $1.60.

  | Gold set | Batch requests | Billed |
  |---|---|---|
  | ca/overtaking | 37 | $2.55 |
  | ca/parking | 38 | $3.12 |
  | ca/turning | 37 | $4.16 |
  | mto/overtaking | 38 | $3.87 |
  | mto/parking | 38 | $4.48 |
  | mto/turning | 37 | $4.21 |
  | tx/overtaking | 30 | $2.50 |
  | tx/parking | 38 | $3.04 |
  | tx/turning | 38 | $2.87 |

- **Cache:** 3 of 331 batch requests read no cache. Batches that wait in the queue longer than the 1-hour TTL partly rewrite the cache themselves; mto/parking waited 7 hours, which is why it cost more.
- **Timing:** about 16.5 hours in all. Anthropic's queue time per batch ranged from 17 minutes to 7 hours, so running batches in parallel is what shortens a run.
- **First results:** recall = (covered + 0.5 × partial) / gold rules, averaged over the 9 gold sets:

  | Extractor | Full-corpus | No-images | No-handbook |
  |---|---|---|---|
  | gpt-6.2-astra reasoning-high | 0.92 | 0.89 | 0.56 |
  | gpt-6.2-sol reasoning-high | 0.91 | 0.87 | 0.47 |
  | gpt-6.2-astra reasoning-medium | 0.90 | 0.88 | 0.42 |
  | gpt-6.2-sol reasoning-medium | 0.88 | 0.86 | 0.42 |
  | claude-opus-5.5 | 0.84 | 0.82 | 0.38 |
  | qwen3.8-27b thinking-xhigh | 0.62 | 0.63 | 0.16 |
  | gemma-4-31b thinking | 0.39 | 0.42 | 0.11 |
  | muse-glimmer-30b reasoning-high | 0.32 | 0.32 | 0.11 |
  | qwen3.8-27b no-thinking | 0.30 | 0.33 | 0.11 |
  | gemma-4-31b no-thinking | 0.30 | 0.30 | 0.09 |
  | muse-glimmer-30b reasoning-low | 0.27 | 0.27 | 0.09 |
  | glm-4.6v-flash thinking | 0.19 | 0.18 | 0.05 |
  | glm-4.6v-flash no-thinking | 0.18 | 0.24 | 0.06 |

  - **Extractor:** the four GPT-6.2 configs and Opus form a clear top group, then there is a big gap to Qwen thinking-xhigh. The four small open models score 0.2–0.4.
  - **Thinking:** it matters a lot for Qwen (0.30 → 0.62), a little for Gemma and Muse, and not at all for GLM.
  - **Modality:** no-images is within ±0.04 of full-corpus everywhere. Without the handbook, every extractor loses 40–70% of its recall.
  - **Extracted rules (14,599 in all):** 11,107 match, 1,861 extra (they count against precision), 1,465 out_of_scope, 91 duplicate, 75 conflict.

## Stage 3: field agreement (script)

On matched pairs only (gold rules `covered` or `partial`, with the `by` lists and `vocab_map` from stage 2), read from the stage 1b corrected copy. No LLM calls.

| Field | Metric | Notes |
|---|---|---|
| modal | exact agreement; same polarity (MUST / SHOULD / MAY vs MUST NOT / SHOULD NOT); strength difference on an ordered scale | form, not meaning: "MUST avoid X" vs "MUST NOT X" mean the same, so this is reported apart from stage 2's strength dimension |
| force | exact agreement | |
| actor | agreement after mapping the extracted term through `vocab_map` | |
| evidence | precision, recall and overlap of block ids against the gold rule's citations (the union for splits); a lenient variant at section level (block id → its section via the corpus) | N/A for no-handbook. For no-images, figure ids (figures and their captions) are removed from the gold citations first, because the no-image input strips whole figures |
| vague terms | share of the gold rule's vague terms found among the extracted rule's, and the reverse | fuzzy string match (word overlap or rapidfuzz ≥ ~80), since wording varies |
| penalty | present when the gold rule has one | |
| vocabulary (per extraction) | share of gold terms mapped; invented terms; one gold term split in two | from `vocab_map` |

These are **secondary** and always shown next to coverage: they average over matched pairs only, so an extraction that matches 5 rules can score high on them.

**Built** (`error_check_pipelines\candidate\field_agreement.py`), waiting for stage 2's matches:

- **Inputs:** `1b_format_corrected.json`, `2_match.json` (stage 2's answer, in the format above) and the gold set. **Stage 2 must number the extracted rules by their position in the corrected copy:** `Ck` is `rules[k-1]` of `1b_format_corrected.json` (and stage 1b's `rule_map` leads back to the extraction).
- **Unit:** a *match* is one matched gold rule with the extracted rules in its `by` list. Modal, force and actor are compared per gold–extracted pair; evidence, vague terms and penalty per match, with the extracted rules' values pooled (so a split is judged as a whole).
- **Modal strength scale:** MUST / MUST NOT = 3, SHOULD / SHOULD NOT = 2, MAY / MAY ONLY = 1; polarity is NOT vs not.
- **Actor:** three levels. **Actor family** (the main one): the head term followed through the vocabulary definitions to the actor it is a role of (gold PASSER, "The driver making a PASS" → DRIVER; an extracted term with no gold equivalent through its own definition, e.g. BEING PASSED → DRIVER). **Head term**: the actor's first CAPITALS term, the extracted one mapped through `vocab_map` (plural S/ES allowed). **Whole actor**: the full actor with its terms mapped.
- **Modal vs stage 2:** each pair carries stage 2's verdict, and modal differences are counted separately for `covered` pairs (usually rewordings with the same meaning: "MUST NOT … UNLESS x" for "MUST … when x", MAY ONLY for MUST NOT otherwise) and `partial` pairs (real strength errors when the dimension is strength).
- **Evidence:** sentence ids count as their block; a block's section is the nearest h1–h3 heading before it. For no-images, gold figure ids (the figure, its caption, the sentences inside and sub-figures) are removed first; a gold rule that cites only figures has no evidence left to score and is skipped for evidence.
- **Vague terms:** two terms match when, lowercased and without punctuation, one contains the other, at least half the content words of the shorter are in the longer, or they are 80% similar (standard library only; rapidfuzz isn't installed).
- **Outputs:** `3_fields.json` and `3_fields.md` in the extraction's folder (summary table, then the disagreements: modal, force, actor, evidence with no block in common, gold vague terms not found, penalties not kept, the vocabulary mapping, and warnings for ids stage 2 names that don't exist). `--all` also writes `evaluation_outputs\fields_summary.md` / `.csv` (extractor × modality means), and skips extractions without a `2_match.json`.
- **Tested** without stage 2: each gold set compared with itself scores 100% on every field (and figure removal works for no-images); the Opus MTO overtaking draft against its gold set, with a stand-in match by rule id, gives a plausible report (modal exact 90%, evidence recall 75%, section recall 88%).
- **Validated with hand-made stage 2 matches** (2026-12-05, `evaluation_outputs\test_validation\`, see its `README.md`): Claude wrote stage 2 answers by hand for 7 overtaking extractions, two or three per modality, 6 to 63 rules, five model families (GLM-4.6V-flash, Gemma 4, GPT-6.2 Sol and Astra, Qwen3.8, Muse Glimmer). All ran with no warnings, splits, merges, conflicts, duplicates and out-of-scope rules included. The validation led to the actor family measure (head-term agreement was mostly PASSER vs DRIVER naming) and to splitting modal differences by stage 2's verdict. Low force agreement (Gemma labels every MUST rule REQUIREMENT) and low vague-term agreement are real and expected.

---

## Metrics

Per extraction:

| Metric | Definition |
|---|---|
| **Coverage (recall)** | (covered + 0.5 · partial) / gold rules |
| **Precision** | matched extracted rules / (all extracted rules − out of scope) |
| **F1** | of coverage and precision: the single headline score |
| **Conflict rate** | conflicting extracted rules / (all extracted rules − out of scope) |
| **Format validity** | share of rules with no format error |

Secondary: partial and conflict counts by dimension and error type; duplicate rate; out-of-scope count; fan-out flags; stage 3's field agreement.

## Reporting by the independent variables

- Each cell is the mean over the 9 handbook × topic pairs, with a bootstrap 95% interval.
- **Main table:** 13 extractor configurations (rows) × 3 modalities (columns), one table per headline metric.
- **Modality effects as paired differences** (same extractor, same handbook and topic):
  - Δ(no-images − full-corpus): what the images add;
  - Δ(no-handbook − full-corpus): how much comes from the model's prior knowledge rather than the handbook. No-handbook is in effect a baseline.
- **Thinking or reasoning effect:** each configuration splits into model × setting, and the paired configurations (on/off, low/high, medium/high) give the setting's effect within a model.

**Known bias, to state in the results:** every gold set was refined from the very Opus 5.5 full-corpus extraction that is scored as a contestant, so Opus full-corpus starts with an advantage in wording and grouping, and its score is best read as "how far the raw draft was from the reviewed gold set". Meaning-based, many-to-many matching reduces the advantage but does not remove it. Opus's no-images and no-handbook extractions were not used to build the gold sets.

## Validation (before the full run)

1. **Raw draft vs gold.** Run stage 2 on each scope's `00_raw_rules.json` (the Opus full-corpus contestant). If the prompts don't change after validation, these runs are those contestants' scores; if they do, the raw drafts are re-run with the frozen protocol like everything else. The error sets' entries are known meaning differences between draft and gold: the judge should flag them (its recall). The allow lists' entries are known non-differences: it should not flag them (its false positives). The splits and merges Part A made (e.g. MTO overtaking a0 M7) should come back as many-to-many matches.
2. **Stability.** Run about 5 extractions twice and compare labels.
3. **Agreement with the reference matches.** Run stage 2 on the 7 extractions in `evaluation_outputs\test_validation\` and compare, by script, its labels with the reference matches there (gold rule status, extracted rule status, `by` lists): agreement per label and Cohen's kappa. These cover small models and all three modalities, whose error types the Opus-based triage records never saw. No human step: the references were written by Claude (2026-12-05) and are fixed.

All three are automatic. They run once, before the protocol is frozen, to show the judge is reliable; the evaluation runs themselves have no validation step.

## Cost

Per call: about 8k gold tokens read from cache, 1–10k extraction tokens, and 2–5k output tokens, at Opus 5.5 prices ($4 / $20 per million input / output tokens, $0.20 cache reads).

- **Measured: $33.10 for the stage 2 run on 340 extractions** (batch, 32k cap; see Stage 2 § Full run).
- Estimated before the run: **$40–80 for all 351**, about half through the Message Batches API if `drbench` adds support for it (nothing here is time-critical).
- Validation adds 9 raw-draft calls plus ~5 repeats.
- A `--dry-run` on a few extractions measures the real cost before the full run. Exact commands and cost are shown for approval before any paid batch.

## File layout

```
error_check_pipelines/candidate/
  common.py            paths, extraction metadata, output folders, tolerant JSON loading      (built)
  check_format.py      stage 1                                                                (built)
  correct_format.py    stage 1b                                                               (built)
  run_format.py        stages 1 and 1b for many extractions, plus the summary                 (built)
  run_match.py         stage 2: batch (default) or --sync, grouped by gold set, caching       (built)
  field_agreement.py   stage 3                                                                (built)
  score.py             labels → metrics
  report.py            tables, paired differences, bootstrap intervals
  prompts/match/       system.md, task.md, schema.json                                        (built, to review)
gold_set/<handbook>/<topic>/scope_notes.md
evaluation_outputs/                        same folders as extraction_outputs/
  <provider>/<model>[/<mode>]/<stem>/      one folder per extraction file, e.g. google/gemma-4-31b-it/no-thinking/ca_parking_no-images_2026_12_02/
    1_format_report.md / .json             stage 1, on the extraction as written
    1b_format_corrected.json               stage 1b's copy, read by later stages
    1b_format_corrections.md / .json       stage 1b's log
    2_match.json / .md                     stage 2
    3_fields.md / .json                    stage 3
  format_summary.md / .csv                 all extractions: format validity by extractor × modality, errors by check
  fields_summary.md / .csv                 all extractions with a stage 2 match: field agreement by extractor × modality
runs/<time>-eval-match-<handbook>-<topic>/    requests, responses, meta.json, as in Part A
```

Run stages 1 and 1b: `python error_check_pipelines/candidate/run_format.py --all` (free, about a minute), or with extraction paths in place of `--all` for just those (no summary).

## Protocol freeze

Protocol **v1** = the format check and format correction script versions, the match prompts, the judge model and settings, the 9 `scope_notes.md`, the dimension and error-type lists, and the scoring rules, all hashed into each run's `meta.json`. Every extraction is evaluated once with it. The version changes only when **detection** changes (e.g. the meaning test is wrong), and then every extraction is re-run. Relabelling stored findings (e.g. new error types) does not need a re-run.

## Decisions

- **Partial credit:** 0.5, stated in the judge prompt with its definition.
- **The raw Opus drafts:** contestants, scored like every other extraction.
- **Format errors:** counted by stage 1, then corrected by stage 1b so no rule is lost before the semantic evaluation.
- **Atomic check:** not used (cost).

## Next steps

1. ~~The 9 `scope_notes.md`~~ (2026-12-06: the general rulings moved into `prompts\match\task.md`; each gold set keeps only its scope rulings, 5–7 items; to be reviewed as part of gold set construction).
2. ~~Format check and correction, run on all 351~~ (done 2026-12-05; see Stage 1 and Stage 1b).
3. Write the match prompts and `run_match.py`; dry-run on a few extractions to measure size and cost.
4. Validation (§Validation) on the raw drafts; adjust the prompts if needed, then freeze protocol v1.
5. ~~Full stage 2 run~~ (done 2026-12-07, $33.10; see Stage 2 § Full run). Next: `field_agreement.py --all` (free), validation step 3 against `test_validation`, then `score.py` and `report.py`.
