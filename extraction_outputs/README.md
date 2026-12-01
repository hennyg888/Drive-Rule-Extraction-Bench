# Candidate model runs: Ontario overtaking, Texas overtaking, turning and parking

This page records the candidate extraction runs. Six models were given a whole driver's handbook and
asked for its rules on one topic, with the same prompt as the Claude draft behind each gold set. The
local models ran with their model cards' sampling settings and seed 0. One result is stored per model,
mode, handbook and topic:

- **Ontario (MTO) overtaking:** 12 results. GPT-6.2 ran on 23 November 2026 and the local models on 29 November (Gemma with thinking on 23 November).
- **Texas (TX) overtaking, turning and parking:** 36 results, 12 per topic. GPT-6.2 ran on 28 November and the local models on 28, 29 and 30 November. Two local results are from a later seed (one from seed 1, one from seed 2), because seed 0 gave no usable answer.

## Summary

- **The hosted GPT-6.2 models cover the most.** On Ontario overtaking their rules cite 108 to 117 of the 126 handbook blocks the gold set cites. On Texas they cite 104 to 106 of 116 (overtaking), 101 to 106 of 110 (turning) and 77 to 80 of 80 (parking). The best local runs cite 32 on Ontario, then 67, 63 and 56 on Texas.
- **Qwen3.8-27B with thinking is the strongest local model** on every handbook and topic: 39 Ontario rules in 13.1 minutes, and 53 to 61 rules per Texas topic in 13 to 18 minutes.
- **The other local models find fewer rules:** 17 to 36 per topic for Muse Glimmer 30B and Gemma 4 31B, 5 to 21 for GLM-4.6V-Flash, and 12 to 40 for Qwen without thinking.
- **Thinking helped Qwen and Gemma** on every handbook and topic. Muse at reasoning high matched or beat reasoning low on Texas and was one block behind on Ontario. GLM was mixed.
- **Two runs with the cards' settings gave no usable answer at seed 0, so they were run again with the next seeds until one did.** GLM without thinking on Texas turning, which had run into its output limit, gave 10 rules at seed 1. Qwen without thinking on Texas parking answered with no rules at seeds 0 and 1, and with 40 rules at seed 2.
- **Cost:** the local runs have no fee. The OpenAI runs cost $3.82 for Ontario (4 runs) and $10.78 for Texas (12 runs).
- **Reproducibility:** repeat runs of the same Ontario request came out byte for byte the same, under greedy decoding and under Gemma's seeded sampling. Of the stored results, only Gemma with thinking on Ontario was repeated.

All numbers on this page are counts: how many rules, and which handbook blocks they cite. They do not
say whether a rule means the same as a gold rule. That comparison (Part B of
[`goldset_check_pipeline_plan.md`](../goldset_check_pipeline_plan.md)) is not built yet.

## What every run got

- **Handbook:** all pages in one request, with the images (JPEG, sent in their place in the text) and the table of contents. MTO has 30 pages, 414,664 characters of HTML and 245 images; TX has 21 pages, 347,553 characters and 203 images.
- **Prompt:** [`prompts/formal-rules`](../prompts/formal-rules) (`system.md`, `task.md`, `schema.json`), unchanged from the Claude draft runs. The topic is filled into `task.md`, so each topic has its own SHA-256: overtaking `3e330fa2b145…` (both handbooks), turning `630b20e56ea8…`, parking `a215f1b78c54…`.
- **Answer format:** one JSON object (scope, vocabulary, rules), enforced by the server with the JSON schema.
- **Topic:** overtaking, turning or parking, given with `--topic`.

## Models

| Model | Where it ran | Version | Parameters | Thinking switch |
|---|---|---|---:|---|
| GPT-6.2 Astra | OpenAI API | `gpt-6.2-astra` | not published | `reasoning_effort` (API default medium) |
| GPT-6.2 Sol | OpenAI API | `gpt-6.2-sol` | not published | `reasoning_effort` (API default medium) |
| Qwen3.8-27B | local | `Qwen/Qwen3.8-27B` at `37561816` | 27.78 B | `enable_thinking`, on by default at effort xhigh |
| Muse Glimmer 30B | local | `meta-models/Muse-Glimmer-30B` at `1297fd7d` | 29.78 B | `reasoning_strength`, default high |
| Gemma 4 31B | local | `google/gemma-4-31B-it` at `842da379` | 31.27 B | `enable_thinking`, off by default |
| GLM-4.6V-Flash | local | `zai-org/GLM-4.6V-Flash` at `411bb4d7` | 10.29 B | `enable_thinking`, on by default |

The local versions are Hugging Face repositories and the first eight characters of the pinned
revision; the full revision is in each preset in
[`drbench/models/models.yaml`](../drbench/models/models.yaml). Parameter counts are read from the
weight files.

## Ontario overtaking results

| Model and mode | Rules | Vocabulary terms | Blocks cited | Of these, in the gold set | Rules citing no gold block | Format errors |
|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra, effort high | 83 | 17 | 213 | 117 | 14 | 3 |
| GPT-6.2 Astra, effort medium | 59 | 12 | 162 | 116 | 5 | 6 |
| GPT-6.2 Sol, effort high | 75 | 12 | 175 | 115 | 12 | 12 |
| GPT-6.2 Sol, effort medium | 77 | 10 | 160 | 108 | 8 | 9 |
| Qwen3.8-27B, thinking | 39 | 12 | 36 | 32 | 2 | 9 |
| Gemma 4 31B, thinking | 30 | 6 | 24 | 20 | 4 | 2 |
| Muse Glimmer 30B, reasoning low | 22 | 5 | 18 | 18 | 0 | 7 |
| Qwen3.8-27B, no thinking | 25 | 3 | 17 | 17 | 0 | 5 |
| Muse Glimmer 30B, reasoning high | 23 | 5 | 18 | 17 | 1 | 13 |
| Gemma 4 31B, no thinking | 21 | 3 | 13 | 13 | 0 | 2 |
| GLM-4.6V-Flash, no thinking | 8 | 2 | 9 | 8 | 1 | 4 |
| GLM-4.6V-Flash, thinking | 7 | 2 | 8 | 4 | 4 | 12 |
| *Claude Opus 5.5 raw draft (14 Nov, for reference)* | 68 | 19 | 85 | 80 | 0 | 5 |
| *Gold set* | 77 | 22 | 126 | 126 | 0 | 0 |

- **Blocks cited** counts the distinct handbook blocks (ids such as `10.15`) in the `evidence` of the rules.
- **In the gold set** counts those that the gold set's rules also cite. The gold set cites 126.
- **Rules citing no gold block** are rules whose evidence lies wholly outside what the gold set uses. They are either off topic or rules the gold set left out; the counts cannot tell which.
- **Format errors** come from stage 1 of the gold-set check, [`check_format.py`](../error_check_pipelines/goldset/check_format.py).

### Rules by force

| Model and mode | Rules | Requirement | Instruction | Advice | Permission |
|---|---:|---:|---:|---:|---:|
| GPT-6.2 Astra, effort high | 83 | 23 | 50 | 5 | 5 |
| GPT-6.2 Astra, effort medium | 59 | 16 | 37 | 2 | 4 |
| GPT-6.2 Sol, effort high | 75 | 19 | 48 | 4 | 4 |
| GPT-6.2 Sol, effort medium | 77 | 22 | 44 | 7 | 4 |
| Qwen3.8-27B, thinking | 39 | 10 | 19 | 6 | 4 |
| Gemma 4 31B, thinking | 30 | 19 | 0 | 7 | 4 |
| Muse Glimmer 30B, reasoning low | 22 | 17 | 0 | 2 | 3 |
| Qwen3.8-27B, no thinking | 25 | 8 | 7 | 8 | 2 |
| Muse Glimmer 30B, reasoning high | 23 | 12 | 5 | 4 | 2 |
| Gemma 4 31B, no thinking | 21 | 11 | 6 | 2 | 2 |
| GLM-4.6V-Flash, no thinking | 8 | 2 | 3 | 2 | 1 |
| GLM-4.6V-Flash, thinking | 7 | 3 | 1 | 1 | 2 |
| *Claude Opus 5.5 raw draft (14 Nov, for reference)* | 68 | 13 | 43 | 9 | 3 |
| *Gold set* | 77 | 18 | 48 | 6 | 5 |

Gemma with thinking and Muse at reasoning low gave no rule the force `INSTRUCTION`, which is the largest class in the gold set.

### Rules by group

Each model chooses its own group codes, so the same code may not cover the same rules. The columns
are the gold set's groups: GEN general, PROC how to pass, NIGHT at night, LOC places, MARK lane
markings, SIGN signs, SIDE which side, USER particular road users, WX weather, BEING being passed,
TOW towing.

| Model and mode | GEN | PROC | NIGHT | LOC | MARK | SIGN | SIDE | USER | WX | BEING | TOW | Other groups |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Astra, effort high | 3 | 11 |  | 10 |  |  | 4 | 7 | 5 | 10 | 4 | LANE 7, BIKE 6, BUS 7, LIGHT 2, WORK 7 |
| GPT-6.2 Astra, effort medium | 2 | 6 |  | 8 | 2 |  | 10 | 20 | 3 | 5 | 3 | none |
| GPT-6.2 Sol, effort high |  | 12 |  | 14 | 2 |  | 4 | 18 |  | 8 | 4 | LANE 5, BUS 5, CAR 3 |
| GPT-6.2 Sol, effort medium | 2 | 6 |  | 6 | 2 |  | 4 | 12 |  | 4 | 5 | LANE 7, BIKE 7, BUS 4, TRAM 3, HAZ 15 |
| Qwen3.8-27B, thinking | 4 |  |  | 3 | 2 |  | 5 | 11 |  | 4 |  | HWY 5, CLIMB 3, WEAT 2 |
| Gemma 4 31B, thinking | 2 | 6 | 4 | 3 |  |  | 4 | 9 |  | 2 |  | none |
| Muse Glimmer 30B, reasoning low | 2 | 6 |  | 3 | 2 |  | 3 | 4 |  | 2 |  | none |
| Qwen3.8-27B, no thinking | 2 | 6 | 3 | 3 |  |  | 4 | 4 |  | 3 |  | none |
| Muse Glimmer 30B, reasoning high | 2 | 4 | 3 | 3 |  |  |  |  |  | 3 |  | CYCLIST 3, SHOULDER 2, RIGHT 1, STREETCAR 2 |
| Gemma 4 31B, no thinking | 2 | 4 | 3 | 3 |  |  | 4 | 2 |  | 3 |  | none |
| GLM-4.6V-Flash, no thinking |  | 3 |  |  |  |  | 2 | 2 |  | 1 |  | none |
| GLM-4.6V-Flash, thinking |  | 1 |  | 1 |  |  | 2 | 2 |  | 1 |  | none |
| *Claude Opus 5.5 raw draft (14 Nov, for reference)* | 6 | 7 | 4 | 7 | 2 | 5 | 3 | 21 | 3 | 6 | 4 | none |
| *Gold set* | 7 | 7 | 4 | 8 | 2 | 5 | 5 | 25 | 3 | 7 | 4 | none |

### Evidence by kind of block

Each cell counts citations, so a block cited by two rules counts twice.

| Model and mode | Text | Figure | Figure caption | Heading | No such block |
|---|---:|---:|---:|---:|---:|
| GPT-6.2 Astra, effort high | 255 | 50 | 15 | 16 | 0 |
| GPT-6.2 Astra, effort medium | 160 | 36 | 11 | 7 | 0 |
| GPT-6.2 Sol, effort high | 198 | 44 | 16 | 7 | 0 |
| GPT-6.2 Sol, effort medium | 182 | 42 | 14 | 4 | 0 |
| Qwen3.8-27B, thinking | 53 | 6 | 0 | 0 | 0 |
| Gemma 4 31B, thinking | 34 | 0 | 0 | 4 | 0 |
| Muse Glimmer 30B, reasoning low | 26 | 1 | 0 | 0 | 0 |
| Qwen3.8-27B, no thinking | 26 | 0 | 0 | 0 | 0 |
| Muse Glimmer 30B, reasoning high | 26 | 0 | 0 | 0 | 0 |
| Gemma 4 31B, no thinking | 23 | 0 | 0 | 0 | 0 |
| GLM-4.6V-Flash, no thinking | 10 | 0 | 0 | 0 | 0 |
| GLM-4.6V-Flash, thinking | 6 | 0 | 0 | 3 | 0 |

The GPT-6.2 models cite 36 to 50 figures per run. No local model cites more than 6, and six of the eight
cite none. No run cited a block id that does not exist.

### Format errors by check

Checks 1 (schema), 5 (evidence) and 6 (vague terms) found nothing in any result.

| Model and mode | Statement matches fields | Ids and numbering | Force and modal | Vocabulary | Lowercase vocab terms | Total |
|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra, effort high |  |  |  |  | 3 | 3 |
| GPT-6.2 Astra, effort medium |  |  |  | 2 | 4 | 6 |
| GPT-6.2 Sol, effort high |  |  |  |  | 12 | 12 |
| GPT-6.2 Sol, effort medium |  |  |  | 1 | 8 | 9 |
| Qwen3.8-27B, thinking | 3 |  |  |  | 6 | 9 |
| Gemma 4 31B, thinking |  |  |  | 2 |  | 2 |
| Muse Glimmer 30B, reasoning low |  | 4 |  | 2 | 1 | 7 |
| Qwen3.8-27B, no thinking | 3 |  | 1 | 1 |  | 5 |
| Muse Glimmer 30B, reasoning high |  | 7 |  | 5 | 1 | 13 |
| Gemma 4 31B, no thinking | 1 |  |  | 1 |  | 2 |
| GLM-4.6V-Flash, no thinking | 1 |  |  | 3 |  | 4 |
| GLM-4.6V-Flash, thinking | 4 | 3 |  | 5 |  | 12 |
| *Claude Opus 5.5 raw draft (14 Nov, for reference)* |  |  |  | 2 | 3 | 5 |
| *Gold set* |  |  |  |  |  | 0 |

## Texas results

One table per topic, sorted like the Ontario one. The columns are those of the Ontario table, plus
**figure citations**: how many times the rules cite a figure, so a figure cited by two rules counts twice.

### Overtaking

The gold set cites 116 blocks.

| Model and mode | Rules | Vocabulary terms | Blocks cited | Of these, in the gold set | Rules citing no gold block | Figure citations | Format errors |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Sol, effort medium | 70 | 9 | 169 | 106 | 11 | 33 | 23 |
| GPT-6.2 Sol, effort high | 67 | 8 | 159 | 105 | 10 | 37 | 36 |
| GPT-6.2 Astra, effort high | 66 | 9 | 161 | 104 | 6 | 30 | 9 |
| GPT-6.2 Astra, effort medium | 48 | 7 | 134 | 104 | 2 | 23 | 8 |
| Qwen3.8-27B, thinking | 58 | 7 | 74 | 67 | 2 | 13 | 14 |
| Gemma 4 31B, thinking | 31 | 6 | 33 | 31 | 2 | 0 | 5 |
| Muse Glimmer 30B, reasoning high | 28 | 5 | 28 | 27 | 0 | 0 | 4 |
| Muse Glimmer 30B, reasoning low | 30 | 5 | 28 | 27 | 1 | 0 | 6 |
| Gemma 4 31B, no thinking | 27 | 4 | 27 | 27 | 0 | 0 | 2 |
| Qwen3.8-27B, no thinking | 12 | 5 | 22 | 21 | 1 | 1 | 2 |
| GLM-4.6V-Flash, thinking | 12 | 3 | 10 | 10 | 0 | 0 | 5 |
| GLM-4.6V-Flash, no thinking | 6 | 2 | 12 | 5 | 1 | 2 | 2 |
| *Claude Opus 5.5 raw draft (for reference)* | 52 | 14 | 94 | 94 | 0 |  | 12 |
| *Gold set* | 58 | 16 | 116 | 116 | 0 |  | 0 |

### Turning

The gold set cites 110 blocks.

| Model and mode | Rules | Vocabulary terms | Blocks cited | Of these, in the gold set | Rules citing no gold block | Figure citations | Format errors |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra, effort high | 81 | 9 | 162 | 106 | 13 | 56 | 5 |
| GPT-6.2 Astra, effort medium | 77 | 9 | 157 | 106 | 13 | 54 | 48 |
| GPT-6.2 Sol, effort high | 108 | 9 | 184 | 106 | 29 | 69 | 20 |
| GPT-6.2 Sol, effort medium | 94 | 14 | 176 | 101 | 27 | 69 | 54 |
| Qwen3.8-27B, thinking | 61 | 15 | 69 | 63 | 7 | 23 | 1 |
| Muse Glimmer 30B, reasoning high | 35 | 1 | 31 | 31 | 0 | 0 | 1 |
| Gemma 4 31B, thinking | 30 | 5 | 29 | 29 | 0 | 0 | 29 |
| Gemma 4 31B, no thinking | 20 | 2 | 20 | 20 | 0 | 1 | 3 |
| Muse Glimmer 30B, reasoning low | 17 | 3 | 17 | 17 | 0 | 0 | 4 |
| GLM-4.6V-Flash, no thinking (seed 1) | 10 | 4 | 18 | 17 | 1 | 4 | 28 |
| Qwen3.8-27B, no thinking | 13 | 2 | 16 | 16 | 0 | 1 | 4 |
| GLM-4.6V-Flash, thinking | 5 | 3 | 14 | 14 | 0 | 3 | 14 |
| *Claude Opus 5.5 raw draft (for reference)* | 61 | 10 | 102 | 100 | 0 | 31 | 1 |
| *Gold set* | 66 | 10 | 110 | 110 | 0 |  | 0 |

### Parking

The gold set cites 80 blocks.

| Model and mode | Rules | Vocabulary terms | Blocks cited | Of these, in the gold set | Rules citing no gold block | Figure citations | Format errors |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Sol, effort high | 112 | 12 | 211 | 80 | 47 | 38 | 13 |
| GPT-6.2 Sol, effort medium | 82 | 4 | 128 | 80 | 17 | 20 | 5 |
| GPT-6.2 Astra, effort high | 73 | 9 | 102 | 78 | 12 | 18 | 1 |
| GPT-6.2 Astra, effort medium | 71 | 6 | 118 | 77 | 16 | 20 | 2 |
| Qwen3.8-27B, thinking | 53 | 3 | 61 | 56 | 2 | 7 | 4 |
| Qwen3.8-27B, no thinking (seed 2) | 40 | 2 | 45 | 42 | 3 | 4 | 1 |
| Gemma 4 31B, thinking | 36 | 16 | 41 | 38 | 3 | 3 | 3 |
| Gemma 4 31B, no thinking | 28 | 6 | 31 | 31 | 0 | 3 | 50 |
| GLM-4.6V-Flash, no thinking | 21 | 2 | 37 | 31 | 1 | 4 | 57 |
| Muse Glimmer 30B, reasoning high | 27 | 5 | 29 | 28 | 1 | 0 | 17 |
| Muse Glimmer 30B, reasoning low | 23 | 5 | 23 | 23 | 0 | 0 | 33 |
| GLM-4.6V-Flash, thinking | 15 | 10 | 3 | 0 | 15 | 0 | 53 |
| *Claude Opus 5.5 raw draft (for reference)* | 56 | 9 | 85 | 76 | 0 | 12 | 13 |
| *Gold set* | 61 | 9 | 80 | 80 | 0 |  | 0 |

### What the Texas counts show

- **GPT-6.2 cites nearly every gold block, and much more.** Its four runs cite 104 to 106 of the 116 gold blocks on overtaking, 101 to 106 of 110 on turning and 77 to 80 of 80 on parking. They also write the most rules that cite no gold block, up to 47 of Sol's 112 at effort high on parking.
- **Qwen3.8-27B with thinking is again the best local model:** 67, 63 and 56 gold blocks. It is also the only local model that cites figures often (13, 23 and 7 times).
- **Qwen without thinking is uneven:** 12 and 13 rules on overtaking and turning, but 40 on parking, whose 42 gold blocks put it second among the local models. That parking result is from seed 2: at seeds 0 and 1 the answer had no rules at all (34 and 32 tokens: the scope and two empty lists). Two test runs, kept only in `runs/`, put the empty answers down to the sampling rather than the card's `presence_penalty` of 1.5: with the card's sampling and no presence penalty the answer is still empty, and greedy decoding with the penalty gives 43 rules.
- **Thinking helped Gemma and Muse:** Gemma with thinking cites 31, 29 and 38 gold blocks against 27, 20 and 31 without; Muse at reasoning high cites 27, 31 and 28 against 27, 17 and 23 at low.
- **GLM-4.6V-Flash is the weakest:** 5 to 21 rules per topic. With thinking on parking, its 15 rules cite section headings (`8.2` "Do Not Park, Stop, or Stand a Vehicle", `8.13`, `8.21`) instead of the text under them, so none of its blocks is one the gold set cites, although the rules are on topic.
- **Figures:** the GPT-6.2 runs cite figures 18 to 69 times each; no local run more than 23.
- **Format errors:** nearly all of GPT-6.2's are check 8, a vocabulary term written in lowercase. The large local counts are check 3, group codes the format does not allow (Muse writes words such as `PROHIBIT` and `UNATTENDED`, GLM codes such as `NO-PARK` and `PROHIBITED-SITUATIONS`), and check 8 for Gemma without thinking on parking, which writes its own term VEHICLE in lowercase 45 times.
- **Forces:** Gemma with thinking again gave no rule the force `INSTRUCTION` on overtaking and parking, and neither did Muse on overtaking. Every parking rule of GLM with thinking is a `REQUIREMENT`.
- **The Claude overtaking draft** has no figure count because it has no `.meta.json`.

## Tokens, time and cost

### Ontario overtaking

| Model and mode | Input tokens | Output tokens | Of which reasoning | Output limit | Time | Cost |
|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra, effort high | 114,518 | 19,087 | 2,912 | 128,000 | 4.7 min | $1.68 |
| GPT-6.2 Astra, effort medium | 114,518 | 10,755 | 34 | 128,000 | 2.2 min | $1.35 |
| GPT-6.2 Sol, effort high | 114,518 | 18,526 | 2,924 | 128,000 | 3.8 min | $0.41 |
| GPT-6.2 Sol, effort medium | 114,518 | 14,757 | 357 | 128,000 | 2.8 min | $0.38 |
| Qwen3.8-27B, thinking | 132,489 | 33,005 | 24,894 | 100,000 | 13.1 min | no fee |
| Qwen3.8-27B, no thinking | 132,453 | 5,420 | 0 | 32,000 | 3.4 min | no fee |
| Muse Glimmer 30B, reasoning high | 114,242 | 13,167 | not reported | 75,000 | 9.1 min | no fee |
| Muse Glimmer 30B, reasoning low | 114,242 | 5,757 | not reported | 75,000 | 4.4 min | no fee |
| Gemma 4 31B, thinking | 180,754 | 9,827 | 3,274 | 58,000 | 8.6 min | no fee |
| Gemma 4 31B, no thinking | 180,756 | 4,529 | 0 | 32,000 | 5.6 min | no fee |
| GLM-4.6V-Flash, thinking | 114,015 | 3,818 | 2,351 | 16,900 | 1.5 min | no fee |
| GLM-4.6V-Flash, no thinking | 114,019 | 1,731 | 0 | 16,900 | 1.0 min | no fee |

- **Input tokens differ for the same request** because each model has its own tokenizer and its own cost per image. Gemma spends 280 tokens on every image, which is 68,600 of its 180,754.
- **Every run stopped by itself**, not at the output limit.
- **Muse's reasoning tokens** are not counted separately by the server.
- **GPT-6.2 barely reasoned.** At effort medium Astra spent 34 reasoning tokens and Sol 357; at high each spent about 2,900. Qwen spent 24,894.
- **Local runs** have no fee. The eight stored runs took 47 minutes in total on the four GPUs, and loading a model takes a few more minutes.
- **OpenAI costs** are the token counts times the list prices per million tokens: Sol $2 input and $10 output, Astra $8 and $40. They are not read from the bill.

### Texas

| Model and mode | Topic | Input tokens | Output tokens | Of which reasoning | Output limit | Time | Cost |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra, effort high | overtaking | 105,283 | 16,036 | 2,666 | 128,000 | 4.3 min | $1.48 |
| GPT-6.2 Astra, effort high | turning | 105,289 | 16,581 | 2,524 | 128,000 | 4.7 min | $1.51 |
| GPT-6.2 Astra, effort high | parking | 105,289 | 16,432 | 3,623 | 128,000 | 5.1 min | $1.50 |
| GPT-6.2 Astra, effort medium | overtaking | 105,283 | 8,226 | 18 | 128,000 | 1.8 min | $1.17 |
| GPT-6.2 Astra, effort medium | turning | 105,289 | 13,257 | 203 | 128,000 | 3.2 min | $1.37 |
| GPT-6.2 Astra, effort medium | parking | 105,289 | 11,337 | 24 | 128,000 | 2.3 min | $1.30 |
| GPT-6.2 Sol, effort high | overtaking | 105,283 | 21,045 | 4,676 | 128,000 | 4.0 min | $0.42 |
| GPT-6.2 Sol, effort high | turning | 105,289 | 23,317 | 2,974 | 128,000 | 4.4 min | $0.44 |
| GPT-6.2 Sol, effort high | parking | 105,289 | 26,272 | 3,916 | 128,000 | 4.9 min | $0.47 |
| GPT-6.2 Sol, effort medium | overtaking | 105,283 | 14,368 | 648 | 128,000 | 2.7 min | $0.35 |
| GPT-6.2 Sol, effort medium | turning | 105,289 | 17,880 | 352 | 128,000 | 3.4 min | $0.39 |
| GPT-6.2 Sol, effort medium | parking | 105,289 | 15,514 | 1,196 | 128,000 | 2.9 min | $0.37 |
| Qwen3.8-27B, thinking | overtaking | 121,686 | 46,650 | 34,306 | 100,000 | 17.8 min | no fee |
| Qwen3.8-27B, thinking | turning | 121,691 | 40,193 | 28,660 | 100,000 | 15.5 min | no fee |
| Qwen3.8-27B, thinking | parking | 121,692 | 32,972 | 22,293 | 100,000 | 12.9 min | no fee |
| Qwen3.8-27B, no thinking | overtaking | 121,650 | 2,617 | 0 | 32,000 | 2.2 min | no fee |
| Qwen3.8-27B, no thinking | turning | 121,655 | 2,130 | 0 | 32,000 | 2.2 min | no fee |
| Qwen3.8-27B, no thinking (seed 2) | parking | 121,656 | 5,982 | 0 | 32,000 | 3.5 min | no fee |
| Muse Glimmer 30B, reasoning high | overtaking | 104,912 | 11,088 | not reported | 75,000 | 7.1 min | no fee |
| Muse Glimmer 30B, reasoning high | turning | 104,918 | 15,591 | not reported | 75,000 | 10.0 min | no fee |
| Muse Glimmer 30B, reasoning high | parking | 104,918 | 11,571 | not reported | 75,000 | 7.3 min | no fee |
| Muse Glimmer 30B, reasoning low | overtaking | 104,912 | 9,375 | not reported | 75,000 | 6.0 min | no fee |
| Muse Glimmer 30B, reasoning low | turning | 104,918 | 4,795 | not reported | 75,000 | 3.6 min | no fee |
| Muse Glimmer 30B, reasoning low | parking | 104,918 | 5,312 | not reported | 75,000 | 3.8 min | no fee |
| Gemma 4 31B, thinking | overtaking | 159,605 | 10,017 | 3,328 | 58,000 | 8.0 min | no fee |
| Gemma 4 31B, thinking | turning | 159,612 | 8,397 | 2,152 | 58,000 | 7.1 min | no fee |
| Gemma 4 31B, thinking | parking | 159,612 | 11,140 | 4,486 | 58,000 | 8.7 min | no fee |
| Gemma 4 31B, no thinking | overtaking | 159,607 | 5,554 | 0 | 32,000 | 5.6 min | no fee |
| Gemma 4 31B, no thinking | turning | 159,614 | 4,089 | 0 | 32,000 | 4.8 min | no fee |
| Gemma 4 31B, no thinking | parking | 159,614 | 5,088 | 0 | 32,000 | 5.3 min | no fee |
| GLM-4.6V-Flash, thinking | overtaking | 105,989 | 3,707 | 1,499 | 16,900 | 1.3 min | no fee |
| GLM-4.6V-Flash, thinking | turning | 105,994 | 3,060 | 1,640 | 16,900 | 1.2 min | no fee |
| GLM-4.6V-Flash, thinking | parking | 105,995 | 5,962 | 2,703 | 16,900 | 1.7 min | no fee |
| GLM-4.6V-Flash, no thinking | overtaking | 105,993 | 1,434 | 0 | 16,900 | 1.0 min | no fee |
| GLM-4.6V-Flash, no thinking (seed 1) | turning | 105,998 | 2,664 | 0 | 16,900 | 1.2 min | no fee |
| GLM-4.6V-Flash, no thinking | parking | 105,999 | 4,646 | 0 | 16,900 | 1.5 min | no fee |

- **Input tokens** are lower than for Ontario because the Texas handbook is smaller. Gemma spends 280 tokens on each of the 203 images, 56,840 of its roughly 159,600.
- **Every stored run stopped by itself**, not at the output limit.
- **GPT-6.2 again barely reasoned:** 18 to 1,196 reasoning tokens at effort medium, 2,524 to 4,676 at high.
- **Local runs:** the 24 stored runs took 2.3 hours of generation in all; Qwen with thinking took the longest, 12.9 to 17.8 minutes a topic. The three runs without a usable answer (see below) took about 6 minutes more.
- **OpenAI costs:** the 12 runs cost $10.78, from $0.35 to $0.47 a run for Sol and $1.17 to $1.51 for Astra, at the list prices above.

## Inference details

### Local models (vLLM)

- **Machine:** 4 × NVIDIA RTX 4090 (24 GB each), AMD Threadripper PRO 3955WX, 123 GiB of RAM. The GPUs are shared with other users.
- **Software:** vLLM 0.32.0, PyTorch 2.13.0 with CUDA 13.2, Transformers 5.19.0.
- **Weights:** full precision (BF16), no quantized build.
- **Serving:** one model at a time, split over the four GPUs (`--tensor-parallel-size 4`), behind vLLM's OpenAI-compatible API on localhost.
- **Decoding:** each model card's sampling settings, with seed 0; seeded sampling still gives one answer per request (see the reproducibility checks). Where seed 0 gave no usable answer, the next seeds were tried with `--set seed=<n>` until one did (see [Runs that gave no stored result](#runs-that-gave-no-stored-result)). The settings:
  - Qwen3.8-27B with thinking: temperature 1.0, top_p 0.95, top_k 20, min_p 0.
  - Qwen3.8-27B without thinking: temperature 0.7, top_p 0.8, top_k 20, min_p 0, presence_penalty 1.5.
  - Muse Glimmer 30B, both strengths, and Gemma 4 31B, both modes: temperature 1.0, top_p 0.95, top_k 64.
  - GLM-4.6V-Flash, both modes: temperature 0.8, top_p 0.6, top_k 2, repetition_penalty 1.1.
- **Muse at reasoning low:** Muse has no way to turn reasoning off, so its lowest strength stands in for a no-thinking run.
- **Client wait:** most local presets wait up to 14,400 s for an answer and never send a request twice. With the SDK's default of 3,600 s, a Muse request that was still being answered was dropped and sent again, without the cache reset.
- **Settings needed for the same answer twice:** `--max-num-seqs 1`, `--no-enable-prefix-caching`, `--seed 0`, and a reset of vLLM's image-embedding cache before every request (`POST /reset_encoder_cache`, which needs `VLLM_SERVER_DEV_MODE=1`). Without the reset, two greedy Qwen runs gave 65 and 68 rules.

| Model | Context served | Reasoning parser | Note |
|---|---:|---|---|
| Qwen3.8-27B | 262,144 | `qwen3` | the model's full context |
| Muse Glimmer 30B | 196,608 | `muse_glimmer` | the card says 131,072; raised with `--hf-overrides` because input and output together were 132,096 |
| Gemma 4 31B | 240,000 | `gemma4` | the model's 262,144 does not fit beside the weights |
| GLM-4.6V-Flash | 131,072 | `glm45` | the model's full context |

The full start command of each server is the `serve` line of its preset, and is copied into every
run's `.meta.json`.

### OpenAI models

- **API:** Chat Completions, one request per run, with the `openai` Python SDK 3.41.0.
- **Settings:** `reasoning_effort` medium or high, `max_completion_tokens` 128,000, the JSON schema in strict mode.
- **No decoding control:** these models accept no temperature or top_p, so a repeat may differ.
- **Images:** sent as they are, at the API's default detail.

### Reproducibility checks

| Model, mode and decoding | Runs of the same request | Outcome |
|---|---|---|
| Qwen3.8-27B, thinking, greedy | 3, one after a server restart | identical |
| Qwen3.8-27B, no thinking, greedy | 2 | identical |
| Gemma 4 31B, thinking, card settings with seed 0 | 3 | identical |
| Gemma 4 31B, no thinking, greedy | 2 | identical |
| Muse Glimmer 30B, reasoning high, greedy | 2 | identical |
| GLM-4.6V-Flash, both modes, greedy | 2 each | identical |
| Every other stored result | 1 each | not checked |

All the checks were on Ontario overtaking. The greedy answers they compared are not stored; of the
stored results, only Gemma with thinking on Ontario was among them.

## Model size and memory

| Model | Parameters | Weights on disk | GPU memory after loading, per GPU | Left for the KV cache, per GPU | KV cache holds |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 27.78 B | 55.6 GB | 13.02 GiB | 8.19 GiB | 530,492 tokens |
| Muse Glimmer 30B | 29.78 B | 59.6 GB | 16.44 GiB | 4.44 GiB | 654,043 tokens |
| Gemma 4 31B | 31.27 B | 62.5 GB | 16.06 GiB | 5.90 GiB | 247,237 tokens |
| GLM-4.6V-Flash | 10.29 B | 20.6 GB | 5.03 GiB | 9.17 GiB | 480,912 tokens |

- **Source:** the memory figures are what vLLM logged at start. GPU memory was not sampled during the runs.
- **What `nvidia-smi` shows:** vLLM reserves 95% of every card at start (`--gpu-memory-utilization 0.95`, about 22.8 GiB of 24), so all four cards look nearly full for every model, also the small one.
- **The KV cache is the limit on context.** Gemma needs 6.15 GiB per GPU for its full 262,144 tokens and had 5.8, which is why it is served with 240,000.
- **Disk:** the four sets of weights take 198 GB.
- **The OpenAI models** are hosted, so their size and memory are not known.

## Runs that gave no stored result

- **GLM-4.6V-Flash, no thinking, Texas turning, seed 0:** it kept writing near-duplicate rules (98 rules, 52 of them different, mostly the same prohibition for left and for right turns) until the 16,900-token output limit. Seed 1 answered with 10 rules, and that result is the one shown.
- **Qwen3.8-27B, no thinking, Texas parking, seeds 0 and 1:** answers with no rules (see the Texas notes). Seed 2 answered with 40 rules, and that result is the one shown.
- **Gemma 4 31B at 262,144 context:** the server did not start (see the KV cache note above).
- **Muse Glimmer 30B at its stated 131,072 context:** the request did not fit.


## Where things are

In this folder, each result is at `<vendor>/<model>/<mode>/<handbook>_<topic>_<modality>_<date>.json`:

| Part | Values | Set with |
|---|---|---|
| `<handbook>` | `mto`, `ca`, `tx` | `--handbook` (`--region` for `no-handbook`) |
| `<topic>` | `overtaking`, `turning`, `parking` | `--topic` |
| `<modality>` | `full-corpus` (pages and images), `no-images` (pages with every figure removed), `no-handbook` (closed book, no pages) | `--prompt` `formal-rules`, `no-image-rules` or `no-handbook-rules` |
| `<date>` | `YYYY_MM_DD`, then `_2`, `_3` … for a second run that day | |

To read the choices back, split the name on `_`; new `.meta.json` files also record `handbook`, `topic` and `modality` (older ones lack `topic` and `modality`, which the name always has). The [main README](../README.md#handbook-topic-and-input-modality) explains the options.

The candidate results all use `formal-rules` with the full corpus. Below, each mode folder lists its
handbooks and topics; the file is `<handbook>_<topic>_full-corpus_<date>.json`, dated the day of the run.

```
anthropic/
  claude-opus-5.5/                 27 files: ca, mto and tx × overtaking, turning, parking × full-corpus,
                                   no-images, no-handbook (the full-corpus ones are the gold-set drafts)
google/
  gemma-4-31b-it/
    no-thinking/                   mto overtaking; tx overtaking, turning, parking
    thinking/                      mto overtaking; tx overtaking, turning, parking
meta/
  muse-glimmer-30b/
    reasoning-high/                mto overtaking; tx overtaking, turning, parking
    reasoning-low/                 mto overtaking; tx overtaking, turning, parking
openai/
  gpt-6.2-astra/
    reasoning-high/                mto overtaking; tx overtaking, turning, parking
    reasoning-medium/              mto overtaking; tx overtaking, turning, parking
  gpt-6.2-sol/
    reasoning-high/                mto overtaking; tx overtaking, turning, parking
    reasoning-medium/              mto overtaking; tx overtaking, turning, parking
qwen/
  qwen3.8-27b/
    no-thinking/                   mto overtaking; tx overtaking, turning, parking
    thinking-xhigh/                mto overtaking; tx overtaking, turning, parking
z-ai/
  glm-4.6v-flash/
    no-thinking/                   mto overtaking; tx overtaking, turning, parking
    thinking/                      mto overtaking; tx overtaking, turning, parking
```

- **`<handbook>_<topic>_<modality>_<date>.json`** is the model's answer.
- **`<...>.meta.json`** next to it records the preset, the model, every setting, the server's start command (local models), the prompt's SHA-256, the token counts, the time and the cost.
- **The Claude Opus 5.5 full-corpus files** are the raw drafts behind the gold sets, each identical to `gold_set/<handbook>/<topic>/00_raw_rules.json`. Its `no-images` and `no-handbook` files come from the `no-image-rules` and `no-handbook-rules` prompts. `tools/extract.sh` saves here (the preset's `folder` setting). The Texas overtaking draft has no `.meta.json`: its run folder is not in this copy of `runs/`.

Elsewhere:

- **Presets:** [`drbench/models/models.yaml`](../drbench/models/models.yaml), sections "OpenAI API" and "local vLLM". Its comments record what was measured for each model.
- **Full run folders:** `runs/<time>-<preset>-<handbook>…/` at the repository root (each `.meta.json` names its folder under `run`), with the request as text, the raw response, the reasoning text and `grounded.json`. `runs/` is not in git, so these exist only on the server the runs were made on.
- **Gold sets:** `gold_set/<handbook>/<topic>/gold_set.json`; these runs are counted against [`mto/overtaking`](../gold_set/mto/overtaking/gold_set.json), [`tx/overtaking`](../gold_set/tx/overtaking/gold_set.json), [`tx/turning`](../gold_set/tx/turning/gold_set.json) and [`tx/parking`](../gold_set/tx/parking/gold_set.json).
- **On the server, outside the repository:** weights in `~/hf`, vLLM in `~/qwen-trial/.venv`, server and run logs in `~/qwen-trial/logs/`.

To repeat a run and check it:

```
python tools/models.py serve local/qwen3.8-27b          # local models only; stop it when done
python tools/run_extraction.py --model local/qwen3.8-27b --handbook mto --topic overtaking --save-to extraction_outputs
python tools/run_extraction.py --model openai/gpt-6.2-sol --handbook mto --topic overtaking --save-to extraction_outputs/openai
python error_check_pipelines/goldset/check_format.py <answer.json> --handbook mto
```

The OpenAI presets name the model without a vendor, so they are saved with
`--save-to extraction_outputs/openai`. They need `OPENAI_API_KEY` in `.env`.

## Limits of these runs

- **Counts, not meaning.** See the note under the summary.
- **Four of the five gold sets.** California overtaking has a gold set and no candidate runs.
- **Thinking is not matched across models.** Qwen ran at its default effort, the GPT-6.2 models reasoned very little at either setting, and the Claude draft used effort medium. Muse at reasoning low still reasons, only less.
- **One seed.** Each local result is one sampled answer, from seed 0 or, in two cases where seed 0 gave no usable answer, seed 1 or 2. Another seed may give a better or worse one.
- **Single runs:** apart from the reproducibility checks above, every result was run once.
