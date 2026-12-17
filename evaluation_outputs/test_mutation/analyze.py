"""Judge mutation test (feedback item 26): compare the judge's labels with the oracle. Free, no model calls.

For every mutation, the label the judge gave the changed gold rule (and, for injected and flipped rules, the
extracted rule) is compared with the label the judge's own instructions call for. Rules no mutation touched are
reported too: they should stay covered. Writes results.json and disagreements.md (every case where judge and
oracle differ, with both rules and the judge's reason, for reading by hand).

  python evaluation_outputs/test_mutation/analyze.py
"""
import collections
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

SHOULD_CHANGE = ["remove", "inject", "drop_condition", "add_condition", "drop_exception",
                 "must_to_should", "mayonly_to_may", "must_to_mustnot", "drop_actor_qualification"]
NO_CHANGE = ["paraphrase", "rename_vocabulary", "move_condition", "split", "merge", "unchanged"]


def score(gold_statuses, cand_statuses):
    n = len(gold_statuses)
    cov = (sum(s == "covered" for s in gold_statuses) + 0.5 * sum(s == "partial" for s in gold_statuses)) / n
    denom = len(cand_statuses) - sum(s == "out_of_scope" for s in cand_statuses)
    prec = sum(s == "match" for s in cand_statuses) / denom if denom else 0.0
    f1 = 2 * cov * prec / (cov + prec) if cov + prec else 0.0
    return round(cov, 4), round(prec, 4), round(f1, 4)


def main():
    rows = []            # one per mutation instance
    variants = []
    vocab = []
    mismatches = []
    for opath in sorted(glob.glob(os.path.join(HERE, "mutants", "*", "*.oracle.json"))):
        oracle = json.load(open(opath, encoding="utf-8"))
        set_name, variant = os.path.basename(os.path.dirname(opath)), oracle["variant"]
        mpath = os.path.join(HERE, "judged", set_name, variant, "2_match.json")
        if not os.path.exists(mpath):
            print(f"not judged yet: {set_name}/{variant}")
            continue
        m = json.load(open(mpath, encoding="utf-8"))
        hb, topic = oracle["gold_set"].split("/")
        gold = {r["id"]: r for r in json.load(open(os.path.join(ROOT, "gold_set", hb, topic, "gold_set.json"),
                                                   encoding="utf-8"))["rules"]}
        cand = json.load(open(os.path.join(HERE, "mutants", set_name, f"{variant}.json"), encoding="utf-8"))
        cand_by_pos = {f"C{k}": r for k, r in enumerate(cand["rules"], 1)}
        jg = {x["id"]: x for x in m["gold"]}
        jc = {x["id"]: x for x in m["cand"]}
        oc = {x["pos"]: x for x in oracle["cand"]}

        # scores: observed, and what the oracle implies
        obs = score([x["status"] for x in m["gold"]], [x["status"] for x in m["cand"]])
        exp = score([g["expect"] for g in oracle["gold"] if g["expect"]], [c["expect"] for c in oracle["cand"]])
        variants.append({"set": set_name, "variant": variant, "gold_rules": len(oracle["gold"]),
                         "extracted_rules": len(oracle["cand"]), "expected": exp, "observed": obs,
                         "gold_labels": dict(collections.Counter(x["status"] for x in m["gold"])),
                         "cand_labels": dict(collections.Counter(x["status"] for x in m["cand"])),
                         "warnings": m.get("_warnings", [])})

        def cand_lines(ids):
            return [f"{cid} ({oc[cid]['id']}, {oc[cid]['op']}): {cand_by_pos[cid]['statement']}" for cid in ids if cid in oc]

        # gold side: one instance per mutated gold rule; unchanged rules counted as bystanders
        for g in oracle["gold"]:
            j = jg.get(g["id"], {})
            st, dim = j.get("status"), j.get("dim")
            row = {"set": set_name, "variant": variant, "op": g["op"], "side": "gold", "id": g["id"],
                   "expect": g["expect"], "expect_dim": g["dim"], "got": st, "got_dim": dim}
            if g["op"] == "must_to_mustnot":   # also needs the extracted rule to be a conflict
                cids = [x["pos"] for x in oracle["cand"] if g["id"] in x["sources"]]
                row["cand_got"] = [jc.get(c, {}).get("status") for c in cids]
            row["label_ok"] = st == g["expect"] and (g["op"] != "must_to_mustnot" or row["cand_got"] == ["conflict"])
            row["caught"] = (st != "covered") if g["op"] in SHOULD_CHANGE else None
            row["dim_ok"] = (dim == g["dim"]) if g["expect"] == "partial" and st == "partial" else None
            rows.append(row)
            if not row["label_ok"] or row["dim_ok"] is False:
                mismatches.append({**row, "gold_statement": gold[g["id"]]["statement"], "why": j.get("why", ""),
                                   "by": cand_lines(j.get("by", [])),
                                   "conflicting": cand_lines([c for c, x in jc.items() if g["id"] in x.get("gold", [])
                                                              and x["status"] == "conflict"])})
        # extracted side: injected rules (should be extra); every other extracted rule should be match (or conflict)
        for c in oracle["cand"]:
            j = jc.get(c["pos"], {})
            if c["op"] == "inject" or (c["op"] not in ("must_to_mustnot",) and j.get("status") != c["expect"]):
                row = {"set": set_name, "variant": variant, "op": c["op"], "side": "cand", "id": c["id"],
                       "pos": c["pos"], "expect": c["expect"], "got": j.get("status")}
                row["label_ok"] = j.get("status") == c["expect"]
                if c["op"] == "inject":
                    row["caught"] = j.get("status") != "match"
                    rows.append(row)
                if not row["label_ok"]:
                    mismatches.append({**row, "cand_statement": cand_by_pos[c["pos"]]["statement"],
                                       "why": j.get("why", ""), "gold_named": [f"{gid}: {gold[gid]['statement']}"
                                                                               for gid in j.get("gold", []) if gid in gold]})
        # vocabulary mapping of renamed terms
        if oracle["targets"].get("rename_vocabulary"):
            gen = json.load(open(os.path.join(HERE, "generation", f"{set_name}.json"), encoding="utf-8"))["answer"]
            new_to_old = {x["new"]: x["term"] for x in gen["rename"] if x["term"] in oracle["targets"]["rename_vocabulary"]}
            got = {v["cand"]: v["gold"] for v in m.get("vocab_map", [])}
            for new, old in new_to_old.items():
                vocab.append({"set": set_name, "new": new, "old": old, "mapped_to": got.get(new), "ok": got.get(new) == old})

    # per-operator summary
    summary = []
    for op in SHOULD_CHANGE + NO_CHANGE:
        rs = [r for r in rows if r["op"] == op and (r["side"] == "cand" if op == "inject" else r["side"] == "gold")]
        if not rs:
            continue
        exp = rs[0]["expect"] + (f" ({rs[0]['expect_dim']})" if rs[0].get("expect_dim") else "")
        if op == "must_to_mustnot":
            exp = "missing; extracted rule conflict"
        s = {"op": op, "kind": "should change" if op in SHOULD_CHANGE else "should not change", "expected": exp,
             "n": len(rs), "label_ok": sum(r["label_ok"] for r in rs),
             "got": dict(collections.Counter(r["got"] for r in rs))}
        if op in SHOULD_CHANGE:
            s["caught"] = sum(bool(r["caught"]) for r in rs)
        if any(r.get("dim_ok") is not None for r in rs):
            s["dim_ok"] = sum(r.get("dim_ok") is True for r in rs)
            s["partial"] = sum(r["got"] == "partial" for r in rs)
        summary.append(s)

    out = {"operators": summary, "variants": variants, "vocab_map": vocab, "instances": rows}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print(f"{'operator':26} {'kind':18} {'expected':34} {'n':>3} {'caught':>6} {'label':>6} {'dim':>5}  got")
    for s in summary:
        print(f"{s['op']:26} {s['kind']:18} {s['expected']:34} {s['n']:>3} {s.get('caught', ''):>6} {s['label_ok']:>6} "
              f"{str(s.get('dim_ok', '')):>5}  {s['got']}")
    print()
    for v in variants:
        print(f"{v['set']:15} {v['variant']:14} expected cov/prec/F1 {v['expected']}  observed {v['observed']}"
              + (f"  warnings {len(v['warnings'])}" if v["warnings"] else ""))
    if vocab:
        print(f"\nrenamed terms mapped back correctly: {sum(v['ok'] for v in vocab)} of {len(vocab)}")

    lines = ["# Judge mutation test: disagreements with the oracle", "",
             "Every mutated (or untouched) rule whose judge label differs from the oracle, for reading by hand; the readings are in mutation.md.", ""]
    for x in mismatches:
        head = f"## {x['set']} {x['variant']} · {x['op']} · {x['id']}"
        lines += [head, "", f"- expected: {x['expect']}" + (f" ({x.get('expect_dim')})" if x.get("expect_dim") else "")
                  + f"; judge: {x['got']}" + (f" ({x.get('got_dim')})" if x.get("got_dim") else "")
                  + (f"; extracted rule(s): {x['cand_got']}" if x.get("cand_got") else "")]
        if x["side"] == "gold":
            lines += [f"- gold: {x['gold_statement']}"] + [f"- by {b}" for b in x["by"]] + \
                     [f"- conflicting {b}" for b in x["conflicting"]]
        else:
            lines += [f"- extracted {x['pos']}: {x['cand_statement']}"] + [f"- names gold {g}" for g in x["gold_named"]]
        lines += [f"- judge's reason: {x['why'] or '(none)'}", ""]
    open(os.path.join(HERE, "disagreements.md"), "w", encoding="utf-8").write("\n".join(lines))
    print(f"\n{len(mismatches)} disagreement(s) -> disagreements.md")


if __name__ == "__main__":
    main()
