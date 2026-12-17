# Stage 2 judge mutation test (feedback item 26)

**Question.** Does the semantic-match judge catch controlled changes to a rule set, with the label its own
instructions call for, and leave alone changes that do not change meaning?

**Method** (2026-12-17). Three gold sets, one per handbook, together covering the three topics: TX overtaking
(58 rules), MTO turning (98), CA parking (64). For each, `make_mutants.py` builds four copies; each copy is judged
against the original, unmodified gold set as if it were an extraction, with the frozen stage 2 protocol (same
judge, prompts, gold sets and scope notes; `run_judge.py`). The gold sets are only read.

| Copy | Mutations (up to 3 rules each, no rule changed twice) | Label the judge's instructions call for |
|---|---|---|
| `v0_unmodified` | none | every gold rule covered |
| `v1_change_a` | remove a rule | missing |
| | inject a rule from another handbook's gold set, same topic | extracted rule extra, unless that handbook states an equivalent rule |
| | drop a condition (one AND-conjunct of WHEN) | partial (condition) |
| | add a condition | partial (condition) |
| | drop the exception (UNLESS) | partial (exception) |
| `v2_change_b` | MUST → SHOULD | partial (strength) |
| | MAY ONLY → MAY | partial (strength) |
| | MUST → MUST NOT | missing; extracted rule conflict |
| | drop a qualification of the actor ("DRIVER of a TRUCK" → "DRIVER") | partial (actor) |
| `v3_no_change` | paraphrase; rename vocabulary terms; move the condition into the action; split a rule into two; merge two rules into one | covered |

- The expected labels come from the judge prompt (`error_check_pipelines/candidate/prompts/match/task.md`) and were
  fixed before judging. Rules no mutation touched should stay covered.
- The extracted side has no notes (gold notes name other gold ids and restate conditions) and its rules are
  shuffled, so neither notes, ids nor order give a correspondence away. `run_judge.py` checks that no gold id
  appears in the extracted rules.
- Script mutations: remove, inject, drop a condition, drop the exception, the modal changes, the actor change, the
  condition move. New wording (added conditions, paraphrases, splits, merges, new vocabulary names) was written by
  GPT-6.2 Sol, a different model family from the judge (`generation/`), checked by script, and read by hand
  before judging. Targets are drawn with a fixed seed (26).
- Flagged before judging as possibly not changing meaning: TX PASS-GEN-04 (the dropped condition "passing" is
  implied by the actor PASSER), MTO TURN-SIG-09 (a left-turn green arrow implies a fully protected turn), MTO
  TURN-SIG-06 (the dropped qualification "turning left" is implied by the left-turn arrow), TX PASS-MARK-02 (with
  its condition dropped, the prohibition also contradicts PASS-MARK-01); injected rules with a possible equivalent
  in the target handbook: TX TURN-LT-04 and TURN-RT-02 into MTO, TX PARK-PAR-08 and MTO PARK-DOOR-04 into CA.

```
python evaluation_outputs/test_mutation/make_mutants.py     # mutants/ and generation/ (reuses saved generator answers)
python evaluation_outputs/test_mutation/run_judge.py        # judged/ (12 judge calls)
python evaluation_outputs/test_mutation/analyze.py          # results.json, disagreements.md (free)
```

## Results

Run folder `runs/20261217-133856-eval-match-mutation`: 12 judge calls, **$2.42**, none failed or hit the output cap.
Generator: 3 calls (`generation/`).

| Mutation | Expected label | Changed rules | Caught (not covered) | Expected label given | Right dimension |
|---|---|---:|---:|---:|---:|
| remove a rule | missing | 9 | 9 | 9 | |
| inject a rule from another handbook | extra | 9 | 9 | 4 | |
| drop a condition | partial (condition) | 9 | 8 | 8 | 8 |
| add a condition | partial (condition) | 9 | 9 | 9 | 9 |
| drop the exception | partial (exception) | 9 | 8 | 8 | 8 |
| MUST → SHOULD | partial (strength) | 9 | 9 | 9 | 9 |
| MAY ONLY → MAY | partial (strength) | 2 | 2 | 2 | 2 |
| MUST → MUST NOT | missing; extracted rule conflict | 9 | 9 | 9 | |
| drop an actor qualification | partial (actor) | 6 | 5 | 5 | 5 |
| **should change, total** | | **71** | **68** | **63** | **41 of 41 partials** |
| paraphrase | covered | 9 | | 9 | |
| rename vocabulary terms (rules using them) | covered | 25 | | 25 | |
| move the condition into the action | covered | 9 | | 9 | |
| split a rule into two | covered | 9 | | 9 | |
| merge two rules into one (gold rules) | covered | 12 | | 12 | |
| **should not change, total** | | **64** | | **64** | |
| rules no mutation touched (all 12 copies) | covered | 754 | | 754 | |

"Caught" for an injected rule means it was not labelled `match`. Every partial label the judge gave a mutated rule
names the right dimension.

- **Unmodified gold sets score 1.0:** coverage, precision and F1 are 1.0 for all three.
- **Meaning-preserving changes are not penalised:** all 64 paraphrased, renamed, moved, split or merged gold rules
  and all 754 untouched gold rules are covered; the 9 renamed vocabulary terms are all mapped back to the right
  gold term. One extracted rule (half of a split) is labelled `duplicate` (see below), so precision for MTO
  `v3_no_change` is 0.99.
- **Scores move as the oracle says:** per copy, the observed F1 is within 0.007 of the F1 the expected labels give
  (largest: CA `v1_change_a`, 0.924 observed vs 0.917 expected, because an injected rule is out of scope).
- **Strength changes are caught when isolated:** all 20 modal changes (MUST → SHOULD, MAY ONLY → MAY, MUST → MUST
  NOT) get the expected label. The misses in the raw-draft check (§5.4) were strength changes inside otherwise
  reworded rules; here the modal is the only difference, the easiest case.

### The 10 disagreements, read by hand (`disagreements.md`)

None is an error by the judge's own instructions. Six of the ten had been flagged before judging.

| Case | Judge | Reading |
|---|---|---|
| TX PASS-GEN-04, condition "passing" dropped | covered | meaning unchanged: the actor is the PASSER (flagged) |
| MTO TURN-SIG-06, "turning left" dropped from the actor | covered | meaning unchanged: the yellow arrow after a left-turn arrow applies only to left turns (flagged) |
| MTO TURN-RT-09, exception dropped | covered | meaning unchanged as a set: the untouched rule TURN-SIGN-03 states the exception (no right turn on red where a sign forbids it), and the judge cites both rules |
| TX PASS-MARK-02, condition dropped | gold rule partial (condition), as expected; extracted rule `conflict` | the broadened prohibition also contradicts PASS-MARK-01, and the instructions say a conflict outweighs a match (flagged) |
| MTO TURN-UT-06, split | gold rule covered, as expected; one half `duplicate` | the generator's second half repeats the first half's content, so the split is not clean |
| CA ← TX PARK-HWY-04, injected | out_of_scope | the CA scope notes put parking lights out of scope |
| CA ← MTO PARK-DOOR-04, injected | duplicate | CA PARK-EMER-08 states the same rule (exit away from traffic on a freeway) (flagged) |
| MTO ← TX TURN-LT-04, injected | duplicate | MTO TURN-LT-03 states it (wait for approaching traffic when turning left) (flagged) |
| MTO ← TX TURN-RT-02, injected | duplicate | MTO TURN-RT-03 states a more specific version (look ahead, left, right, left again) (flagged) |
| TX ← CA PASS-USER-06, injected | duplicate | TX PASS-USER-13 states it (do not share a lane with a motorcycle) |

So the 3 changes the judge did not catch are the 3 that turned out not to change meaning, and every injected rule
was kept out of precision's matches: 4 as extra, 4 as duplicates of an equivalent rule in the target handbook (the
cross-jurisdiction overlap of feedback item 8), 1 as out of scope.

**Limitations.** Mutants are gold rules with one change, in the gold set's own vocabulary and style, so they are
easier to judge than real extractions; the test measures whether the judge applies its instructions, not how hard
real cases are. Three gold sets, up to three rules per mutation, one judgement each.
