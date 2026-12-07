"""Stage 1 of the candidate check pipeline: format check (see candidate_check_pipeline_plan.md).

Mechanical checks only, no LLM, on the extraction exactly as written. Based on
error_check_pipelines/goldset/check_format.py, without its vocabulary checks (undefined capitalized
terms, unused entries, terms in lowercase): those are about wording, not format, and stage 2 matches
rules by meaning.

  1. JSON         the file parses as JSON
  2. Schema       it matches the schema of the prompt it was extracted with (from its .meta.json:
                  formal-rules, no-image-rules or no-handbook-rules; the no-handbook schema has a
                  `region` field and no `evidence`)
  3. Statement    `statement` is exactly the fields filled into the grammar
  4. Ids          id = topic-group-number; one topic; group codes of 2-5 capital letters; ids unique;
                  groups contiguous; numbers 01, 02, ... in order within each group
  5. Force/modal  the force allows the modal
  6. Evidence     every rule has evidence; every cited id exists in the corpus; no id cited twice
                  (N/A when the prompt's schema has no evidence, i.e. no-handbook)
  7. Vague terms  every vague term appears word for word in its statement

The checks never refuse input: when the file doesn't parse, checks 2-7 run on what can be recovered
from it (common.load_tolerant), and the report says so.

Writes, in evaluation_outputs/<extractor>/<stem>/:
  1_format_report.md    readable report
  1_format_report.json  the same, for scoring and summaries

Usage:
  python error_check_pipelines/candidate/check_format.py <extraction.json> ... | --all
"""
import argparse
import datetime
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

FORCE_MODALS = {
    "REQUIREMENT": {"MUST", "MUST NOT"},
    "INSTRUCTION": {"MUST", "MUST NOT"},
    "ADVICE": {"SHOULD", "SHOULD NOT"},
    "PERMISSION": {"MAY", "MAY ONLY"},
}
CHECKS = ["1. JSON", "2. Schema", "3. Statement", "4. Ids", "5. Force/modal", "6. Evidence", "7. Vague terms"]
CHECK_TITLES = {
    "1. JSON": "the file parses as JSON",
    "2. Schema": "matches the prompt's schema",
    "3. Statement": "statement is the fields filled into the grammar",
    "4. Ids": "ids and numbering",
    "5. Force/modal": "the force allows the modal",
    "6. Evidence": "every rule cites existing corpus ids",
    "7. Vague terms": "vague terms appear in the statement",
}


def _s(r, k):
    v = r.get(k, "")
    return v if isinstance(v, str) else ""


def word_diff(a, b, limit=3):
    """A short description of where two sentences differ, word by word: fields → statement."""
    import difflib
    wa, wb = a.split(), b.split()
    parts = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        x, y = " ".join(wa[i1:i2]), " ".join(wb[j1:j2])
        parts.append(f"added «{y}»" if op == "insert" else f"dropped «{x}»" if op == "delete" else f"«{x}» → «{y}»")
    more = f"; … ({len(parts) - limit} more)" if len(parts) > limit else ""
    return "; ".join(parts[:limit]) + more if parts else "whitespace only"


def grammar_statement(r):
    exp = f"WHEN {_s(r, 'when')}, the {_s(r, 'actor')} {_s(r, 'modal')} {_s(r, 'action')}"
    if _s(r, "unless"):
        exp += f", UNLESS {_s(r, 'unless')}"
    return exp + "."


def check(data, schema, ids):
    """Returns {check: {"applicable": bool, "problems": [{"rule": index or None, "message": str}]}}
    for checks 2-7. `rule` is the rule's index in `rules`, or None for a problem of the whole set."""
    out = {c: {"applicable": True, "problems": []} for c in CHECKS[1:]}

    def add(c, rule, msg, **extra):
        out[c]["problems"].append({"rule": rule, "message": msg, **extra})

    # 2. schema
    import jsonschema
    for e in sorted(jsonschema.Draft7Validator(schema).iter_errors(data), key=lambda e: [str(p) for p in e.path]):
        path = list(e.path)
        rule = path[1] if len(path) >= 2 and path[0] == "rules" and isinstance(path[1], int) else None
        where = "/".join(str(p) for p in (path[2:] if rule is not None else path)) or "(top level)"
        if e.validator == "required":
            msg = f"missing field {e.message.split(' is a required')[0]}"
        elif e.validator == "additionalProperties":
            msg = f"extra field(s): {e.message.split('(')[1].split(' was')[0].split(' were')[0]}" if "(" in e.message else e.message
        elif e.validator == "enum":
            msg = f"{where}: {json.dumps(e.instance)} is not one of {', '.join(e.validator_value)}"
        elif e.validator == "type":
            msg = f"{where}: expected {e.validator_value}, got {type(e.instance).__name__}"
        else:
            msg = f"{where}: {e.message}"
        if e.validator in ("required", "additionalProperties") and where != "(top level)":
            msg = f"{where}: {msg}"
        add("2. Schema", rule, msg)

    rules = data.get("rules", []) if isinstance(data, dict) else []
    rules = rules if isinstance(rules, list) else []
    vocab = data.get("vocabulary", []) if isinstance(data, dict) else []
    vocab = vocab if isinstance(vocab, list) else []
    R = [(i, r) for i, r in enumerate(rules) if isinstance(r, dict)]

    # 3. statement
    for i, r in R:
        exp = grammar_statement(r)
        if exp != _s(r, "statement"):
            add("3. Statement", i, "statement differs from the fields filled into the grammar",
                expected=exp, actual=_s(r, "statement"), difference=word_diff(exp, _s(r, "statement")))

    # 4. ids and numbering
    c = "4. Ids"
    topics = Counter(_s(r, "topic") for _, r in R)
    if len(topics) > 1:
        add(c, None, "more than one topic: " + ", ".join(f"{t or '(empty)'} ({n} rules)" for t, n in topics.most_common()))
    by_id = defaultdict(list)
    for i, r in R:
        by_id[_s(r, "id")].append(i)
    for rid, idx in by_id.items():
        if len(idx) > 1:
            for i in idx:
                add(c, i, f"id {rid or '(empty)'} is used by {len(idx)} rules")
    order, nums = [], defaultdict(list)
    for i, r in R:
        rid, grp, num = _s(r, "id"), _s(r, "group"), _s(r, "number")
        if rid != f"{_s(r, 'topic')}-{grp}-{num}":
            add(c, i, f"id is not topic-group-number ({_s(r, 'topic')}-{grp}-{num})")
        if not re.fullmatch(r"[A-Z]{2,5}", grp):
            add(c, i, f"group code {grp!r} is not 2-5 capital letters")
        if not order or order[-1] != grp:
            order.append(grp)
        nums[grp].append(num)
    for grp, n in Counter(order).items():
        if n > 1:
            add(c, None, f"group {grp} is split into {n} separate runs (groups must be contiguous)")
    for grp, got in nums.items():
        want = [f"{k:02d}" for k in range(1, len(got) + 1)]
        if got != want:
            add(c, None, f"group {grp}: numbers {', '.join(got)} (expected {', '.join(want)})")

    # 5. force and modal
    for i, r in R:
        f, m = _s(r, "force"), _s(r, "modal")
        if f in FORCE_MODALS and m not in FORCE_MODALS[f]:
            add("5. Force/modal", i, f"force {f} does not allow modal {m or '(empty)'} "
                                     f"(allowed: {', '.join(sorted(FORCE_MODALS[f]))})")

    # 6. evidence (only when the prompt asks for it)
    c = "6. Evidence"
    rule_schema = schema.get("properties", {}).get("rules", {}).get("items", {})
    if "evidence" not in rule_schema.get("properties", {}):
        out[c]["applicable"] = False
    else:
        for i, r in R:
            ev = r.get("evidence")
            if not ev:
                add(c, i, "no evidence")
                continue
            ev = ev if isinstance(ev, list) else [ev]
            missing = [str(e) for e in ev if e not in ids]
            if missing:
                add(c, i, f"cited id(s) not in the corpus: {', '.join(missing)}")
            dup = [str(e) for e, n in Counter(map(str, ev)).items() if n > 1]
            if dup:
                add(c, i, f"cited more than once: {', '.join(dup)}")
        for v in vocab:
            if isinstance(v, dict) and isinstance(v.get("evidence"), list):
                missing = [str(e) for e in v["evidence"] if e not in ids]
                if missing:
                    add(c, None, f"vocabulary term {v.get('term', '?')}: cited id(s) not in the corpus: {', '.join(missing)}")

    # 7. vague terms
    for i, r in R:
        vts = r.get("vague_terms")
        for vt in vts if isinstance(vts, list) else []:
            t = vt.get("term", "") if isinstance(vt, dict) else (vt if isinstance(vt, str) else "")
            if t and t not in _s(r, "statement"):
                add("7. Vague terms", i, f"vague term {t!r} is not in the statement")
    return out


def run(path):
    """Check one extraction; write its reports; return the JSON report."""
    ex = common.Extraction(path)
    schema, schema_path = ex.schema()
    text = open(ex.path, encoding="utf-8").read()
    json_check = {"applicable": True, "problems": []}
    try:
        data, how = common.load_tolerant(text)
    except ValueError:
        data, how = {}, "nothing recovered"
    if how != "valid":
        try:
            json.loads(text)
        except ValueError as e:
            json_check["problems"].append({"rule": None, "message": f"not valid JSON ({e}); checks 2-7 ran on "
                                                                      f"the recovered part ({how})"})
    checks = {"1. JSON": json_check, **check(data, schema, common.corpus_ids(ex.handbook))}

    rules = data.get("rules", []) if isinstance(data, dict) else []
    rules = rules if isinstance(rules, list) else []
    vocab = data.get("vocabulary", []) if isinstance(data, dict) else []

    def label(i):
        r = rules[i] if i is not None and i < len(rules) else None
        rid = r.get("id") if isinstance(r, dict) and isinstance(r.get("id"), str) and r.get("id") else None
        return f"{rid} (rule {i + 1})" if rid else f"rule {i + 1}"

    for c in checks.values():
        for p in c["problems"]:
            p["label"] = label(p["rule"]) if p["rule"] is not None else "(set)"
        c["errors"] = len(c["problems"])
        c["rules_affected"] = len({p["rule"] for p in c["problems"] if p["rule"] is not None})

    bad = {p["rule"] for c in checks.values() for p in c["problems"] if p["rule"] is not None}
    n = len(rules)
    report = {
        **ex.describe(),
        "schema": common.rel(schema_path),
        "parsed": not json_check["problems"],
        "rules": n,
        "vocabulary_terms": len(vocab) if isinstance(vocab, list) else 0,
        "errors": sum(c["errors"] for c in checks.values()),
        "rule_errors": sum(1 for c in checks.values() for p in c["problems"] if p["rule"] is not None),
        "set_errors": sum(1 for c in checks.values() for p in c["problems"] if p["rule"] is None),
        "rules_with_errors": len(bad),
        "format_validity": round((n - len(bad)) / n, 4) if n else 0.0,
        "checks": checks,
        "checked_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "script_sha256": common.sha256_of(os.path.abspath(__file__), os.path.join(os.path.dirname(__file__), "common.py")),
    }
    with open(ex.out("1_format_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1, ensure_ascii=False)
    with open(ex.out("1_format_report.md"), "w", encoding="utf-8") as f:
        f.write(markdown(report))
    return report


def _md(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def markdown(rep):
    n, bad = rep["rules"], rep["rules_with_errors"]
    mode = f" / {rep['mode']}" if rep["mode"] else ""
    lines = [
        f"# Format check: {rep['extraction'].split('/')[-1][:-5]}",
        "",
        "Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not "
        "checked here (it is wording, not format).",
        "",
        "| | |",
        "|---|---|",
        f"| Extraction | `{rep['extraction']}` |",
        f"| Extractor | {rep['provider']} / {rep['model']}{mode} |",
        f"| Handbook · topic · modality | {rep['handbook']} · {rep['topic']} · {rep['modality']} |",
        f"| Prompt (schema) | {rep['prompt']} (`{rep['schema']}`) |",
        f"| Rules · vocabulary terms | {n} · {rep['vocabulary_terms']} |",
        f"| **Format validity** | **{n - bad} of {n} rules without a format error ({100 * rep['format_validity']:.1f}%)** |",
        f"| Errors | {rep['errors']} ({rep['rule_errors']} in rules, {rep['set_errors']} in the set as a whole) |",
        f"| Checked | {rep['checked_at']} |",
        "",
        "## Summary",
        "",
        "| Check | What it tests | Errors | Rules affected | Result |",
        "|---|---|---:|---:|---|",
    ]
    for name, c in rep["checks"].items():
        if not c["applicable"]:
            lines.append(f"| {name} | {CHECK_TITLES[name]} | – | – | n/a |")
        else:
            res = "pass" if not c["errors"] else "**fail**"
            lines.append(f"| {name} | {CHECK_TITLES[name]} | {c['errors']} | {c['rules_affected']} | {res} |")
    failed = [(k, c) for k, c in rep["checks"].items() if c["applicable"] and c["errors"]]
    if not failed:
        lines += ["", "No format errors."]
    for name, c in failed:
        lines += ["", f"## {name}: {CHECK_TITLES[name]} ({c['errors']})", ""]
        if name == "3. Statement":
            for p in c["problems"]:
                lines += [f"- **{p['label']}**: {_md(p['difference'])}",
                          f"  - fields: `{p['expected']}`",
                          f"  - statement: `{p['actual']}`"]
            continue
        # the same message for several rules is listed once, with the rules it concerns
        groups = defaultdict(list)
        for p in c["problems"]:
            groups[p["message"]].append(p["label"])
        for msg, labels in groups.items():
            if labels == ["(set)"] or (len(labels) == 1):
                who = "" if labels[0] == "(set)" else f"**{labels[0]}**: "
                lines.append(f"- {who}{_md(msg)}")
            else:
                shown = ", ".join(labels[:12]) + (f", … ({len(labels) - 12} more)" if len(labels) > 12 else "")
                lines.append(f"- {_md(msg)}: {len(labels)} rules ({shown})")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("extractions", nargs="*", help="extraction JSON files under extraction_outputs/")
    ap.add_argument("--all", action="store_true", help="check every extraction under extraction_outputs/")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    paths = common.all_extractions() if a.all else a.extractions
    if not paths:
        ap.error("give extraction files or --all")
    for p in paths:
        rep = run(p)
        print(f"{rep['format_validity']:7.1%}  {rep['errors']:4d} errors  {rep['extraction']}")


if __name__ == "__main__":
    main()
