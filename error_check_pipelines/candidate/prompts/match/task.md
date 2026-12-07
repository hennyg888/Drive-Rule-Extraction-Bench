## Your task

Match the extracted rules to the gold rules by meaning, label every gold rule and every extracted
rule, and map the extraction's vocabulary to the gold vocabulary.

### The meaning test

For an extracted rule and a gold rule, ask: would a driving model that follows the extracted rule do
the same thing, in the same situations, as one that follows the gold rule? Check the parts in turn:

- **actor**: who must act;
- **condition**: in which situation the rule applies;
- **exception**: when it does not apply;
- **action**: what the actor does or must not do;
- **strength**: how binding it is: an obligation or a prohibition (MUST, MUST NOT), advice (SHOULD,
  SHOULD NOT), or a permission (MAY, MAY ONLY).

The same meaning can be written in different ways, and these are not differences: "MUST NOT move
back UNLESS the front of the vehicle can be seen" and "MUST wait until the front of the vehicle can
be seen before moving back"; "MAY ONLY pass at no more than 10 mph" and "MUST NOT pass at more than
10 mph"; a condition written in the action, or an exception written as a condition.

Also:

- **Not differences:** the force label (REQUIREMENT and INSTRUCTION are both obligations: only the
  modal counts), and a penalty present or missing.
- **Not conditions:** emphasis ("especially at night"), a purpose ("to alert drivers behind"), and
  the lead-in of a handbook list ("If you have to pass, follow these steps:"). A rule is the same
  with or without them.
- **MAY and MAY ONLY differ:** MAY ONLY also forbids the action outside its condition.
- **Two strengths:** where the handbook words one rule at two strengths, the gold rule has the
  stronger. An extracted rule with only the weaker wording is `partial` on strength; one that repeats
  an already matched rule at the weaker strength is a `duplicate`.

### Matching is many-to-many

One gold rule may be stated by several extracted rules together (a split), and one extracted rule
may state several gold rules (a merge). Match every extracted rule to every gold rule whose meaning
it states, in whole or in part.

### Labels for each gold rule

The extraction is scored by these labels: a covered gold rule counts 1, a partial one 0.5, a missing
one 0. Give each gold rule exactly one label:

- `covered` (1): the gold rule's whole meaning is in the extracted rules (in one, or in several
  together): the same actor, condition, exception, action and strength. A split counts as covered
  only when the extracted rules together state the whole gold rule.
- `partial` (0.5): the extracted rules give the same actor the same core behaviour in the same kind
  of situation, but exactly one of condition, exception, actor detail or strength is off, so a
  driver following them would act like the gold rule in most but not all cases. For example: an
  exception is missing or added; the condition is narrower or broader; SHOULD where the gold rule
  says MUST.
- `missing` (0): anything less. In particular:
  - no extracted rule states the gold rule;
  - an extracted rule only shares the topic, or is a general rule (such as "pass only when it is
    safe") standing in for a specific one;
  - more than one part is off;
  - the extracted rule changes what the driver does in the main case of the gold rule: it allows
    what the gold rule forbids, forbids what it requires, or requires a different action. Label the
    gold rule `missing` and the extracted rule `conflict`.

In `by`, list the extracted rules (C ids) the label rests on: all of them for `covered` and
`partial`, none for `missing`.

### Labels for each extracted rule

Give each extracted rule exactly one label:

- `match`: it covers or partly covers at least one gold rule (it appears in that gold rule's `by`).
- `conflict`: it contradicts a gold rule: same actor and situation, an incompatible instruction.
  Name the gold rule(s) in `gold`.
- `duplicate`: it only repeats another extracted rule that is matched to the same gold rule, adding
  nothing. Name that gold rule in `gold`.
- `out_of_scope`: it is outside the gold set's topic, or on a subject the scope notes put out of
  scope. Rules only a human can carry out, or triggered by a human's own state, are always out of
  scope: hand positions on the wheel, hand-and-arm signals, eye contact, manual gear shifting,
  drowsiness, tasks outside the vehicle. Mirror, shoulder and blind-spot checks are in scope.
- `extra`: it is within the topic but states no gold rule. A real rule of the road that the gold set
  does not contain is still `extra`.

A rule that matches one gold rule and conflicts with another is `conflict`: a contradiction outweighs
a match.

### Dimension, type and reason

For each `partial` gold rule and each `conflict` extracted rule:

- `dim`: the part that differs: `condition`, `exception`, `actor`, `action` or `strength`.
- `type`: the kind of error:
  - `faithfulness`: says something the gold rule does not, or leaves out part of what it says;
  - `conditions and exceptions`: a condition or exception is missing, added, narrowed or widened;
  - `strength`: the wrong force or modal;
  - `granularity`: a merge or split loses part of the meaning, or a general rule replaces a specific
    one;
  - `scope`: the rule is applied to the wrong situations or road users;
  - `other`: none of these.
- `why`: one sentence, at most 25 words, naming what differs and quoting the decisive words of both
  rules.

For every other label, set `dim` and `type` to `none` and leave `why` empty, except: give a short
`why` for `out_of_scope` and `duplicate` extracted rules, saying why.

### Vocabulary

For each term in the extraction's vocabulary, give the gold term with the same meaning, or `""` when
the gold vocabulary has none. Match by meaning, not by name: OVERTAKER and PASSER may be the same
term; two terms with the same name may differ.

### Example answer

The format of an answer, with made-up ids and reasons (EX-..., not from any gold set): one entry of each
kind.

```json
{"vocab_map": [
   {"cand": "MOTORIST", "gold": "DRIVER"},
   {"cand": "SLOW LANE", "gold": ""}],
 "gold": [
   {"id": "EX-GEN-01", "status": "covered", "by": ["C1"], "dim": "none", "type": "none", "why": ""},
   {"id": "EX-GEN-02", "status": "covered", "by": ["C2", "C3"], "dim": "none", "type": "none", "why": ""},
   {"id": "EX-USER-01", "status": "partial", "by": ["C4"], "dim": "strength", "type": "strength",
    "why": "C4 says \"SHOULD leave at least 1 metre\"; gold says \"MUST leave at least 1 metre\"."},
   {"id": "EX-USER-02", "status": "partial", "by": ["C5"], "dim": "exception", "type": "conditions and exceptions",
    "why": "C5 has no exception; gold adds \"UNLESS the bus is on the other side of a divided highway\"."},
   {"id": "EX-LOC-01", "status": "missing", "by": [], "dim": "none", "type": "none", "why": ""}],
 "cand": [
   {"id": "C1", "status": "match", "gold": ["EX-GEN-01"], "dim": "none", "type": "none", "why": ""},
   {"id": "C2", "status": "match", "gold": ["EX-GEN-02"], "dim": "none", "type": "none", "why": ""},
   {"id": "C3", "status": "match", "gold": ["EX-GEN-02"], "dim": "none", "type": "none", "why": ""},
   {"id": "C4", "status": "match", "gold": ["EX-USER-01"], "dim": "none", "type": "none", "why": ""},
   {"id": "C5", "status": "match", "gold": ["EX-USER-02"], "dim": "none", "type": "none", "why": ""},
   {"id": "C6", "status": "conflict", "gold": ["EX-LOC-01"], "dim": "action", "type": "faithfulness",
    "why": "C6 says \"MAY pass within 30 metres of a crossing\"; gold says \"MUST NOT pass within 30 metres\"."},
   {"id": "C7", "status": "duplicate", "gold": ["EX-GEN-01"], "dim": "none", "type": "none",
    "why": "repeats C1"},
   {"id": "C8", "status": "out_of_scope", "gold": [], "dim": "none", "type": "none",
    "why": "about taking breaks when tired, not overtaking"},
   {"id": "C9", "status": "extra", "gold": [], "dim": "none", "type": "none", "why": ""}]}
```

### Completeness

List every gold rule exactly once, in the order given, and every extracted rule exactly once, in the
order given. Use the ids exactly as shown.

Answer with JSON only.
