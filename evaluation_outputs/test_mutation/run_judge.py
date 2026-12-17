"""Judge mutation test (feedback item 26): judge every mutant against its original gold set.

The frozen stage 2 protocol of error_check_pipelines/candidate/run_match.py: the same judge, prompts, gold sets
and scope notes, sent the same way (--sync: per gold set, one request writes the cache, the rest read it). Only
the "extraction" differs: a mutant from make_mutants.py instead of a model's extraction.

Writes judged/<hb>_<topic>/<variant>/2_match.json and .md, and judged/calls.json (usage and cost per call);
the raw requests and answers go to runs/<time>-eval-match-mutation/ like any judge run.

  python evaluation_outputs/test_mutation/run_judge.py [--dry-run] [--force] [--only tx_overtaking]
"""
import argparse
import glob
import json
import os
import shutil
import sys
import time
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "error_check_pipelines", "candidate"))
sys.path.insert(0, ROOT)
import common  # noqa: E402
import run_match as rm  # noqa: E402
from drbench import messages, prompts  # noqa: E402
from drbench.models import get_model  # noqa: E402
from drbench.run import git_commit  # noqa: E402


def make_job(path, index, run_folder, judge, preset):
    hb_topic, variant = os.path.basename(os.path.dirname(path)), os.path.splitext(os.path.basename(path))[0]
    hb, topic = hb_topic.split("_", 1)
    ex = SimpleNamespace(path=os.path.abspath(path), stem=f"{hb_topic}_{variant}", handbook=hb, topic=topic,
                         modality="mutant", provider="mutation", model=variant, mode="", extractor="mutation")
    gold_path = os.path.join(ROOT, "gold_set", hb, topic, "gold_set.json")
    notes_path = os.path.join(os.path.dirname(gold_path), "scope_notes.md")
    notes = open(notes_path, encoding="utf-8").read() if os.path.exists(notes_path) else ""
    job = rm.Job(ex, f"j{index:04d}", os.path.join(HERE, "judged", hb_topic, variant),
                 os.path.join(run_folder, f"j{index:04d}-{hb_topic}-{variant}"),
                 json.load(open(gold_path, encoding="utf-8")), json.load(open(path, encoding="utf-8")))
    job.hashes = {"corrected": common.rel(path), "corrected_sha256": common.sha256_of(path),
                  "gold_set": common.rel(gold_path), "gold_set_sha256": common.sha256_of(gold_path),
                  "scope_notes": common.rel(notes_path) if notes else None,
                  "scope_notes_sha256": common.sha256_of(notes_path) if notes else None, "preset": preset}
    cand_block = rm.cand_text(job.cand)
    leaks = [r["id"] for r in job.gold["rules"] if r["id"] in cand_block]
    if leaks:
        raise SystemExit(f"{path}: gold ids visible in the extracted rules: {leaks[:5]}")
    job.content = rm.build_content(judge, rm.gold_text(job.gold, hb, notes), cand_block)
    return job


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="build and save the requests, estimate cost, call nothing")
    ap.add_argument("--force", action="store_true", help="also mutants that already have a 2_match.json")
    ap.add_argument("--only", help="only this gold set, e.g. tx_overtaking")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()

    judge = prompts.load(rm.JUDGE_PROMPT)
    preset = rm.DEFAULT_MODEL
    model = get_model(preset, max_tokens=rm.MAX_TOKENS)
    paths = sorted(p for p in glob.glob(os.path.join(HERE, "mutants", "*", "*.json")) if not p.endswith(".oracle.json"))
    if a.only:
        paths = [p for p in paths if os.path.basename(os.path.dirname(p)) == a.only]
    name = f"{time.strftime('%Y%m%d-%H%M%S')}-eval-match-mutation" + ("-dry" if a.dry_run else "")
    folder = os.path.join(rm.RUNS, name)
    jobs = []
    for i, p in enumerate(paths, 1):
        job = make_job(p, i, folder, judge, preset)
        if not a.force and os.path.exists(os.path.join(job.out_dir, "2_match.json")):
            continue
        jobs.append(job)
    if not jobs:
        print("nothing to do")
        return
    os.makedirs(folder)
    shutil.copytree(rm.JUDGE_PROMPT, os.path.join(folder, "prompt"))
    for j in jobs:
        os.makedirs(j.folder, exist_ok=True)
        open(os.path.join(j.folder, "request.md"), "w", encoding="utf-8").write(
            f"# system\n\n{judge.system}\n\n# user\n\n" + messages.preview(j.content))
    meta = {"run": name, "started": time.strftime("%Y-%m-%d %H:%M:%S"), "git": git_commit(), **model.describe(),
            "judge_prompt_sha256": judge.sha256, "how": "sync", "mutants": len(jobs)}
    print(f"{name}: {len(jobs)} mutant(s), judge {preset}, sync")
    if a.dry_run:
        meta["estimated_cost_usd"] = round(rm.estimate(jobs, judge, model, False), 2)
        rm.write_meta(folder, meta)
        print(f"-> requests saved in {common.rel(folder)} (nothing sent)")
        return
    calls = rm.run_sync(model, jobs, judge, a.workers)
    meta["calls"], meta["totals"] = calls, rm.totals(calls, model)
    meta["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    rm.write_meta(folder, meta)
    log = os.path.join(HERE, "judged", "calls.json")
    old = json.load(open(log, encoding="utf-8")) if os.path.exists(log) else []
    keep = ("custom_id", "extraction", "stop_reason", "model", "input_tokens", "cache_write_tokens",
            "cache_read_tokens", "output_tokens", "cost_usd", "seconds", "error")
    old += [{"run": name, **{k: c.get(k) for k in keep if k in c}} for c in calls]
    json.dump(old, open(log, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"-> {common.rel(folder)}  totals: {meta['totals']}")
    rm.report_failures(calls, folder, model)


if __name__ == "__main__":
    main()
