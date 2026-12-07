"""Stage 1b of the candidate check pipeline: format correction (see candidate_check_pipeline_plan.md).

Makes a copy of an extraction that the later stages can read, so that no rule is lost to the
semantic evaluation because of a format error. Format errors are still counted, in full, by stage 1
(check_format.py), which runs on the extraction as written; this step never edits the extraction.

It repairs structure only and never changes what a rule says:

  - JSON that doesn't parse: text around it removed, a cut-off end closed (common.load_tolerant);
  - rules or vocabulary stored under another key, or a bare list of rules: moved to `rules` /
    `vocabulary`;
  - a rule given as a plain string: kept as a rule with that string as its statement;
  - missing fields: added, empty; wrong types coerced (a list where a string belongs is joined with
    "; ", a string of ids where a list belongs is split, a plain string vague term gets an empty
    explanation, ...);
  - force and modal spelled differently from the schema (case, "_" for a space): respelled;
  - an empty statement: built from the fields with the rule grammar;
  - a rule with neither a statement nor an action: dropped (nothing to evaluate), and logged.

Left as they are, on purpose (stage 1 still counts them):

  - a statement that differs from its fields: stage 2 reads the statement as written, and
    rebuilding it from the fields could drop words the extractor wrote;
  - ids and numbering: stage 2 renumbers rules C1 ... Cn;
  - a force that doesn't allow its modal, or a modal that isn't one of the six: changing either
    would change the rule's meaning; stage 2 judges it;
  - cited ids that are not in the corpus: stage 3 counts them as wrong citations;
  - vague terms not found word for word in the statement: stage 3 matches vague terms loosely.

Writes, in evaluation_outputs/<extractor>/<stem>/:
  1b_format_corrected.json     the corrected copy, read by every later stage
  1b_format_corrections.json   each change, plus `rule_map` (corrected rule -> its index in the
                               extraction) and what was left as is
  1b_format_corrections.md     the same, readable

Usage (runs stage 1 first when its report is missing):
  python error_check_pipelines/candidate/correct_format.py <extraction.json> ... | --all
"""
import argparse
import copy
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_format  # noqa: E402
import common  # noqa: E402

RULE_KEYS = ["rules", "rule_list", "formal_rules", "extracted_rules", "rule_set", "ruleset"]
VOCAB_KEYS = ["vocabulary", "vocab", "glossary", "definitions", "terms", "defined_terms"]
LEFT_AS_IS = {
    "3. Statement": "stage 2 reads the statement as written; rebuilding it from the fields could drop words",
    "4. Ids": "stage 2 renumbers rules C1 … Cn",
    "5. Force/modal": "changing the force or modal would change the rule's meaning; stage 2 judges it",
    "6. Evidence": "stage 3 counts ids not in the corpus as wrong citations",
    "7. Vague terms": "stage 3 matches vague terms loosely",
}


def _default(kind):
    return [] if kind == "array" else ""


def _short(v, n=80):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n - 1] + "…"


def _find_key(d, names):
    lower = {k.lower(): k for k in d if isinstance(k, str)}
    for n in names:
        if n in lower:
            return lower[n]
    return None


def _looks_like_rules(v):
    return isinstance(v, list) and v and all(isinstance(x, (dict, str)) for x in v) and \
        any(isinstance(x, dict) and ({"statement", "action", "modal"} & set(x)) for x in v)


def build_statement(r):
    when, actor, modal, action, unless = (r.get(k, "") for k in ("when", "actor", "modal", "action", "unless"))
    core = " ".join(x for x in (f"the {actor}" if actor else "", modal, action) if x)
    s = f"WHEN {when}, {core}" if when else core[:1].upper() + core[1:]
    if unless:
        s += f", UNLESS {unless}"
    return s + "."


def correct(data, schema):
    """Returns (corrected data, changes, rule_map, top-level notes)."""
    changes, notes = [], []

    def log(rule, label, field, change, before=None, after=None):
        changes.append({"rule": rule, "label": label, "field": field, "change": change,
                        "before": before, "after": after})

    # top level
    if isinstance(data, list):
        data = {"rules": data}
        notes.append("the extraction is a bare list; read it as the rules")
    elif not isinstance(data, dict):
        data = {}
        notes.append("the extraction is not a JSON object or list; nothing could be read")
    data = copy.deepcopy(data)
    props = schema.get("properties", {})
    if "rules" not in data:
        k = _find_key(data, RULE_KEYS) or next((k for k, v in data.items() if _looks_like_rules(v)), None)
        if k is not None:
            data["rules"] = data.pop(k)
            notes.append(f"rules were under {k!r}; moved to 'rules'")
    if "vocabulary" not in data:
        k = _find_key(data, VOCAB_KEYS)
        if k is not None and k != "rules":
            data["vocabulary"] = data.pop(k)
            notes.append(f"vocabulary was under {k!r}; moved to 'vocabulary'")
    for key in schema.get("required", []):
        if key not in data:
            data[key] = _default(props.get(key, {}).get("type"))
            notes.append(f"missing top-level field {key!r} added, empty")
    if not isinstance(data.get("rules"), list):
        notes.append(f"'rules' is {type(data.get('rules')).__name__}, not a list; replaced by an empty list")
        data["rules"] = []
    if not isinstance(data.get("vocabulary"), list):
        notes.append(f"'vocabulary' is {type(data.get('vocabulary')).__name__}, not a list; replaced by an empty list")
        data["vocabulary"] = []

    # rules
    rule_props = props.get("rules", {}).get("items", {}).get("properties", {})
    rule_req = props.get("rules", {}).get("items", {}).get("required", [])
    enums = {k: v["enum"] for k, v in rule_props.items() if "enum" in v}
    out, rule_map = [], []
    for i, r in enumerate(data["rules"]):
        label = f"{r['id']} (rule {i + 1})" if isinstance(r, dict) and isinstance(r.get("id"), str) and r.get("id") \
            else f"rule {i + 1}"
        if not isinstance(r, (dict, str)) or (isinstance(r, str) and not r.strip()):
            log(i, label, "(rule)", "dropped: not an object or a string", _short(r))
            continue
        if not (r.strip() if isinstance(r, str) else (str(r.get("statement") or "").strip() or
                                                       str(r.get("action") or "").strip())):
            log(i, label, "(rule)", "dropped: no statement and no action, nothing to evaluate")
            continue
        if isinstance(r, str):
            log(i, label, "(rule)", "rule given as a string; kept with the string as its statement", _short(r))
            r = {"statement": r.strip()}
        else:
            r = dict(r)
        missing = [k for k in rule_req if k not in r]
        for k in missing:
            r[k] = _default(rule_props.get(k, {}).get("type"))
        if missing:
            log(i, label, ", ".join(missing), "missing field(s) added, empty")
        for k, spec in rule_props.items():
            if k not in r:
                continue
            v, kind = r[k], spec.get("type")
            if kind == "string" and not isinstance(v, str):
                new = "" if v is None else "; ".join(map(str, v)) if isinstance(v, list) else \
                    json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else str(v)
                r[k] = new
                log(i, label, k, f"{type(v).__name__} coerced to a string", _short(v), _short(new))
            elif kind == "array" and not isinstance(v, list):
                if v is None:
                    new = []
                elif k == "evidence" and isinstance(v, str):
                    new = [x for x in re.split(r"[,;\s]+", v) if x]
                elif isinstance(v, (str, dict)):
                    new = [v] if v != "" else []
                else:
                    new = [str(v)]
                r[k] = new
                log(i, label, k, f"{type(v).__name__} coerced to a list", _short(v), _short(new))
        if isinstance(r.get("evidence"), list) and any(not isinstance(e, str) for e in r["evidence"]):
            before = r["evidence"]
            r["evidence"] = [str(e) for e in before]
            log(i, label, "evidence", "non-string ids coerced to strings", _short(before), _short(r["evidence"]))
        if isinstance(r.get("vague_terms"), list):
            fixed = []
            for vt in r["vague_terms"]:
                if isinstance(vt, str):
                    fixed.append({"term": vt, "explanation": ""})
                elif isinstance(vt, dict):
                    vt = dict(vt)
                    vt.setdefault("term", "")
                    vt.setdefault("explanation", "")
                    fixed.append({k: (v if isinstance(v, str) else str(v)) for k, v in vt.items()})
            if fixed != r["vague_terms"]:
                log(i, label, "vague_terms", "vague terms given as strings or with missing keys; completed",
                    _short(r["vague_terms"]), _short(fixed))
                r["vague_terms"] = fixed
        for k, allowed in enums.items():
            v = r.get(k)
            if isinstance(v, str) and v not in allowed:
                norm = re.sub(r"\s+", " ", v.replace("_", " ").replace("-", " ")).strip().upper()
                if norm in allowed:
                    r[k] = norm
                    log(i, label, k, "respelled to the schema's form", v, norm)
        if not r.get("statement", "").strip():
            r["statement"] = build_statement(r)
            log(i, label, "statement", "empty statement built from the fields", "", r["statement"])
        out.append(r)
        rule_map.append(i)
    data["rules"] = out

    # vocabulary
    vprops = props.get("vocabulary", {}).get("items", {}).get("properties", {})
    vreq = props.get("vocabulary", {}).get("items", {}).get("required", [])
    vocab = []
    for j, v in enumerate(data["vocabulary"]):
        vlabel = f"vocabulary {v.get('term', j + 1) if isinstance(v, dict) else j + 1}"
        if isinstance(v, str):
            m = re.match(r"\s*([^:]+?)\s*[:\-–]\s+(.*)", v)
            v2 = {"term": m.group(1), "definition": m.group(2)} if m else {"term": v.strip(), "definition": ""}
            log(None, vlabel, "(term)", "term given as a string; split into term and definition", _short(v), _short(v2))
            v = v2
        elif not isinstance(v, dict):
            log(None, vlabel, "(term)", "dropped: not an object or a string", _short(v))
            continue
        else:
            v = dict(v)
        for alt, key in (("name", "term"), ("meaning", "definition"), ("description", "definition")):
            if key not in v and alt in v:
                v[key] = v.pop(alt)
                log(None, vlabel, key, f"{alt!r} renamed to {key!r}")
        missing = [k for k in vreq if k not in v]
        for k in missing:
            v[k] = _default(vprops.get(k, {}).get("type"))
        if missing:
            log(None, vlabel, ", ".join(missing), "missing field(s) added, empty")
        for k in ("term", "definition"):
            if k in v and not isinstance(v[k], str):
                before = v[k]
                v[k] = "" if before is None else str(before)
                log(None, vlabel, k, f"{type(before).__name__} coerced to a string", _short(before), v[k])
        vocab.append(v)
    data["vocabulary"] = vocab
    return data, changes, rule_map, notes


def run(path):
    """Correct one extraction; write the corrected copy and the log; return the JSON log."""
    ex = common.Extraction(path)
    schema, _ = ex.schema()
    rep_path = ex.out("1_format_report.json")
    stage1 = json.load(open(rep_path, encoding="utf-8")) if os.path.exists(rep_path) else check_format.run(path)

    text = open(ex.path, encoding="utf-8").read()
    try:
        data, how = common.load_tolerant(text)
    except ValueError:
        data, how = {}, "nothing could be recovered"
    n_in = len(data.get("rules", [])) if isinstance(data, dict) and isinstance(data.get("rules"), list) else \
        len(data) if isinstance(data, list) else 0
    fixed, changes, rule_map, notes = correct(data, schema)
    if how != "valid":
        notes.insert(0, f"JSON repaired: {how}")

    import jsonschema
    remaining = []
    for e in jsonschema.Draft7Validator(schema).iter_errors(fixed):
        path_ = "/".join(str(p) for p in e.path) or "(top level)"
        remaining.append(f"{path_}: {e.message}")

    left = [{"check": k, "errors": stage1["checks"][k]["errors"], "why": why}
            for k, why in LEFT_AS_IS.items() if stage1["checks"].get(k, {}).get("errors")]
    dropped = [c for c in changes if c["change"].startswith("dropped") and c["rule"] is not None]
    log = {
        **ex.describe(),
        "corrected": common.rel(ex.out("1b_format_corrected.json")),
        "json": how,
        "rules_in": n_in,
        "rules_out": len(fixed["rules"]),
        "rules_changed": len({c["rule"] for c in changes if c["rule"] is not None and c not in dropped}),
        "rules_dropped": len(dropped),
        "changes": changes,
        "notes": notes,
        "rule_map": rule_map,
        "left_as_is": left,
        "remaining_schema_problems": remaining,
        "corrected_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "script_sha256": common.sha256_of(os.path.abspath(__file__), os.path.join(os.path.dirname(__file__), "common.py")),
    }
    with open(ex.out("1b_format_corrected.json"), "w", encoding="utf-8") as f:
        json.dump(fixed, f, indent=1, ensure_ascii=False)
    with open(ex.out("1b_format_corrections.json"), "w", encoding="utf-8") as f:
        json.dump(log, f, indent=1, ensure_ascii=False)
    with open(ex.out("1b_format_corrections.md"), "w", encoding="utf-8") as f:
        f.write(markdown(log))
    return log


def _md(v):
    if v is None:
        return ""
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s.replace("|", "\\|").replace("\n", " ")


def markdown(log):
    mode = f" / {log['mode']}" if log["mode"] else ""
    lines = [
        f"# Format corrections: {log['extraction'].split('/')[-1][:-5]}",
        "",
        "Stage 1b of the candidate check pipeline: structural repairs only, so that every rule reaches the "
        "semantic evaluation. No rule's meaning is changed. Format errors are counted in "
        "`1_format_report.md`, on the extraction as written.",
        "",
        "| | |",
        "|---|---|",
        f"| Extraction | `{log['extraction']}` |",
        f"| Extractor | {log['provider']} / {log['model']}{mode} |",
        f"| Handbook · topic · modality | {log['handbook']} · {log['topic']} · {log['modality']} |",
        f"| Corrected copy | `{log['corrected']}` |",
        f"| JSON | {'valid' if log['json'] == 'valid' else 'repaired: ' + log['json']} |",
        f"| Rules | {log['rules_in']} in, {log['rules_out']} out ({log['rules_changed']} changed, {log['rules_dropped']} dropped) |",
        f"| Corrected | {log['corrected_at']} |",
        "",
        "## Changes",
        "",
    ]
    if log["notes"]:
        lines += [f"- {_md(n)}" for n in log["notes"]] + [""]
    if log["changes"]:
        lines += ["| Rule | Field | Change | Before | After |", "|---|---|---|---|---|"]
        lines += [f"| {_md(c['label'])} | {c['field']} | {_md(c['change'])} | {_md(c['before'])} | {_md(c['after'])} |"
                  for c in log["changes"]]
    elif not log["notes"]:
        lines.append("None: the corrected copy has the same content as the extraction.")
    lines += ["", "## Left as they are", ""]
    if log["left_as_is"]:
        lines += ["Format errors stage 1 found that are not corrected, on purpose:", "",
                  "| Check | Errors | Why it is left |", "|---|---:|---|"]
        lines += [f"| {x['check']} | {x['errors']} | {x['why']} |" for x in log["left_as_is"]]
    else:
        lines.append("Nothing: stage 1 found no errors of the kinds this step leaves alone.")
    if log["remaining_schema_problems"]:
        lines += ["", "Schema problems that remain in the corrected copy (later stages tolerate them):", ""]
        lines += [f"- {_md(p)}" for p in log["remaining_schema_problems"]]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("extractions", nargs="*", help="extraction JSON files under extraction_outputs/")
    ap.add_argument("--all", action="store_true", help="correct every extraction under extraction_outputs/")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    paths = common.all_extractions() if a.all else a.extractions
    if not paths:
        ap.error("give extraction files or --all")
    for p in paths:
        log = run(p)
        print(f"{log['rules_in']:4d} -> {log['rules_out']:4d} rules  {len(log['changes']):3d} changes  {log['extraction']}")


if __name__ == "__main__":
    main()
