"""Judge mutation test (feedback item 26): build mutated copies of a few gold sets.

Each copy is judged against its own, unmodified gold set as if it were an extraction, and the judge's labels
are compared with the labels the mutation should get under the judge's own instructions (the oracle,
prompts/match/task.md). The gold sets are only read.

Gold sets: one per handbook, together covering the three topics: tx overtaking, mto turning, ca parking.
Four variants per gold set; within a variant each mutation changes up to K rules, and no rule is changed twice.

  v0_unmodified  the gold set as it is (sanity check)                       -> every gold rule covered
  v1_change_a    remove a rule                                              -> missing
                 inject a rule from another handbook's gold set, same topic -> extra (unless that
                                                                               handbook states an equivalent rule)
                 drop a condition (one AND-conjunct of WHEN)                -> partial (condition)
                 add a condition                                            -> partial (condition)
                 drop the exception (UNLESS)                                -> partial (exception)
  v2_change_b    MUST -> SHOULD                                             -> partial (strength)
                 MAY ONLY -> MAY                                            -> partial (strength)
                 MUST -> MUST NOT                                           -> missing; the rule: conflict
                 drop a qualification of the actor                          -> partial (actor)
  v3_no_change   paraphrase a rule; rename vocabulary terms; move the condition into the action;
                 split a rule into two; merge two rules into one            -> covered

The extracted side carries no notes (gold notes name other gold ids and restate conditions), and its rules are
shuffled before the judge renumbers them C1..Cn, so neither notes, ids nor order give away a correspondence.

Mutations made by script: remove, inject, drop a condition, drop the exception, the modal changes, the actor
change, the condition move. Mutations that need new wording (the added condition, paraphrases, splits, merges,
new vocabulary names) are written by GPT-6.2 Sol, a different model family from the judge, in one request per
gold set; this script checks them, and they are read by hand before judging.

Writes, under evaluation_outputs/test_mutation/:
  mutants/<hb>_<topic>/<variant>.json         the "extraction": vocabulary and rules (judged by run_judge.py)
  mutants/<hb>_<topic>/<variant>.oracle.json  what each mutation did and the labels it should get
  generation/<hb>_<topic>.prompt.md / .json   the generator's request and answer (reused unless --regenerate)

  python evaluation_outputs/test_mutation/make_mutants.py [--regenerate]
"""
import argparse
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
from drbench.models import get_model  # noqa: E402
from drbench.run import parse_json  # noqa: E402

SETS = [("tx", "overtaking"), ("mto", "turning"), ("ca", "parking")]
HANDBOOKS = ("mto", "ca", "tx")
SEED = 26
K = 3
GENERATOR = "openrouter/gpt-6.2-sol"

# operator -> (expected gold label, expected partial dimension, expected label of the extracted rule)
EXPECT = {
    "unchanged":         ("covered", None, "match"),
    "remove":            ("missing", None, None),
    "inject":            (None, None, "extra"),
    "drop_condition":    ("partial", "condition", "match"),
    "add_condition":     ("partial", "condition", "match"),
    "drop_exception":    ("partial", "exception", "match"),
    "must_to_should":    ("partial", "strength", "match"),
    "mayonly_to_may":    ("partial", "strength", "match"),
    "must_to_mustnot":   ("missing", None, "conflict"),
    "drop_actor_qualification": ("partial", "actor", "match"),
    "paraphrase":        ("covered", None, "match"),
    "rename_vocabulary": ("covered", None, "match"),
    "move_condition":    ("covered", None, "match"),
    "split":             ("covered", None, "match"),
    "merge":             ("covered", None, "match"),
}
VARIANTS = {   # within a variant, mutations with few eligible rules choose first
    "v0_unmodified": [],
    "v1_change_a": ["inject", "drop_exception", "drop_condition", "add_condition", "remove"],
    "v2_change_b": ["mayonly_to_may", "drop_actor_qualification", "must_to_should", "must_to_mustnot"],
    "v3_no_change": ["merge", "split", "move_condition", "paraphrase", "rename_vocabulary"],
}
QUALIFIED_ACTOR = re.compile(r"^([A-Z][A-Z -]*?) (of|towing|turning) (.+)$")
CAPS = re.compile(r"\b[A-Z][A-Z-]+(?: [A-Z][A-Z-]+)*\b")
GRAMMAR = {"AND", "OR", "NOT"}


def load_gold(hb, topic):
    return json.load(open(os.path.join(ROOT, "gold_set", hb, topic, "gold_set.json"), encoding="utf-8"))


def statement(r):
    head = f"WHEN {r['when']}, the {r['actor']}" if r.get("when") else f"The {r['actor']}"
    tail = f", UNLESS {r['unless']}" if r.get("unless") else ""
    return f"{head} {r['modal']} {r['action']}{tail}."


def cand_rule(r, tid, **changes):
    out = {"id": tid, "when": r.get("when", ""), "actor": r["actor"], "modal": r["modal"],
           "action": r["action"], "unless": r.get("unless", "")}
    out.update(changes)
    out["statement"] = statement(out)
    out["note"] = ""
    return out


def caps_terms(text, vocab_terms):
    """The vocabulary terms (and their plurals) a text uses, longest first, plus any other capitalized words."""
    found = set()
    for m in CAPS.finditer(text or ""):
        w = m.group(0)
        if w in GRAMMAR:
            continue
        found.add(w)
    return found


def term_pattern(terms):
    alt = "|".join(re.escape(t) for t in sorted(terms, key=len, reverse=True))
    return re.compile(rf"(?<![A-Za-z-])({alt})(ES|S)?(?![A-Za-z-])")


def rename_text(text, pattern, mapping):
    return pattern.sub(lambda m: mapping.get(m.group(1), m.group(1)) + (m.group(2) or ""), text or "")


# ---------------------------------------------------------------- choosing targets

def eligible(op, r):
    when, action, modal = r.get("when", ""), r["action"], r["modal"]
    if op == "drop_condition":
        return " AND " in when and " OR " not in when and "(" not in when
    if op == "drop_exception":
        return bool(r.get("unless"))
    if op in ("must_to_should", "must_to_mustnot"):
        return modal == "MUST"
    if op == "mayonly_to_may":
        return modal == "MAY ONLY"
    if op == "drop_actor_qualification":
        return bool(QUALIFIED_ACTOR.match(r["actor"])) and "either" not in r["actor"]
    if op == "move_condition":
        return bool(when) and "," not in action and " and " not in action
    if op == "split":
        return modal in ("MUST", "MUST NOT", "SHOULD", "SHOULD NOT") and (
            (" OR " in when and " AND " not in when and "(" not in when) or "," in action or " and " in action)
    return op in ("remove", "add_condition", "paraphrase")


def merge_pairs(rules):
    groups = {}
    for r in rules:
        if r["modal"] in ("MUST", "MUST NOT", "SHOULD", "SHOULD NOT"):
            groups.setdefault((r["actor"], r.get("when", ""), r["modal"], r.get("unless", "")), []).append(r["id"])
    return [ids[:2] for ids in groups.values() if len(ids) > 1]


def choose(hb, topic, gold):
    """Targets of every mutation, per variant: deterministic (seeded)."""
    rules = gold["rules"]
    plan = {}
    for variant, ops in VARIANTS.items():
        rng = random.Random(f"{SEED}-{hb}-{topic}-{variant}")
        used, picks = set(), {}
        for op in ops:
            if op == "inject":
                pool = []
                for other in HANDBOOKS:
                    if other != hb:
                        pool += [(other, r["id"]) for r in load_gold(other, topic)["rules"]]
                picks[op] = rng.sample(pool, K)
            elif op == "merge":
                pairs = [p for p in merge_pairs(rules) if not used & set(p)]
                picks[op] = rng.sample(pairs, min(K, len(pairs)))
                used |= {i for p in picks[op] for i in p}
            elif op == "rename_vocabulary":
                counts = {v["term"]: sum(bool(term_pattern([v["term"]]).search(r["statement"])) for r in rules)
                          for v in gold["vocabulary"]}
                pool = sorted(t for t, n in counts.items() if 2 <= n <= 15)
                picks[op] = rng.sample(pool, min(K, len(pool)))
            else:
                pool = [r["id"] for r in rules if r["id"] not in used and eligible(op, r)]
                if op == "drop_actor_qualification":   # qualifications not restated in the condition first
                    pool.sort(key=lambda i: QUALIFIED_ACTOR.match(next(r for r in rules if r["id"] == i)["actor"]).group(2) == "turning")
                    picks[op] = pool[:K]
                else:
                    picks[op] = rng.sample(pool, min(K, len(pool)))
                used |= set(picks[op])
        plan[variant] = picks
    return plan


# ---------------------------------------------------------------- the generator (new wording)

GEN_SYSTEM = """You help test an evaluation judge for rules of the road. You rewrite rules exactly as asked, and
you never change what a rule means unless the task says so."""

GEN_TASK = """Below are a vocabulary and some rules from a rule set for a driver's handbook, topic: {topic}.
Each rule reads "WHEN <when>, the <ACTOR> <MODAL> <action>, UNLESS <unless>." Words in CAPITALS are vocabulary
terms. The actor and modal of every rule stay as they are; you only write the when, action and unless fields.

Do these tasks:

1. add_condition: for each listed rule, write one more condition that makes the rule apply in fewer situations:
   a realistic driving situation that the rule does not already require or imply, and that does not contradict
   it. Lowercase, a short phrase that fits after "WHEN <when> AND ...".
2. paraphrase: for each listed rule, reword when, action and unless so that the wording is clearly different
   but the meaning is exactly the same: no condition, exception or detail added, dropped, narrowed or widened.
3. split: for each listed rule, write two rules that together say exactly what it says (for example one per
   alternative condition, or one per part of a compound action), each with the same actor and modal.
4. merge: for each listed pair (same actor, condition, modal and exception), write one rule that says exactly
   what the two say together, with that actor and modal.
5. rename: for each listed vocabulary term, give a new name in CAPITALS with the same meaning, worded
   differently (for example PASSER -> OVERTAKING DRIVER). It must not be an existing term.

In tasks 1-4, keep every CAPITALIZED vocabulary term exactly as written (renaming is done separately), and use no
new CAPITALIZED words. Keep "AND" / "OR" in capitals only where they join conditions in "when". Leave "unless"
empty ("") when the rule has none.

<vocabulary>
{vocab}
</vocabulary>

<rules>
{rules}
</rules>

<tasks>
{tasks}
</tasks>

Answer with JSON only, in this form:
{{"add_condition": [{{"id": "...", "condition": "..."}}],
 "paraphrase": [{{"id": "...", "when": "...", "action": "...", "unless": "..."}}],
 "split": [{{"id": "...", "rules": [{{"when": "...", "action": "...", "unless": "..."}}, {{"when": "...", "action": "...", "unless": "..."}}]}}],
 "merge": [{{"ids": ["...", "..."], "when": "...", "action": "...", "unless": "..."}}],
 "rename": [{{"term": "...", "new": "..."}}]}}
"""


def generation_tasks(plan):
    v1, v3 = plan["v1_change_a"], plan["v3_no_change"]
    return {"add_condition": v1["add_condition"], "paraphrase": v3["paraphrase"], "split": v3["split"],
            "merge": v3["merge"], "rename": v3["rename_vocabulary"]}


def generate(hb, topic, gold, tasks, regenerate):
    gen_dir = os.path.join(HERE, "generation")
    os.makedirs(gen_dir, exist_ok=True)
    path = os.path.join(gen_dir, f"{hb}_{topic}.json")
    if os.path.exists(path) and not regenerate:
        saved = json.load(open(path, encoding="utf-8"))
        if saved["tasks"] != json.loads(json.dumps(tasks)):
            raise SystemExit(f"{path}: saved tasks differ from this run's targets; use --regenerate")
        return saved["answer"]
    by_id = {r["id"]: r for r in gold["rules"]}
    ids = sorted({i for k in ("add_condition", "paraphrase", "split") for i in tasks[k]} |
                 {i for p in tasks["merge"] for i in p}, key=list(by_id).index)
    rules = "\n".join(f"{i}: when: {by_id[i]['when']} | actor: {by_id[i]['actor']} | modal: {by_id[i]['modal']} | "
                      f"action: {by_id[i]['action']} | unless: {by_id[i].get('unless', '')}" for i in ids)
    vocab = "\n".join(f"{v['term']}: {v['definition']}" for v in gold["vocabulary"])
    task_lines = "\n".join(f"{k}: {json.dumps(v)}" for k, v in tasks.items())
    prompt = GEN_TASK.format(topic=topic, vocab=vocab, rules=rules, tasks=task_lines)
    open(os.path.join(gen_dir, f"{hb}_{topic}.prompt.md"), "w", encoding="utf-8").write(
        f"# system\n\n{GEN_SYSTEM}\n\n# user\n\n{prompt}")
    model = get_model(GENERATOR)
    r = model.complete(prompt, system=GEN_SYSTEM)
    answer = parse_json(r.text)
    if not isinstance(answer, dict):
        raise SystemExit(f"{hb} {topic}: the generator's answer is not JSON:\n{r.text[:2000]}")
    json.dump({"generator": GENERATOR, "model": r.model, "usage": r.usage, "tasks": tasks, "answer": answer,
               "text": r.text}, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return answer


def check_generation(gold, tasks, ans):
    """Script checks on the generator's answer; returns a list of problems."""
    terms = {v["term"] for v in gold["vocabulary"]}
    pat = term_pattern(terms)
    by_id = {r["id"]: r for r in gold["rules"]}
    problems = []

    def unknown_caps(text, where):
        stripped = pat.sub("", text or "")
        bad = [w for w in caps_terms(stripped, terms) if w not in GRAMMAR]
        if bad:
            problems.append(f"{where}: capitalized words not in the vocabulary: {bad}")

    def vocab_used(text):
        return {m.group(1) for m in pat.finditer(text or "")}

    got = {x["id"]: x for x in ans.get("add_condition", [])}
    for i in tasks["add_condition"]:
        if not (got.get(i) or {}).get("condition"):
            problems.append(f"add_condition {i}: missing")
        else:
            unknown_caps(got[i]["condition"], f"add_condition {i}")
    got = {x["id"]: x for x in ans.get("paraphrase", [])}
    for i in tasks["paraphrase"]:
        x, r = got.get(i), by_id[i]
        if not x:
            problems.append(f"paraphrase {i}: missing")
            continue
        for f in ("when", "action", "unless"):
            unknown_caps(x.get(f), f"paraphrase {i}.{f}")
            if bool((x.get(f) or "").strip()) != bool((r.get(f) or "").strip()):
                problems.append(f"paraphrase {i}.{f}: empty in one and not the other")
        if vocab_used(" ".join(x.get(f, "") for f in ("when", "action", "unless"))) != \
                vocab_used(" ".join(r.get(f, "") for f in ("when", "action", "unless"))):
            problems.append(f"paraphrase {i}: uses different vocabulary terms")
        if all((x.get(f) or "") == (r.get(f) or "") for f in ("when", "action", "unless")):
            problems.append(f"paraphrase {i}: unchanged")
    got = {x["id"]: x for x in ans.get("split", [])}
    for i in tasks["split"]:
        x = got.get(i)
        if not x or len(x.get("rules", [])) != 2 or not all(p.get("action") for p in x["rules"]):
            problems.append(f"split {i}: not two rules with actions")
            continue
        for k, p in enumerate(x["rules"]):
            for f in ("when", "action", "unless"):
                unknown_caps(p.get(f), f"split {i}#{k + 1}.{f}")
    got = {tuple(x.get("ids", [])): x for x in ans.get("merge", [])}
    for pair in tasks["merge"]:
        x = got.get(tuple(pair))
        if not x or not x.get("action"):
            problems.append(f"merge {pair}: missing")
            continue
        for f in ("when", "action", "unless"):
            unknown_caps(x.get(f), f"merge {pair}.{f}")
    got = {x["term"]: x.get("new", "") for x in ans.get("rename", [])}
    for t in tasks["rename"]:
        new = got.get(t, "")
        if not new or new != new.upper() or new in terms or new == t:
            problems.append(f"rename {t}: bad new name {new!r}")
    if len(set(got.values())) != len(got):
        problems.append("rename: two terms get the same new name")
    return problems


# ---------------------------------------------------------------- building the variants

def build(hb, topic, gold, plan, ans):
    by_id = {r["id"]: r for r in gold["rules"]}
    order = [r["id"] for r in gold["rules"]]
    out = {}
    for variant, picks in plan.items():
        vocab = [dict(v) for v in gold["vocabulary"]]
        op_of = {}                       # gold id -> operator
        for op, targets in picks.items():
            if op in ("inject", "rename_vocabulary"):
                continue
            for t in targets:
                for i in (t if isinstance(t, list) else [t]):
                    op_of[i] = op
        cands, cand_ops = [], []         # extracted rules, and (tracking id, op, sources) for the oracle
        done_merge = set()
        for i in order:
            r, op = by_id[i], op_of.get(i, "unchanged")
            if op == "remove":
                continue
            if op == "drop_condition":
                parts = r["when"].split(" AND ")
                k = random.Random(f"{SEED}-{i}").randrange(len(parts))
                c = cand_rule(r, i, when=" AND ".join(parts[:k] + parts[k + 1:]))
            elif op == "add_condition":
                extra = next(x["condition"] for x in ans["add_condition"] if x["id"] == i)
                c = cand_rule(r, i, when=f"{r['when']} AND {extra}")
            elif op == "drop_exception":
                c = cand_rule(r, i, unless="")
            elif op == "must_to_should":
                c = cand_rule(r, i, modal="SHOULD")
            elif op == "must_to_mustnot":
                c = cand_rule(r, i, modal="MUST NOT")
            elif op == "mayonly_to_may":
                c = cand_rule(r, i, modal="MAY")
            elif op == "drop_actor_qualification":
                c = cand_rule(r, i, actor=QUALIFIED_ACTOR.match(r["actor"]).group(1))
            elif op == "move_condition":
                prose = r["when"].replace(" AND ", " and ").replace(" OR ", " or ")
                c = cand_rule(r, i, when="", action=f"{r['action']} when {prose}")
            elif op == "paraphrase":
                x = next(x for x in ans["paraphrase"] if x["id"] == i)
                c = cand_rule(r, i, when=x["when"], action=x["action"], unless=x.get("unless", ""))
            elif op == "split":
                x = next(x for x in ans["split"] if x["id"] == i)
                for k, p in enumerate(x["rules"], 1):
                    cands.append(cand_rule(r, f"{i}#split{k}", when=p["when"], action=p["action"], unless=p.get("unless", "")))
                    cand_ops.append((f"{i}#split{k}", op, [i]))
                continue
            elif op == "merge":
                pair = next(p for p in picks["merge"] if i in p)
                if tuple(pair) in done_merge:
                    continue
                done_merge.add(tuple(pair))
                x = next(x for x in ans["merge"] if x["ids"] == pair)
                c = cand_rule(r, "+".join(pair), when=x["when"], action=x["action"], unless=x.get("unless", ""))
                cands.append(c)
                cand_ops.append((c["id"], op, list(pair)))
                continue
            else:
                c = cand_rule(r, i)
            cands.append(c)
            cand_ops.append((c["id"], op, [i]))
        for other, j in picks.get("inject", []):
            og = load_gold(other, topic)
            r = next(x for x in og["rules"] if x["id"] == j)
            tid = f"INJECT:{other}:{j}"
            cands.append(cand_rule(r, tid))
            cand_ops.append((tid, "inject", []))
            have = {v["term"] for v in vocab}
            opat = term_pattern([v["term"] for v in og["vocabulary"]])
            for m in opat.finditer(r["statement"]):
                v = next(v for v in og["vocabulary"] if v["term"] == m.group(1))
                if v["term"] not in have:
                    vocab.append(dict(v))
                    have.add(v["term"])
        renamed = set()
        if picks.get("rename_vocabulary"):
            mapping = {x["term"]: x["new"] for x in ans["rename"] if x["term"] in picks["rename_vocabulary"]}
            pat = term_pattern([v["term"] for v in vocab])
            for c in cands:
                before = c["statement"]
                for f in ("when", "actor", "action", "unless"):
                    c[f] = rename_text(c[f], pat, mapping)
                c["statement"] = statement(c)
                if c["statement"] != before:
                    renamed.add(c["id"])
            for v in vocab:
                v["definition"] = rename_text(v["definition"], pat, mapping)
                v["term"] = mapping.get(v["term"], v["term"])
        # shuffle: the judge numbers the rules C1..Cn in this order
        idx = list(range(len(cands)))
        random.Random(f"{SEED}-{hb}-{topic}-{variant}-order").shuffle(idx)
        cands = [cands[k] for k in idx]
        cand_ops = [cand_ops[k] for k in idx]
        gold_oracle = []
        for i in order:
            op = op_of.get(i, "unchanged")
            if op == "unchanged" and any(i in s and t in renamed for t, o, s in cand_ops):
                op = "rename_vocabulary"
            exp, dim, _ = EXPECT[op]
            gold_oracle.append({"id": i, "op": op, "expect": exp, "dim": dim})
        cand_oracle = []
        for k, (tid, op, sources) in enumerate(cand_ops, 1):
            if op == "unchanged" and tid in renamed:
                op = "rename_vocabulary"
            cand_oracle.append({"pos": f"C{k}", "id": tid, "op": op, "expect": EXPECT[op][2], "sources": sources})
        out[variant] = ({"vocabulary": vocab, "rules": cands},
                        {"gold_set": f"{hb}/{topic}", "variant": variant, "seed": SEED, "k": K, "targets": picks,
                         "gold": gold_oracle, "cand": cand_oracle})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--regenerate", action="store_true", help="ask the generator again instead of reusing its saved answer")
    a = ap.parse_args()
    for hb, topic in SETS:
        gold = load_gold(hb, topic)
        plan = choose(hb, topic, gold)
        tasks = generation_tasks(plan)
        ans = generate(hb, topic, gold, tasks, a.regenerate)
        problems = check_generation(gold, tasks, ans)
        if problems:
            print(f"{hb} {topic}: generator answer has problems:\n  " + "\n  ".join(problems))
            raise SystemExit(1)
        folder = os.path.join(HERE, "mutants", f"{hb}_{topic}")
        os.makedirs(folder, exist_ok=True)
        for variant, (cand, oracle) in build(hb, topic, gold, plan, ans).items():
            json.dump(cand, open(os.path.join(folder, f"{variant}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            json.dump(oracle, open(os.path.join(folder, f"{variant}.oracle.json"), "w", encoding="utf-8"),
                      ensure_ascii=False, indent=1)
            ops = {}
            for g in oracle["gold"]:
                ops[g["op"]] = ops.get(g["op"], 0) + 1
            inj = sum(c["op"] == "inject" for c in oracle["cand"])
            print(f"{hb}_{topic}/{variant}: {len(cand['rules'])} rules; gold ops {ops}" + (f"; injected {inj}" if inj else ""))


if __name__ == "__main__":
    main()
