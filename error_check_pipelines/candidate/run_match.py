"""Stage 2 of the candidate check pipeline: semantic match (see candidate_check_pipeline_plan.md).

One judge call per extraction compares its rules with the gold set of its handbook and topic, by
meaning, and labels every gold rule (covered / partial / missing) and every extracted rule (match /
conflict / duplicate / out_of_scope / extra), with the vocabulary mapping. The judge is blind to the
extractor and the modality: every extraction is judged with the same request layout.

Each request, in this order (prompts/match/):
  system      the judge's system prompt                                   } same in every request:
  part 1      the judge's task (labels, scores, the meaning test)         } cache breakpoint 1
  part 2      the gold set (vocabulary; per rule id, statement, note) and } same for one handbook x topic:
              the gold set's scope_notes.md, when there is one          } cache breakpoint 2
  part 3      the extraction (vocabulary; per rule C1..Cn, statement, note), read from the stage 1b
              corrected copy: Ck is rules[k-1] of 1b_format_corrected.json
Requests are ordered by gold set (handbook x topic), then by modality, so the cache stays warm.

Two ways to send them:
  batch (default)  a batch API, at about half price: the preset's `batch` setting picks it:
                     openrouter  OpenRouter's Batch API (POST /api/v1/batches, endpoint /v1/messages),
                                 for openrouter/claude-opus-5.5-messages (the default preset);
                     anthropic   Anthropic's Message Batches API, for anthropic/claude-opus-5-5.
                   Breakpoints use the 1-hour cache TTL (a batch may take a while). First, one request
                   per gold set goes through the regular API to write that gold set's cache (its answer
                   is kept); then all other requests go in one batch and read the cache (OpenRouter's
                   docs recommend this: requests in one batch don't reliably see each other's cache).
                   The batch id is saved at once, so an interrupted wait can be picked up with --resume.
  --sync           the regular API, for quick runs on one or a few extractions: per gold set, the
                   first request alone (writes the cache, 5-minute TTL), the rest in parallel.

Writes, for each extraction, in evaluation_outputs/<extractor>/<stem>/ (or --out-dir):
  2_match.json   the judge's answer, checked and normalized (every gold rule and extracted rule
                 listed once; "none" -> null; problems in "_warnings"); read by stage 3
  2_match.md     readable: label counts, partial and missing gold rules, conflicts and other
                 unmatched extracted rules (with both statements), the vocabulary mapping
and, for the run, runs/<time>-eval-match-<label>/: meta.json (model, prompt and input hashes, git
commit, batch id, per-call usage and cost), a copy of the prompt, jobs.json, and per request
request.md, response.json, output.txt, reasoning.txt.

Extractions that already have a 2_match.json are skipped unless --force.

Usage:
  python error_check_pipelines/candidate/run_match.py --all [--handbook tx] [--topic overtaking]
         [--modality no-images] [--extractor gemma] [--dry-run] [--force]
  python error_check_pipelines/candidate/run_match.py <extraction.json> ... --sync [--workers 4]
  python error_check_pipelines/candidate/run_match.py <extraction.json> --sync --out-dir DIR
  python error_check_pipelines/candidate/run_match.py --resume runs/<run folder>

--dry-run builds and saves every request and estimates tokens and cost, without calling the model.
"""
import argparse
import datetime
import json
import os
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402

sys.path.insert(0, common.ROOT)
from drbench import messages, prompts  # noqa: E402
from drbench.models import ModelError, get_model  # noqa: E402
from drbench.run import git_commit, parse_json  # noqa: E402

JUDGE_PROMPT = os.path.join(HERE, "prompts", "match")
DEFAULT_MODEL = "openrouter/claude-opus-5.5-messages"   # Opus 5.5, effort medium (the gold sets' judge), via OpenRouter
OR_FINAL = ("completed", "failed", "expired", "cancelled")
# Output cap per request (answer + thinking). The longest answer measured was ~12k tokens; providers
# reserve credit for the full cap of every request in flight, so a smaller cap keeps that reservation
# small. A request that hits it is recorded as an error; rerun those with --set max_tokens=64000.
MAX_TOKENS = 32000
RUNS = os.path.join(common.ROOT, "runs")
GOLD_STATUS = ("covered", "partial", "missing")
CAND_STATUS = ("match", "conflict", "duplicate", "out_of_scope", "extra")
BATCH_UNSUPPORTED = ("stream", "speed", "fallbacks")
POLL_SECONDS = 60


# ---------------------------------------------------------------- the request

def _rule_lines(rid, r):
    text = f"{rid}: {r.get('statement', '')}".rstrip()
    note = (r.get("note") or "").strip() if isinstance(r.get("note"), str) else ""
    return text + (f"\n  note: {note}" if note else "")


def _vocab_lines(vocab):
    out = [f"{v.get('term', '')}: {v.get('definition', '')}".strip() for v in vocab if isinstance(v, dict)]
    return "\n".join(out) if out else "(no vocabulary)"


def gold_text(gold, handbook, notes):
    scope = gold.get("scope", "")
    region = prompts.REGIONS.get(handbook, handbook)
    rules = "\n".join(_rule_lines(r["id"], r) for r in gold.get("rules", []))
    notes_text = notes.strip() if notes else "(no scope notes for this gold set)"
    return (f"<gold_set topic=\"{scope}\" region=\"{region}\">\n<vocabulary>\n{_vocab_lines(gold.get('vocabulary', []))}\n"
            f"</vocabulary>\n<rules>\n{rules}\n</rules>\n</gold_set>\n\n"
            f"<scope_notes>\n{notes_text}\n</scope_notes>\n\n")


def cand_text(cand):
    rules = [r for r in cand.get("rules", []) if isinstance(r, dict)]
    lines = "\n".join(_rule_lines(f"C{k + 1}", r) for k, r in enumerate(rules)) or "(no rules)"
    return (f"<extracted_rules>\n<vocabulary>\n{_vocab_lines(cand.get('vocabulary', []))}\n</vocabulary>\n"
            f"<rules>\n{lines}\n</rules>\n</extracted_rules>\n\n"
            "Match the extracted rules against the gold set as the task above describes. Answer with JSON only.")


def build_content(judge, gold_block, cand_block):
    return [{"type": "text", "text": f"<judge_task>\n{judge.task}\n</judge_task>\n\n", "cache": True},
            {"type": "text", "text": gold_block, "cache": True},
            {"type": "text", "text": cand_block}]


def with_ttl(kw, ttl):
    """Set the cache TTL on every breakpoint of a request's keyword arguments."""
    if ttl:
        for block in kw["messages"][0]["content"]:
            if "cache_control" in block:
                block["cache_control"] = {"type": "ephemeral", "ttl": ttl}
    return kw


# ---------------------------------------------------------------- jobs

@dataclass
class Job:
    ex: common.Extraction
    custom_id: str
    out_dir: str
    folder: str
    gold: dict
    cand: dict
    content: list = field(default_factory=list)
    hashes: dict = field(default_factory=dict)

    @property
    def group(self):
        return (self.ex.handbook, self.ex.topic)


def load_job(path, index, run_folder, out_dir=None):
    ex = common.Extraction(path)
    corrected = os.path.join(ex.out_dir, "1b_format_corrected.json")
    if not os.path.exists(corrected):
        raise SystemExit(f"no stage 1b copy for {common.rel(path)}: run run_format.py first")
    gold_path = os.path.join(common.ROOT, "gold_set", ex.handbook, ex.topic, "gold_set.json")
    if not os.path.exists(gold_path):
        raise SystemExit(f"no gold set for {ex.handbook} {ex.topic}: {common.rel(gold_path)}")
    notes_path = os.path.join(os.path.dirname(gold_path), "scope_notes.md")
    job = Job(ex, f"j{index:04d}", out_dir or ex.out_dir,
              os.path.join(run_folder, f"j{index:04d}-{ex.extractor.replace('/', '_')}-{ex.stem}"),
              json.load(open(gold_path, encoding="utf-8")), json.load(open(corrected, encoding="utf-8")))
    job.hashes = {"corrected": common.rel(corrected), "corrected_sha256": common.sha256_of(corrected),
                  "gold_set": common.rel(gold_path), "gold_set_sha256": common.sha256_of(gold_path),
                  "scope_notes": common.rel(notes_path) if os.path.exists(notes_path) else None,
                  "scope_notes_sha256": common.sha256_of(notes_path) if os.path.exists(notes_path) else None}
    return job, (open(notes_path, encoding="utf-8").read() if os.path.exists(notes_path) else "")


def order_key(job):
    return (job.ex.handbook, job.ex.topic, common.MODALITIES.index(job.ex.modality), job.ex.extractor, job.ex.stem)


# ---------------------------------------------------------------- answers

def normalize(answer, gold_rules, n_cand):
    """The judge's answer, checked against the gold set and the extraction: every gold rule and
    extracted rule exactly once, in order; unknown ids dropped; "none" and "" -> null. Returns the
    normalized answer with its problems in "_warnings"."""
    warn = []
    gold_ids = [r["id"] for r in gold_rules]
    cids = [f"C{k}" for k in range(1, n_cand + 1)]
    nul = lambda v: None if v in (None, "", "none") else v  # noqa: E731

    def ids(lst, valid, where):
        good = [x for x in dict.fromkeys(lst or []) if x in valid]
        bad = [x for x in (lst or []) if x not in valid]
        if bad:
            warn.append(f"{where}: unknown id(s) dropped: {', '.join(map(str, bad))}")
        return good

    seen = {}
    for g in answer.get("gold") or []:
        gid = g.get("id") if isinstance(g, dict) else None
        if gid not in gold_ids:
            warn.append(f"gold entry with unknown id {gid!r} dropped")
            continue
        if gid in seen:
            warn.append(f"gold rule {gid} listed twice; the first kept")
            continue
        status = g.get("status") if g.get("status") in GOLD_STATUS else "missing"
        by = ids(g.get("by"), cids, f"gold {gid} by")
        if status in ("covered", "partial") and not by:
            warn.append(f"gold rule {gid} is {status} but names no extracted rule")
        if status == "missing" and by:
            warn.append(f"gold rule {gid} is missing but names {', '.join(by)}; by cleared")
            by = []
        seen[gid] = {"id": gid, "status": status, "by": by, "dim": nul(g.get("dim")), "type": nul(g.get("type")),
                     "why": g.get("why") or ""}
    gold = []
    for gid in gold_ids:
        if gid not in seen:
            warn.append(f"gold rule {gid} not listed by the judge; labelled missing")
            seen[gid] = {"id": gid, "status": "missing", "by": [], "dim": None, "type": None, "why": "", "_filled": True}
        gold.append(seen[gid])

    named = {}
    for g in gold:
        for c in g["by"]:
            named.setdefault(c, []).append(g["id"])
    seen = {}
    for c in answer.get("cand") or []:
        cid = c.get("id") if isinstance(c, dict) else None
        if cid not in cids:
            warn.append(f"extracted entry with unknown id {cid!r} dropped")
            continue
        if cid in seen:
            warn.append(f"extracted rule {cid} listed twice; the first kept")
            continue
        status = c.get("status") if c.get("status") in CAND_STATUS else "extra"
        if status == "match" and cid not in named:
            warn.append(f"extracted rule {cid} is match but no gold rule names it")
        if status in ("extra", "out_of_scope") and cid in named:
            warn.append(f"extracted rule {cid} is {status} but gold rule(s) {', '.join(named[cid])} name it")
        seen[cid] = {"id": cid, "status": status, "gold": ids(c.get("gold"), gold_ids, f"extracted {cid} gold"),
                     "dim": nul(c.get("dim")), "type": nul(c.get("type")), "why": c.get("why") or ""}
    cand = []
    for cid in cids:
        if cid not in seen:
            warn.append(f"extracted rule {cid} not listed by the judge; labelled from the gold rules' by lists")
            seen[cid] = {"id": cid, "status": "match" if cid in named else "extra", "gold": named.get(cid, []),
                         "dim": None, "type": None, "why": "", "_filled": True}
        cand.append(seen[cid])

    vocab = [{"cand": v.get("cand", ""), "gold": nul(v.get("gold"))}
             for v in answer.get("vocab_map") or [] if isinstance(v, dict) and v.get("cand")]
    return {"vocab_map": vocab, "gold": gold, "cand": cand, "_warnings": warn}


def _md(v):
    return str(v or "").replace("|", "\\|").replace("\n", " ")


def match_markdown(job, ans, info):
    ex, gold_rules = job.ex, {r["id"]: r for r in job.gold.get("rules", [])}
    crules = [r for r in job.cand.get("rules", []) if isinstance(r, dict)]

    def cst(cid):
        r = crules[int(cid[1:]) - 1]
        return f"{cid} ({r.get('id')}): {r.get('statement', '')}" if r.get("id") else f"{cid}: {r.get('statement', '')}"

    g = {s: [x for x in ans["gold"] if x["status"] == s] for s in GOLD_STATUS}
    c = {s: [x for x in ans["cand"] if x["status"] == s] for s in CAND_STATUS}
    mode = f" / {ex.mode}" if ex.mode else ""
    lines = [
        f"# Semantic match: {ex.stem}", "",
        "Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.",
        "",
        "| | |", "|---|---|",
        f"| Extraction | `{common.rel(ex.path)}` |",
        f"| Extractor | {ex.provider} / {ex.model}{mode} |",
        f"| Handbook · topic · modality | {ex.handbook} · {ex.topic} · {ex.modality} |",
        f"| Gold set | `{job.hashes['gold_set']}` ({len(gold_rules)} rules) |",
        f"| Scope notes | {('`' + job.hashes['scope_notes'] + '`') if job.hashes['scope_notes'] else 'none'} |",
        f"| Judge | {info.get('preset')} ({info.get('how')}) · run `{info.get('run')}` |",
        f"| Gold rules | {len(g['covered'])} covered, {len(g['partial'])} partial, {len(g['missing'])} missing |",
        f"| Extracted rules ({len(crules)}) | " + ", ".join(f"{len(c[s])} {s.replace('_', ' ')}" for s in CAND_STATUS) + " |",
        "",
    ]
    if ans["_warnings"]:
        lines += ["## Problems in the judge's answer (corrected)", ""] + [f"- {_md(w)}" for w in ans["_warnings"]] + [""]
    lines += [f"## Partial gold rules ({len(g['partial'])})", ""]
    for x in g["partial"]:
        lines += [f"- **{x['id']}** ({x['dim'] or '?'}; {x['type'] or '?'}): {x['why']}",
                  f"  - gold: {_md(gold_rules[x['id']].get('statement'))}"]
        lines += [f"  - {_md(cst(cid))}" for cid in x["by"]]
    lines += ["", f"## Conflicting extracted rules ({len(c['conflict'])})", ""]
    for x in c["conflict"]:
        lines += [f"- **{_md(cst(x['id']))}** ({x['dim'] or '?'}; {x['type'] or '?'}): {x['why']}"]
        lines += [f"  - gold {gid}: {_md(gold_rules[gid].get('statement'))}" for gid in x["gold"]]
    lines += ["", f"## Missing gold rules ({len(g['missing'])})", ""]
    lines += [f"- {x['id']}: {_md(gold_rules[x['id']].get('statement'))}" for x in g["missing"]] or ["None."]
    for s, title in (("duplicate", "Duplicates"), ("out_of_scope", "Out of scope"), ("extra", "Extra (no gold equivalent)")):
        lines += ["", f"## {title} ({len(c[s])})", ""]
        lines += [f"- {_md(cst(x['id']))}" + (f" — {_md(x['why'])}" if x["why"] else "") for x in c[s]] or ["None."]
    lines += ["", f"## Covered gold rules ({len(g['covered'])})", ""]
    lines += [f"- {x['id']} ← {', '.join(x['by'])}" for x in g["covered"]] or ["None."]
    lines += ["", "## Vocabulary mapping", ""]
    if ans["vocab_map"]:
        lines += ["| Extracted term | Gold term |", "|---|---|"]
        lines += [f"| {_md(v['cand'])} | {_md(v['gold'] or '(no gold equivalent)')} |" for v in ans["vocab_map"]]
    else:
        lines.append("None.")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- calls

def cost(usage, price, batch):
    """Estimated USD of one call from its usage: cache writes at 1.25x input (5-minute TTL) or 2x
    (1-hour TTL), cache reads at the preset's cache-read price; batch calls at half price."""
    if not price:
        return None
    inp, out = price[0], price[1]
    read = price[2] if len(price) > 2 else inp * 0.1
    cc = usage.get("cache_creation") or {}
    w1h = cc.get("ephemeral_1h_input_tokens") or 0
    w5m = cc.get("ephemeral_5m_input_tokens") or (0 if cc else usage.get("cache_creation_input_tokens") or 0)
    total = ((usage.get("input_tokens") or 0) * inp + w5m * inp * 1.25 + w1h * inp * 2
             + (usage.get("cache_read_input_tokens") or 0) * read + (usage.get("output_tokens") or 0) * out) / 1e6
    return round(total * (0.5 if batch else 1), 4)


def record_message(job, raw, how, price, seconds=None, request_id=""):
    """Save one answer (a message as a dict); write 2_match.*; return the call record."""
    os.makedirs(job.folder, exist_ok=True)
    json.dump(raw, open(os.path.join(job.folder, "response.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    content = raw.get("content") or []
    text = "".join(b.get("text", "") for b in content if b.get("type") == "text")
    reasoning = "\n\n".join(b.get("thinking", "") for b in content if b.get("type") == "thinking" and b.get("thinking"))
    open(os.path.join(job.folder, "output.txt"), "w", encoding="utf-8").write(text)
    if reasoning:
        open(os.path.join(job.folder, "reasoning.txt"), "w", encoding="utf-8").write(reasoning)
    usage = raw.get("usage") or {}
    rec = {"custom_id": job.custom_id, "extraction": common.rel(job.ex.path), "how": how,
           "stop_reason": raw.get("stop_reason"), "model": raw.get("model"),
           "input_tokens": usage.get("input_tokens") or 0,
           "cache_write_tokens": usage.get("cache_creation_input_tokens") or 0,
           "cache_read_tokens": usage.get("cache_read_input_tokens") or 0,
           "output_tokens": usage.get("output_tokens") or 0, "cost_usd": cost(usage, price, how == "batch"),
           "seconds": seconds, "request_id": request_id}
    if raw.get("stop_reason") in ("max_tokens", "refusal"):
        rec["error"] = f"stopped: {raw.get('stop_reason')}"
        return rec
    data = parse_json(text)
    if not isinstance(data, dict) or not isinstance(data.get("gold"), list):
        rec["error"] = "answer is not the match JSON"
        return rec
    n_cand = len([r for r in job.cand.get("rules", []) if isinstance(r, dict)])
    ans = normalize(data, job.gold.get("rules", []), n_cand)
    ans["_judge"] = {"preset": job.hashes.get("preset"), "run": os.path.basename(os.path.dirname(job.folder)),
                     "how": how, **job.hashes}
    os.makedirs(job.out_dir, exist_ok=True)
    json.dump(ans, open(os.path.join(job.out_dir, "2_match.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(job.out_dir, "2_match.md"), "w", encoding="utf-8").write(
        match_markdown(job, ans, {"preset": job.hashes.get("preset"), "how": how, "run": ans["_judge"]["run"]}))
    rec["warnings"] = len(ans["_warnings"])
    rec["gold"] = {s: sum(x["status"] == s for x in ans["gold"]) for s in GOLD_STATUS}
    return rec


def set_cache_ttl(model, ttl):
    """Make every request the model builds (regular and batch) use this cache TTL on its breakpoints.
    Set once per run, before any thread starts."""
    if ttl and model.provider == "anthropic":
        base = type(model).request
        model.request = lambda content, system=None, json_schema=None: with_ttl(base(model, content, system, json_schema), ttl)


def call_sync(model, job, judge):
    """One request through the regular API (streamed, with the preset's fallbacks)."""
    try:
        r = model.complete(job.content, system=judge.system, json_schema=judge.schema)
    except ModelError as e:
        os.makedirs(job.folder, exist_ok=True)
        open(os.path.join(job.folder, "error.txt"), "w", encoding="utf-8").write(str(e) + "\n")
        return {"custom_id": job.custom_id, "extraction": common.rel(job.ex.path), "how": "sync", "error": str(e)}
    return record_message(job, r.raw, "sync", model.price, r.seconds, r.request_id)


def batch_params(model, job, judge):
    kw = model.request(job.content, system=judge.system, json_schema=judge.schema)
    return {k: v for k, v in kw.items() if k not in BATCH_UNSUPPORTED}


def batch_backend(model):
    """Which batch API the preset uses: its `batch` setting, else anthropic for an Anthropic API
    preset; None when it has none."""
    if model.settings.get("batch"):
        return model.settings["batch"]
    return "anthropic" if model.provider == "anthropic" and not model.settings.get("base_url") else None


# ---------------------------------------------------------------- OpenRouter's Batch API

SUBMIT_402_WAIT, SUBMIT_402_TRIES = 600, 72   # up to 12 hours of waiting for credit to free up


def _openrouter(model, method, path, **kw):
    import requests
    key = os.environ.get(model.settings.get("api_key_env", "OPENROUTER_API_KEY"))
    url = model.settings["base_url"].rstrip("/") + "/v1" + path
    r = requests.request(method, url, headers={"Authorization": f"Bearer {key}"}, timeout=600, **kw)
    if r.status_code >= 400:
        raise ModelError(f"OpenRouter {method} {path}: HTTP {r.status_code}: {r.text[:800]}")
    return r.json()


def openrouter_submit(model, jobs, judge):
    """POST /api/v1/batches with endpoint /v1/messages: one model for the batch; each request body is
    the Messages request without model and extra_body; provider routing at the top level (a provider
    inside a body does not pin the batch; only `only`, `ignore` and `allow_fallbacks` are accepted)."""
    routing = ((model.params.get("extra_body") or {}).get("provider") or {})
    body = {"endpoint": "/v1/messages", "model": model.model, "completion_window": "24h"}   # before requests
    provider = {k: v for k, v in routing.items() if k in ("only", "ignore", "allow_fallbacks")}
    if provider:
        body["provider"] = provider
    body["requests"] = [{"custom_id": j.custom_id,
                         "body": {k: v for k, v in batch_params(model, j, judge).items() if k not in ("model", "extra_body")}}
                        for j in jobs]
    for attempt in range(SUBMIT_402_TRIES):   # 402: the credit is held by batches in flight; wait for them to settle
        try:
            return _openrouter(model, "POST", "/batches", json=body)["id"]
        except ModelError as e:
            if "HTTP 402" not in str(e) or attempt == SUBMIT_402_TRIES - 1:
                raise
            print(f"  {time.strftime('%H:%M:%S')} not enough free credit for this batch yet ({str(e)[50:170]}); "
                  f"retrying in {SUBMIT_402_WAIT // 60} min", flush=True)
            time.sleep(SUBMIT_402_WAIT)


def openrouter_wait(model, batch_id):
    misses = 0
    while True:
        try:
            b = _openrouter(model, "GET", f"/batches/{batch_id}")
            misses = 0
        except ModelError as e:   # a just-submitted batch can 404 for a moment; servers can blip
            misses += 1
            if misses > 10 or not any(code in str(e) for code in ("HTTP 404", "HTTP 5", "HTTP 429")):
                raise
            print(f"  {time.strftime('%H:%M:%S')} status not available yet ({str(e)[:80]}); retrying", flush=True)
            time.sleep(POLL_SECONDS)
            continue
        n = b.get("request_counts") or {}
        print(f"  {time.strftime('%H:%M:%S')} {b.get('status')}: {n.get('completed', 0)} completed, "
              f"{n.get('failed', 0)} failed, of {n.get('total', '?')}", flush=True)
        if b.get("status") in OR_FINAL:
            return b
        time.sleep(POLL_SECONDS)


def openrouter_results(model, batch_id):
    """Every result entry ({custom_id, response: {status_code, request_id, body}, error}), page by page."""
    cursor = None
    while True:
        page = _openrouter(model, "GET", f"/batches/{batch_id}/results",
                           params={"limit": 500, **({"cursor": cursor} if cursor else {})})
        yield from page.get("data") or []
        if not page.get("has_more"):
            return
        cursor = page.get("next_cursor")


def report_progress(done, total, rec):
    status = rec.get("error") or ", ".join(f"{v} {k}" for k, v in rec.get("gold", {}).items())
    extra = f", ${rec['cost_usd']}" if rec.get("cost_usd") else ""
    cache = f", cache read {rec.get('cache_read_tokens', 0):,}" if "cache_read_tokens" in rec else ""
    print(f"  [{done}/{total}] {rec['extraction']}: {status}{cache}{extra}", flush=True)


# ---------------------------------------------------------------- dry run

def estimate(jobs, judge, model, batch):
    """Token and cost estimate: 4 characters per token; output (answer and thinking) about 45 tokens
    per gold rule + 60 per extracted rule + 1,500, as measured on 7 requests (2026-12-06); in batch
    mode, 1 in 5 batched requests misses the cache and writes it again (as 1 of 5 did in the test)."""
    price = model.price or [0, 0, 0]
    inp, out, read = price[0], price[1], (price[2] if len(price) > 2 else price[0] * 0.1)
    fixed = (len(judge.system) + len(job_text(jobs[0], 0))) // 4
    groups, total, rows = {}, 0.0, []
    for i, j in enumerate(jobs):
        g_tok = len(job_text(j, 1)) // 4
        c_tok = len(job_text(j, 2)) // 4
        n_g, n_c = len(j.gold.get("rules", [])), len(j.cand.get("rules", []))
        out_tok = 45 * n_g + 60 * n_c + 1500
        first = j.group not in groups
        groups.setdefault(j.group, 0)
        groups[j.group] += 1
        if first:   # writes the cache (2x for the 1-hour TTL in batch mode, 1.25x in sync), regular price
            c = ((fixed + g_tok) * inp * (2 if batch else 1.25) + c_tok * inp + out_tok * out) / 1e6
        else:       # reads it (in a batch, 1 in 5 writes it again); batch requests at half price
            cached = (0.8 * read + 0.2 * inp * 2) if batch else read
            c = ((fixed + g_tok) * cached + c_tok * inp + out_tok * out) / 1e6 * (0.5 if batch else 1)
        total += c
        rows.append((fixed + g_tok + c_tok, out_tok))
    ins = [r[0] for r in rows]
    outs = [r[1] for r in rows]
    print(f"  input per request: ~{min(ins):,}-{max(ins):,} tokens (avg ~{sum(ins) // len(ins):,}), "
          f"of which ~{fixed:,} instructions + the gold set are cached")
    print(f"  output per request (answer + thinking, guessed): ~{min(outs):,}-{max(outs):,} tokens")
    print(f"  {len(groups)} gold set group(s): " + ", ".join(f"{h} {t} ({n})" for (h, t), n in groups.items()))
    print(f"  estimated cost: ~${total:.2f} ({'batch: one cache-writing request per group at regular price, the rest at half price' if batch else 'regular API'})")
    return total


def job_text(job, k):
    return job.content[k]["text"]


# ---------------------------------------------------------------- main

def write_meta(folder, meta):
    json.dump(meta, open(os.path.join(folder, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def totals(calls, model):
    ok = [c for c in calls if "input_tokens" in c]
    return {"calls": len(calls), "failed": sum(1 for c in calls if c.get("error")),
            "input_tokens": sum(c["input_tokens"] for c in ok),
            "cache_write_tokens": sum(c["cache_write_tokens"] for c in ok),
            "cache_read_tokens": sum(c["cache_read_tokens"] for c in ok),
            "output_tokens": sum(c["output_tokens"] for c in ok),
            "cost_usd": round(sum(c["cost_usd"] or 0 for c in ok), 4) if model.price else None}


def truncated(rec):
    return rec.get("stop_reason") == "max_tokens"


def report_failures(calls, folder, model):
    """List the requests that hit the output cap and those that failed otherwise, on screen and in
    truncated.md in the run folder. Nothing is retried automatically: re-running the command sends
    every extraction without a 2_match.json; --set max_tokens=... raises the cap."""
    cut = [c for c in calls if truncated(c)]
    other = [c for c in calls if c.get("error") and not truncated(c)]
    cap = model.params.get("max_tokens", MAX_TOKENS)
    lines = [f"# Requests to decide on: {os.path.basename(folder)}", "",
             f"Output cap: {cap:,} tokens per request. Nothing was retried automatically. Each truncated answer is "
             "kept in its request folder (output.txt, response.json); no 2_match.json was written for it.", "",
             f"## Hit the output cap ({len(cut)})", ""]
    lines += [f"- {c['custom_id']}: `{c['extraction']}` ({c.get('output_tokens', '?'):,} output tokens)" if isinstance(
        c.get("output_tokens"), int) else f"- {c['custom_id']}: `{c['extraction']}`" for c in cut] or ["None."]
    lines += ["", f"## Failed otherwise ({len(other)})", ""]
    lines += [f"- {c['custom_id']}: `{c['extraction']}`: {str(c.get('error'))[:300]}" for c in other] or ["None."]
    lines += ["", "To retry, re-run the same command: it sends only extractions without a 2_match.json. For the "
              "truncated ones, add a higher cap, e.g. `--set max_tokens=64000`, and name them with the extraction "
              "paths above (or use the --all filters)."]
    open(os.path.join(folder, "truncated.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"\nhit the output cap: {len(cut)}; failed otherwise: {len(other)} (nothing retried; see "
          f"{common.rel(os.path.join(folder, 'truncated.md'))})")
    for c in cut:
        print(f"  cap   {c['extraction']}")
    for c in other:
        print(f"  error {c['extraction']}: {str(c.get('error'))[:120]}")


def submit_batch(model, backend, jobs, judge):
    if backend == "openrouter":
        return openrouter_submit(model, jobs, judge)
    return model.client.messages.batches.create(
        requests=[{"custom_id": j.custom_id, "params": batch_params(model, j, judge)} for j in jobs]).id


def run_batch(model, backend, jobs, judge, meta, folder, warm=True, per_group=True):
    """Per gold set, in order (per_group): one request through the regular API writes the gold set's
    cache, then the gold set's other requests go in one batch, which is waited for and collected
    before the next gold set starts. This keeps the credit a provider reserves for one batch small,
    and each batch runs right after its cache was written. per_group=False: every cache-writing
    request first, then one batch for everything."""
    groups = {}
    for j in jobs:
        groups.setdefault(j.group, []).append(j)
    units = list(groups.values()) if per_group else [jobs]
    calls = meta.setdefault("calls", [])
    batches = meta.setdefault("batches", [])
    for u, unit in enumerate(units, 1):
        label = f"{unit[0].ex.handbook}/{unit[0].ex.topic}" if per_group else "all"
        print(f"== {label} ({u}/{len(units)}): {len(unit)} request(s)", flush=True)
        rest = unit
        if warm:   # the first request of each gold set, alone, through the regular API writes its cache
            firsts, seen = [], set()
            for j in unit:
                if j.group not in seen:
                    seen.add(j.group)
                    firsts.append(j)
            done = []
            for k, j in enumerate(firsts, 1):
                rec = call_sync(model, j, judge)
                report_progress(k, len(firsts), rec)
                calls.append(rec)
                if not rec.get("error") or truncated(rec):   # a truncated answer is logged, not re-sent
                    done.append(j)
            rest = [j for j in unit if j not in done]   # a cache-writing request that failed otherwise goes in the batch
            write_meta(folder, meta)
        if not rest:
            continue
        batch_id = submit_batch(model, backend, rest, judge)
        entry = {"group": label, "batch_id": batch_id, "jobs": [j.custom_id for j in rest], "collected": False}
        batches.append(entry)
        write_meta(folder, meta)
        print(f"batch {batch_id} ({backend}): {len(rest)} request(s) submitted; if this wait is interrupted, "
              f"continue with --resume {common.rel(folder)}", flush=True)
        calls += collect_batch(model, backend, batch_id, {j.custom_id: j for j in rest}, entry)
        entry["collected"] = True
        write_meta(folder, meta)
    return calls


def collect_batch(model, backend, batch_id, by_id, entry):
    """Wait for a batch, save its answers, and return the call records; the batch's status (and, for
    OpenRouter, its billed usage) go into entry."""
    if backend == "openrouter":
        return collect_openrouter(model, batch_id, by_id, entry)
    client = model.client
    while True:
        b = client.messages.batches.retrieve(batch_id)
        n = b.request_counts
        print(f"  {time.strftime('%H:%M:%S')} {b.processing_status}: {n.succeeded} succeeded, {n.errored} errored, "
              f"{n.processing} processing", flush=True)
        if b.processing_status == "ended":
            entry["status"] = "ended"
            break
        time.sleep(POLL_SECONDS)
    calls = []
    for k, res in enumerate(client.messages.batches.results(batch_id), 1):
        job = by_id.get(res.custom_id)
        if job is None:
            continue
        if res.result.type == "succeeded":
            rec = record_message(job, res.result.message.to_dict(), "batch", model.price)
        else:
            err = getattr(getattr(res.result, "error", None), "error", None) or getattr(res.result, "error", None)
            rec = {"custom_id": job.custom_id, "extraction": common.rel(job.ex.path), "how": "batch",
                   "error": f"{res.result.type}: {err}"}
        report_progress(k, len(by_id), rec)
        calls.append(rec)
    return calls


def collect_openrouter(model, batch_id, by_id, entry):
    b = openrouter_wait(model, batch_id)
    entry["status"], entry["usage"] = b.get("status"), b.get("usage")   # usage.cost: OpenRouter's bill
    if b.get("error"):
        entry["error"] = b["error"]
    calls = []
    for k, entry in enumerate(openrouter_results(model, batch_id), 1):
        job = by_id.get(entry.get("custom_id"))
        if job is None:
            continue
        resp = entry.get("response") or {}
        body = resp.get("body") if isinstance(resp, dict) and "body" in resp else resp
        if isinstance(body, dict) and "content" in body:
            rec = record_message(job, body, "batch", model.price, request_id=resp.get("request_id", ""))
        else:
            rec = {"custom_id": job.custom_id, "extraction": common.rel(job.ex.path), "how": "batch",
                   "error": f"{entry.get('error') or resp}"}
        report_progress(k, len(by_id), rec)
        calls.append(rec)
    missing = set(by_id) - {c["custom_id"] for c in calls}
    for cid in sorted(missing):
        calls.append({"custom_id": cid, "extraction": common.rel(by_id[cid].ex.path), "how": "batch",
                      "error": f"no result (batch {b.get('status')})"})
    return calls


def run_sync(model, jobs, judge, workers):
    calls, groups = [], {}
    for j in jobs:
        groups.setdefault(j.group, []).append(j)
    done = 0
    for group in groups.values():
        rec = call_sync(model, group[0], judge)   # alone: writes the cache
        done += 1
        report_progress(done, len(jobs), rec)
        calls.append(rec)
        with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            for rec in pool.map(lambda j: call_sync(model, j, judge), group[1:]):
                done += 1
                report_progress(done, len(jobs), rec)
                calls.append(rec)
    return calls


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("extractions", nargs="*", help="extraction JSON files under extraction_outputs/")
    ap.add_argument("--all", action="store_true", help="every extraction under extraction_outputs/ (filters below)")
    ap.add_argument("--handbook", help="with --all: only this handbook (mto, ca, tx)")
    ap.add_argument("--topic", help="with --all: only this topic")
    ap.add_argument("--modality", choices=common.MODALITIES, help="with --all: only this modality")
    ap.add_argument("--extractor", help="with --all: only extractors whose folder contains this text")
    ap.add_argument("--sync", action="store_true", help="the regular API instead of the Batches API (quick runs)")
    ap.add_argument("--workers", type=int, default=4, help="--sync: requests in parallel per gold set (default 4)")
    ap.add_argument("--no-warm", action="store_true", help="batch: skip the cache-writing request per gold set")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"preset in drbench/models/models.yaml (default {DEFAULT_MODEL})")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="override a model param")
    ap.add_argument("--force", action="store_true", help="also extractions that already have a 2_match.json")
    ap.add_argument("--out-dir", help="write 2_match.* here (one extraction only), e.g. for testing")
    ap.add_argument("--out-root", help="write each extraction's 2_match.* under this folder, in the same "
                                       "<extractor>/<stem>/ layout as evaluation_outputs/ (e.g. for a test batch)")
    ap.add_argument("--one-batch", action="store_true",
                    help="batch: every cache-writing request first, then one batch for all (default: one batch per "
                         "gold set, one after another, which keeps the credit reserved at once small)")
    ap.add_argument("--dry-run", action="store_true", help="build and save the requests, estimate cost, call nothing")
    ap.add_argument("--resume", metavar="RUN_FOLDER", help="collect the results of a batch run that was interrupted")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

    judge = prompts.load(JUDGE_PROMPT)
    overrides = {"max_tokens": MAX_TOKENS}
    for kv in a.set:
        k, v = kv.split("=", 1)
        try:
            overrides[k] = json.loads(v)
        except ValueError:
            overrides[k] = v

    if a.resume:
        folder = os.path.abspath(a.resume)
        meta = json.load(open(os.path.join(folder, "meta.json"), encoding="utf-8"))
        if meta.get("batch_id") and not meta.get("batches"):   # a run from before per-gold-set batches
            meta["batches"] = [{"group": "all", "batch_id": meta.pop("batch_id"), "jobs": meta.pop("batch_jobs"),
                                "collected": False}]
        pending = [b for b in meta.get("batches", []) if not b.get("collected")]
        if not pending:
            raise SystemExit("that run has no batch left to collect; gold sets never submitted are run by repeating "
                             "the original command (finished extractions are skipped)")
        model = get_model(meta["preset"], **meta.get("overrides", {}))
        set_cache_ttl(model, meta.get("cache_ttl") if meta.get("cache_ttl") != "5m" else None)
        listed = {j["custom_id"]: j for j in json.load(open(os.path.join(folder, "jobs.json"), encoding="utf-8"))}
        calls = meta.setdefault("calls", [])
        for entry in pending:
            by_id = {}
            for cid in entry["jobs"]:
                info = listed[cid]
                job, _ = load_job(os.path.join(common.ROOT, info["extraction"]), int(cid[1:]), folder, info.get("out_dir"))
                job.hashes["preset"] = meta["preset"]
                by_id[cid] = job
            print(f"== collecting {entry['group']}: batch {entry['batch_id']}", flush=True)
            calls += collect_batch(model, meta.get("batch_backend", "anthropic"), entry["batch_id"], by_id, entry)
            entry["collected"] = True
            write_meta(folder, meta)
        meta["totals"] = totals(calls, model)
        meta["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
        write_meta(folder, meta)
        print(f"-> {common.rel(folder)}  totals: {meta['totals']}")
        report_failures(calls, folder, model)
        print("gold sets that were never submitted: repeat the original command (finished extractions are skipped)")
        return

    if a.out_dir and (a.all or len(a.extractions) != 1):
        ap.error("--out-dir takes exactly one extraction")
    if a.out_dir and a.out_root:
        ap.error("use --out-dir or --out-root, not both")
    paths = common.all_extractions() if a.all else [os.path.abspath(p) for p in a.extractions]
    if not paths:
        ap.error("give extraction files or --all")
    if a.all:
        exs = [common.Extraction(p) for p in paths]
        paths = [e.path for e in exs if (not a.handbook or e.handbook == a.handbook) and (not a.topic or e.topic == a.topic)
                 and (not a.modality or e.modality == a.modality) and (not a.extractor or a.extractor in e.extractor)]

    model = get_model(a.model, **overrides)
    batch = not a.sync
    backend = batch_backend(model) if batch else None
    if batch and not backend:
        raise SystemExit(f"{a.model} has no batch API (a preset with batch: anthropic or openrouter); or use --sync")
    ttl = "1h" if batch else None

    label = "-".join(["all"] + [x for x in (a.handbook, a.topic, a.modality) if x]) if a.all else (common.Extraction(paths[0]).stem if len(paths) == 1 else f"{len(paths)}-extractions")
    name = f"{time.strftime('%Y%m%d-%H%M%S')}-eval-match-{label}" + ("-dry" if a.dry_run else "")
    folder = os.path.join(RUNS, name)

    jobs, skipped = [], 0
    for i, p in enumerate(paths, 1):
        out = os.path.abspath(a.out_dir) if a.out_dir else None
        if a.out_root:
            ex = common.Extraction(p)
            out = os.path.join(os.path.abspath(a.out_root), *ex.extractor.split("/"), ex.stem)
        job, notes = load_job(p, i, folder, out)
        if not a.force and os.path.exists(os.path.join(job.out_dir, "2_match.json")):
            skipped += 1
            continue
        job.content = build_content(judge, gold_text(job.gold, job.ex.handbook, notes), cand_text(job.cand))
        job.hashes["preset"] = a.model
        jobs.append(job)
    jobs.sort(key=order_key)
    if skipped:
        print(f"{skipped} extraction(s) skipped: they already have a 2_match.json (--force to redo)")
    if not jobs:
        print("nothing to do")
        return

    os.makedirs(folder)
    shutil.copytree(JUDGE_PROMPT, os.path.join(folder, "prompt"))
    for j in jobs:
        os.makedirs(j.folder, exist_ok=True)
        open(os.path.join(j.folder, "request.md"), "w", encoding="utf-8").write(
            f"# system\n\n{judge.system}\n\n# user\n\n" + messages.preview(j.content))
    json.dump([{"custom_id": j.custom_id, "extraction": common.rel(j.ex.path), "out_dir": j.out_dir,
                "group": f"{j.ex.handbook}/{j.ex.topic}", "modality": j.ex.modality, **j.hashes} for j in jobs],
              open(os.path.join(folder, "jobs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    meta = {"run": name, "stage": 2, "started": time.strftime("%Y-%m-%d %H:%M:%S"), "git": git_commit(),
            **model.describe(), "overrides": overrides, "judge_prompt_sha256": judge.sha256,
            "how": "batch" if batch else "sync", "batch_backend": backend, "cache_ttl": ttl or "5m",
            "warm": batch and not a.no_warm, "per_group_batches": batch and not a.one_batch,
            "extractions": len(jobs), "dry_run": a.dry_run,
            "script_sha256": common.sha256_of(os.path.abspath(__file__), os.path.join(HERE, "common.py"))}
    write_meta(folder, meta)

    print(f"{name}: {len(jobs)} extraction(s), judge {a.model}, {'batch' if batch else 'sync'}")
    if a.dry_run:
        meta["estimated_cost_usd"] = round(estimate(jobs, judge, model, batch), 2)
        if batch and model.price:   # what a provider may reserve for one batch: every request at the output cap
            sizes = {}
            for j in jobs:
                sizes[j.group] = sizes.get(j.group, 0) + 1
            n = max(sizes.values()) - 1 if not a.one_batch else len(jobs) - len(sizes)
            cap = model.params.get("max_tokens", MAX_TOKENS)
            print(f"  output cap {cap:,} tokens per request; largest batch {n} request(s), worst-case reservation "
                  f"~${n * (cap * model.price[1] + 20000 * model.price[0]) / 1e6 * 0.5:.0f} "
                  f"({'one batch per gold set, one after another' if not a.one_batch else 'one batch for all'})")
        write_meta(folder, meta)
        print(f"-> requests saved in {common.rel(folder)} (nothing sent)")
        return

    set_cache_ttl(model, ttl)
    calls = run_batch(model, backend, jobs, judge, meta, folder, warm=not a.no_warm, per_group=not a.one_batch) if batch \
        else run_sync(model, jobs, judge, a.workers)
    meta["calls"], meta["totals"] = calls, totals(calls, model)
    meta["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    write_meta(folder, meta)
    print(f"-> {common.rel(folder)}  totals: {meta['totals']}")
    report_failures(calls, folder, model)


if __name__ == "__main__":
    main()
