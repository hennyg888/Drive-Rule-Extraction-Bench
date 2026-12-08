"""Scoring: stage 2 labels (+ stage 1 format validity) -> metrics per extraction.

    python error_check_pipelines/candidate/score.py

Reads every extraction's 2_match.json and evaluation_outputs/format_summary.csv; writes
evaluation_outputs/scores.csv, one row per extraction. Free, no model calls. Metrics
(candidate_check_pipeline_plan.md, Metrics):

- coverage      (covered + 0.5 * partial) / gold rules
- precision     match / (extracted rules - out_of_scope)
- f1            of coverage and precision
- conflict_rate conflict / (extracted rules - out_of_scope)
- format_validity  share of rules with no format error (stage 1, as written)

Also: label counts, partial and conflict dimensions, and coverage of the gold rules whose evidence is only
figures (fig_only_*) or that cite at least one figure (fig_any_*).
"""
import collections
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
from field_agreement import Corpus  # noqa: E402

DIMS = ("condition", "exception", "actor", "action", "strength")


def gold_rules(handbook, topic):
    return json.load(open(os.path.join(common.ROOT, "gold_set", handbook, topic, "gold_set.json"),
                          encoding="utf-8"))["rules"]


def cov(statuses):
    if not statuses:
        return None
    return (sum(s == "covered" for s in statuses) + 0.5 * sum(s == "partial" for s in statuses)) / len(statuses)


def score(ex):
    match_path = os.path.join(ex.out_dir, "2_match.json")
    if not os.path.exists(match_path):
        return None
    m = json.load(open(match_path, encoding="utf-8"))
    gs = collections.Counter(g["status"] for g in m["gold"])
    cs = collections.Counter(c["status"] for c in m["cand"])
    n_gold, n_cand = len(m["gold"]), len(m["cand"])
    denom = n_cand - cs["out_of_scope"]
    coverage = cov([g["status"] for g in m["gold"]])
    precision = cs["match"] / denom if denom else 0.0
    f1 = 2 * coverage * precision / (coverage + precision) if coverage + precision else 0.0
    row = {**ex.describe(), "gold_rules": n_gold, "rules": n_cand,
           "covered": gs["covered"], "partial": gs["partial"], "missing": gs["missing"],
           "match": cs["match"], "conflict": cs["conflict"], "duplicate": cs["duplicate"],
           "out_of_scope": cs["out_of_scope"], "extra": cs["extra"],
           "coverage": round(coverage, 4), "precision": round(precision, 4), "f1": round(f1, 4),
           "conflict_rate": round(cs["conflict"] / denom, 4) if denom else 0.0}
    for d in DIMS:
        row[f"partial_{d}"] = sum(g["status"] == "partial" and (g.get("dim") or "") == d for g in m["gold"])
    # gold rules that rest on figures
    figs = Corpus.get(ex.handbook).figure_ids
    status = {g["id"]: g["status"] for g in m["gold"]}
    only, anyf = [], []
    for r in gold_rules(ex.handbook, ex.topic):
        ev = [str(e) for e in r.get("evidence") or []]
        if not ev or r["id"] not in status:
            continue
        isfig = [e in figs or e.endswith("-c") for e in ev]
        if all(isfig):
            only.append(status[r["id"]])
        if any(isfig):
            anyf.append(status[r["id"]])
    row.update({"fig_only_n": len(only), "fig_only_coverage": cov(only),
                "fig_any_n": len(anyf), "fig_any_coverage": cov(anyf)})
    return row


def main():
    fmt = {}
    with open(os.path.join(common.EVALUATIONS, "format_summary.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            fmt[r["extraction"]] = r
    rows = []
    for path in common.all_extractions():
        ex = common.Extraction(path)
        row = score(ex)
        if row is None:
            print("no 2_match.json:", common.rel(path), file=sys.stderr)
            continue
        fr = fmt.get(row["extraction"], {})
        row["format_validity"] = float(fr["format_validity"]) if fr.get("format_validity") else None
        rows.append(row)
    out = os.path.join(common.EVALUATIONS, "scores.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} extractions -> {common.rel(out)}")


if __name__ == "__main__":
    main()
