"""Stage 3 of the candidate check pipeline: field agreement (see candidate_check_pipeline_plan.md).

For every gold rule that stage 2 matched (`covered` or `partial`, with the extracted rules in its
`by` list), compares the rule's fields with the extracted rules' fields. No LLM calls. These are
form-level, secondary metrics, read next to coverage: they average over matched rules only.

Inputs, for one extraction:
  evaluation_outputs/<extractor>/<stem>/1b_format_corrected.json   extracted rules (stage 1b); the
                                                                   stage 2 id Ck is rules[k-1]
  evaluation_outputs/<extractor>/<stem>/2_match.json               stage 2's answer: vocab_map, gold, cand
  gold_set/<handbook>/<topic>/gold_set.json
  corpus/<handbook>/*.html                                         block ids, sections, figures

Per matched gold rule (a "match": the gold rule and the extracted rules that cover it):
  modal        per pair: exact; same polarity (MUST/SHOULD/MAY/MAY ONLY vs MUST NOT/SHOULD NOT);
               strength on the scale MUST(NOT)=3 > SHOULD(NOT)=2 > MAY/MAY ONLY=1: same, stronger, weaker
  force        per pair: exact
  actor        per pair: same actor family (the head term followed through the vocabulary
               definitions to the actor it is a role of: PASSER, "The driver making a PASS" -> DRIVER);
               the head term itself (its first CAPITALS term, the extracted one mapped through
               vocab_map) is the gold one; and the whole actor, terms mapped, is the same
  evidence     per match, extracted citations pooled over the match's rules: precision, recall and
               Jaccard of block ids against the gold rule's; the same at section level (a block's
               section = the nearest h1-h3 heading before it). Sentence ids count as their block.
               n/a for no-handbook; for no-images, figure and caption ids are removed from the gold
               citations first (the no-image input strips whole figures)
  vague terms  per match: share of the gold rule's vague terms found among the extracted rules'
               (recall), and the reverse (precision); two terms match when one contains the other
               or their words overlap enough (see same_term)
  penalty      per match: kept (the gold rule has a penalty and an extracted rule has one); added
               (an extracted rule has a penalty the gold rule doesn't)
Per extraction:
  vocabulary   gold terms mapped (share); extracted terms with no gold equivalent; gold terms
               split over several extracted terms

Writes, in evaluation_outputs/<extractor>/<stem>/:
  3_fields.json   all of the above, per match and per extraction
  3_fields.md     readable report: summary table, disagreements, vocabulary mapping
With --all also evaluation_outputs/fields_summary.md and .csv.

Usage:
  python error_check_pipelines/candidate/field_agreement.py <extraction.json> ... | --all
  python error_check_pipelines/candidate/field_agreement.py <extraction.json> --match M.json --out-dir DIR
         (one extraction, a match file from elsewhere, e.g. for testing; nothing is written to
          evaluation_outputs/)
"""
import argparse
import csv
import datetime
import difflib
import json
import os
import re
import statistics
import sys
from collections import defaultdict
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

STRENGTH = {"MUST": 3, "MUST NOT": 3, "SHOULD": 2, "SHOULD NOT": 2, "MAY": 1, "MAY ONLY": 1}
NEGATIVE = {"MUST NOT", "SHOULD NOT"}
CAPS_WORD = r"\b[A-Z][A-Z'\-]*[A-Z]\b"
CAPS_PHRASE = re.compile(CAPS_WORD + r"(?: " + CAPS_WORD + r")*")
MATCHED = ("covered", "partial")


# ---------------------------------------------------------------- corpus: blocks, sections, figures

class _CorpusParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []            # (tag, id or None, in_figure)
        self.section = None
        self.block_of, self.section_of, self.figure_ids = {}, {}, set()

    def handle_starttag(self, tag, attrs):
        eid = dict(attrs).get("id")
        in_fig = tag == "figure" or bool(self.stack and self.stack[-1][2])
        if tag in ("h1", "h2", "h3") and eid:
            self.section = eid
        if eid:
            if tag == "span":  # a sentence: cited as its block
                parent = next((i for _, i, _ in reversed(self.stack) if i and i in self.section_of), None)
                self.block_of[eid] = parent or eid
            else:
                self.block_of[eid] = eid
                self.section_of[eid] = self.section or eid
            if in_fig:
                self.figure_ids.add(eid)
        if tag not in ("br", "img", "hr", "meta", "link", "input", "source", "col", "area", "wbr"):
            self.stack.append((tag, eid, in_fig))

    def handle_endtag(self, tag):
        for k in range(len(self.stack) - 1, -1, -1):
            if self.stack[k][0] == tag:
                del self.stack[k:]
                break


class Corpus:
    _cache = {}

    def __init__(self, handbook):
        p = _CorpusParser()
        import glob
        for path in sorted(glob.glob(os.path.join(common.ROOT, "corpus", handbook, "*.html"))):
            p.stack, p.section = [], None
            p.feed(open(path, encoding="utf-8").read())
        self.block_of, self.section_of, self.figure_ids = p.block_of, p.section_of, p.figure_ids

    @classmethod
    def get(cls, handbook):
        if handbook not in cls._cache:
            cls._cache[handbook] = cls(handbook)
        return cls._cache[handbook]

    def blocks(self, ids):
        """Cited ids as block ids (sentence ids → their block); ids not in the corpus are kept as is."""
        return {self.block_of.get(str(i), str(i)) for i in ids}

    def sections(self, blocks):
        return {self.section_of.get(b, "?" + b) for b in blocks}


# ---------------------------------------------------------------- helpers

def _s(r, k):
    v = r.get(k, "") if isinstance(r, dict) else ""
    return v if isinstance(v, str) else ""


def _norm(text):
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", text.lower()).split())


def same_term(a, b):
    """Whether two vague terms are the same, allowing for different wording: after lowercasing and
    removing punctuation, one contains the other, or at least half of the words of the shorter one
    are in the longer one, or the strings are 80% similar."""
    a, b = _norm(a), _norm(b)
    if not a or not b:
        return False
    if a in b or b in a:
        return True
    wa, wb = set(a.split()), set(b.split())
    stop = {"the", "a", "an", "to", "of", "is", "it", "and", "or", "as", "be", "in", "on"}
    ka, kb = wa - stop or wa, wb - stop or wb
    if len(ka & kb) >= max(1, 0.5 * min(len(ka), len(kb))):
        return True
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.8


def _prf(found, wanted):
    """Precision, recall and Jaccard of two sets; None where a denominator is empty."""
    inter = len(found & wanted)
    return (inter / len(found) if found else None,
            inter / len(wanted) if wanted else None,
            inter / len(found | wanted) if found | wanted else None)


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(statistics.mean(xs), 4) if xs else None


def _rate(flags):
    flags = [f for f in flags if f is not None]
    return round(sum(flags) / len(flags), 4) if flags else None


class VocabMap:
    """stage 2's vocab_map: extracted term -> gold term (None: no gold equivalent)."""

    def __init__(self, rows):
        self.map = {}
        for row in rows or []:
            if isinstance(row, dict) and isinstance(row.get("cand"), str):
                g = row.get("gold")
                self.map[row["cand"].strip().upper()] = g.strip().upper() if isinstance(g, str) and g.strip() else None

    def to_gold(self, term):
        t = term.upper()
        for key in (t, t[:-1] if t.endswith("S") else None, t[:-2] if t.endswith("ES") else None):
            if key and key in self.map:
                return self.map[key] or t
        return t


def _first_term_in(text, terms, exclude=None):
    """The term (from `terms`) that appears first in `text`, as a word, plural allowed; or None."""
    low, best = text.lower(), None
    for k in terms:
        if k == exclude or not k:
            continue
        m = re.search(r"(?<![a-z])" + re.escape(k.lower()) + r"(?:s|es)?(?![a-z])", low)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), k)
    return best[1] if best else None


class ActorFamily:
    """Which actor a vocabulary term is a role of, read from the definitions: a term whose definition
    names another gold term first is a role of that term (PASSER, "The driver making a PASS." -> DRIVER).
    An extracted term with no gold equivalent is resolved through its own definition ("BEING PASSED:
    The driver who is being overtaken." -> DRIVER)."""

    def __init__(self, gold_vocab, cand_vocab):
        self.gdefs = {_s(v, "term").upper(): _s(v, "definition") for v in gold_vocab if _s(v, "term")}
        self.cdefs = {_s(v, "term").upper(): _s(v, "definition") for v in cand_vocab if isinstance(v, dict) and _s(v, "term")}

    def gold_root(self, term, depth=0):
        d = self.gdefs.get(term)
        nxt = _first_term_in(d, self.gdefs, exclude=term) if d and depth < 4 else None
        return self.gold_root(nxt, depth + 1) if nxt else term

    def of(self, term, side):
        """The root actor of a head term; side is "gold" or "cand" (already mapped through vocab_map)."""
        t = term.upper()
        if side == "cand" and t not in self.gdefs and t in self.cdefs:
            found = _first_term_in(self.cdefs[t], self.gdefs)
            t = found or t
        return self.gold_root(t)


def actor_terms(actor, vmap=None):
    """The CAPITALS terms of an actor, mapped to gold terms; and the actor with its terms mapped."""
    terms = CAPS_PHRASE.findall(actor)
    mapped = [vmap.to_gold(t) if vmap else t for t in terms]
    text = actor
    for t, m in zip(terms, mapped):
        text = text.replace(t, m, 1)
    text = re.sub(r"^(the|a|an)\s+", "", _norm(text))
    head = mapped[0] if mapped else (text.split()[0] if text else "")
    return head, text


# ---------------------------------------------------------------- the comparison

def compare(cand, gold, match, handbook, modality):
    """Field agreement of one extraction. cand, gold: rule sets ({"rules", "vocabulary"});
    match: stage 2's answer. Returns the JSON report body (without the extraction's description)."""
    corpus = Corpus.get(handbook)
    crules = [r for r in cand.get("rules", []) if isinstance(r, dict)]
    grules = {r.get("id"): r for r in gold.get("rules", []) if isinstance(r, dict)}
    vmap = VocabMap(match.get("vocab_map"))
    family = ActorFamily(gold.get("vocabulary", []), cand.get("vocabulary", []))
    warnings = []

    def cand_index(cid):
        m = re.fullmatch(r"C(\d+)", str(cid).strip())
        k = int(m.group(1)) - 1 if m else -1
        if not 0 <= k < len(crules):
            warnings.append(f"stage 2 names {cid!r}, which is not an extracted rule (C1-C{len(crules)})")
            return None
        return k

    def clabel(k):
        rid = _s(crules[k], "id")
        return f"C{k + 1} ({rid})" if rid else f"C{k + 1}"

    statuses = defaultdict(int)
    matches = []
    for g in match.get("gold", []):
        gid = g.get("id")
        statuses[g.get("status", "?")] += 1
        if g.get("status") not in MATCHED:
            continue
        if gid not in grules:
            warnings.append(f"stage 2 names gold rule {gid!r}, which is not in the gold set")
            continue
        ks = [k for k in dict.fromkeys(cand_index(c) for c in g.get("by", []) or []) if k is not None]
        if not ks:
            warnings.append(f"gold rule {gid} is {g.get('status')} but names no extracted rule")
            continue
        gr = grules[gid]
        m = {"gold": gid, "status": g["status"], "cands": [clabel(k) for k in ks], "pairs": []}

        # per pair: modal, force, actor
        gmod, gforce = _s(gr, "modal"), _s(gr, "force")
        ghead, gact = actor_terms(_s(gr, "actor"))
        for k in ks:
            cr = crules[k]
            cmod, cforce = _s(cr, "modal"), _s(cr, "force")
            valid = cmod in STRENGTH and gmod in STRENGTH
            diff = STRENGTH[cmod] - STRENGTH[gmod] if valid else None
            chead, cact = actor_terms(_s(cr, "actor"), vmap)
            m["pairs"].append({
                "cand": clabel(k),
                "stage2": {"status": g["status"], "dim": g.get("dim")},
                "modal": {"gold": gmod, "cand": cmod, "exact": cmod == gmod,
                          "same_polarity": (cmod in NEGATIVE) == (gmod in NEGATIVE) if valid else None,
                          "strength": None if diff is None else "same" if diff == 0 else
                          "stronger" if diff > 0 else "weaker", "valid": cmod in STRENGTH},
                "force": {"gold": gforce, "cand": cforce, "exact": cforce == gforce},
                "actor": {"gold": _s(gr, "actor"), "cand": _s(cr, "actor"), "mapped": cact,
                          "head": chead == ghead, "exact": cact == gact,
                          "family": family.of(chead, "cand") == family.of(ghead, "gold"),
                          "gold_family": family.of(ghead, "gold"), "cand_family": family.of(chead, "cand")},
            })

        # per match: evidence, vague terms, penalty
        if modality == "no-handbook":
            m["evidence"] = None
        else:
            gev = corpus.blocks(gr.get("evidence") or [])
            removed = sorted(gev & corpus.figure_ids) if modality == "no-images" else []
            gev -= set(removed)
            cited = [e for k in ks for e in (crules[k].get("evidence") or []) if isinstance(e, str)]
            cev = corpus.blocks(cited)
            p, r, j = _prf(cev, gev)
            sp, sr, sj = _prf(corpus.sections(cev), corpus.sections(gev))
            m["evidence"] = None if not gev else {
                "gold": sorted(gev), "cand": sorted(cev), "gold_figures_removed": removed,
                "not_in_corpus": sorted(e for e in cev if e not in corpus.section_of),
                "precision": p, "recall": r, "jaccard": j,
                "section_precision": sp, "section_recall": sr, "section_jaccard": sj}
        gvt = [_s(v, "term") for v in gr.get("vague_terms") or [] if _s(v, "term")]
        cvt = [_s(v, "term") for k in ks for v in crules[k].get("vague_terms") or [] if _s(v, "term")]
        m["vague_terms"] = {
            "gold": gvt, "cand": cvt,
            "found": [t for t in gvt if any(same_term(t, c) for c in cvt)],
            "recall": (sum(any(same_term(t, c) for c in cvt) for t in gvt) / len(gvt)) if gvt else None,
            "precision": (sum(any(same_term(c, t) for t in gvt) for c in cvt) / len(cvt)) if cvt else None}
        gpen = bool(_s(gr, "penalty").strip())
        cpen = any(_s(crules[k], "penalty").strip() for k in ks)
        m["penalty"] = {"gold": _s(gr, "penalty"), "cand": [_s(crules[k], "penalty") for k in ks if _s(crules[k], "penalty")],
                        "kept": cpen if gpen else None, "added": cpen if not gpen else None}
        matches.append(m)

    pairs = [p for m in matches for p in m["pairs"]]
    ev = [m["evidence"] for m in matches if m["evidence"]]
    vt = [m["vague_terms"] for m in matches]
    pen = [m["penalty"] for m in matches]

    # vocabulary
    gterms = [_s(v, "term").upper() for v in gold.get("vocabulary", []) if _s(v, "term")]
    cterms = [_s(v, "term").upper() for v in cand.get("vocabulary", []) if isinstance(v, dict) and _s(v, "term")]
    to_gold = {c: vmap.map.get(c) for c in cterms}
    by_gold = defaultdict(list)
    for c, g in to_gold.items():
        if g:
            by_gold[g].append(c)
    vocab = {
        "gold_terms": len(gterms), "cand_terms": len(cterms),
        "gold_mapped": sorted(g for g in gterms if g in by_gold),
        "gold_mapped_share": round(sum(g in by_gold for g in gterms) / len(gterms), 4) if gterms else None,
        "cand_no_gold": sorted(c for c, g in to_gold.items() if not g),
        "gold_split": {g: cs for g, cs in sorted(by_gold.items()) if len(cs) > 1},
        "map": [{"cand": c, "gold": to_gold[c]} for c in cterms],
    }

    def ev_mean(k):
        return _mean([e[k] for e in ev])

    summary = {
        "gold_rules": len(grules), "matched_gold": len(matches),
        "covered": statuses.get("covered", 0), "partial": statuses.get("partial", 0),
        "pairs": len(pairs),
        "modal_exact": _rate([p["modal"]["exact"] for p in pairs]),
        "modal_same_polarity": _rate([p["modal"]["same_polarity"] for p in pairs]),
        "modal_same_strength": _rate([p["modal"]["strength"] == "same" if p["modal"]["strength"] else None for p in pairs]),
        "modal_stronger": sum(p["modal"]["strength"] == "stronger" for p in pairs),
        "modal_weaker": sum(p["modal"]["strength"] == "weaker" for p in pairs),
        "modal_invalid": sum(not p["modal"]["valid"] for p in pairs),
        "modal_diff_covered": sum(not p["modal"]["exact"] and p["stage2"]["status"] == "covered" for p in pairs),
        "modal_diff_partial": sum(not p["modal"]["exact"] and p["stage2"]["status"] == "partial" for p in pairs),
        "force_exact": _rate([p["force"]["exact"] for p in pairs]),
        "actor_head": _rate([p["actor"]["head"] for p in pairs]),
        "actor_family": _rate([p["actor"]["family"] for p in pairs]),
        "actor_exact": _rate([p["actor"]["exact"] for p in pairs]),
        "evidence_matches": len(ev),
        "evidence_precision": ev_mean("precision"), "evidence_recall": ev_mean("recall"),
        "evidence_jaccard": ev_mean("jaccard"),
        "section_precision": ev_mean("section_precision"), "section_recall": ev_mean("section_recall"),
        "section_jaccard": ev_mean("section_jaccard"),
        "evidence_not_in_corpus": sum(len(e["not_in_corpus"]) for e in ev),
        "vague_recall": _mean([v["recall"] for v in vt]), "vague_precision": _mean([v["precision"] for v in vt]),
        "vague_gold_matches": sum(1 for v in vt if v["gold"]),
        "penalty_gold": sum(p["kept"] is not None for p in pen),
        "penalty_kept": sum(bool(p["kept"]) for p in pen),
        "penalty_added": sum(bool(p["added"]) for p in pen),
        "vocab_gold_mapped_share": vocab["gold_mapped_share"],
        "vocab_cand_no_gold": len(vocab["cand_no_gold"]),
        "vocab_gold_split": len(vocab["gold_split"]),
    }
    if modality == "no-handbook":
        for k in [k for k in summary if k.startswith(("evidence_", "section_"))]:
            summary[k] = None
    return {"summary": summary, "vocabulary": vocab, "matches": matches, "warnings": warnings}


# ---------------------------------------------------------------- running and reports

def run(path, match_path=None, out_dir=None):
    ex = common.Extraction(path)
    corrected = os.path.join(ex.out_dir, "1b_format_corrected.json")
    match_path = match_path or os.path.join(ex.out_dir, "2_match.json")
    if not os.path.exists(corrected):
        raise FileNotFoundError(f"no stage 1b copy: {common.rel(corrected)} (run run_format.py first)")
    if not os.path.exists(match_path):
        raise FileNotFoundError(f"no stage 2 match: {common.rel(match_path)}")
    gold_path = os.path.join(common.ROOT, "gold_set", ex.handbook, ex.topic, "gold_set.json")
    body = compare(json.load(open(corrected, encoding="utf-8")), json.load(open(gold_path, encoding="utf-8")),
                   json.load(open(match_path, encoding="utf-8")), ex.handbook, ex.modality)
    rep = {**ex.describe(), "gold_set": common.rel(gold_path), "match": common.rel(match_path),
           "corrected": common.rel(corrected), **body,
           "checked_at": datetime.datetime.now().isoformat(timespec="seconds"),
           "script_sha256": common.sha256_of(os.path.abspath(__file__), os.path.join(os.path.dirname(__file__), "common.py"))}
    out_dir = out_dir or ex.out_dir
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "3_fields.json"), "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1, ensure_ascii=False)
    with open(os.path.join(out_dir, "3_fields.md"), "w", encoding="utf-8") as f:
        f.write(markdown(rep))
    return rep


def _pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def _md(v):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s.replace("|", "\\|").replace("\n", " ")


def markdown(rep):
    s, v = rep["summary"], rep["vocabulary"]
    mode = f" / {rep['mode']}" if rep["mode"] else ""
    na_ev = rep["modality"] == "no-handbook"
    lines = [
        f"# Field agreement: {rep['extraction'].split('/')[-1][:-5]}",
        "",
        "Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold "
        "rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, "
        "so read it next to coverage.",
        "",
        "| | |",
        "|---|---|",
        f"| Extraction | `{rep['extraction']}` |",
        f"| Extractor | {rep['provider']} / {rep['model']}{mode} |",
        f"| Handbook · topic · modality | {rep['handbook']} · {rep['topic']} · {rep['modality']} |",
        f"| Gold set | `{rep['gold_set']}` |",
        f"| Matched gold rules | {s['matched_gold']} of {s['gold_rules']} ({s['covered']} covered, {s['partial']} partial), "
        f"{s['pairs']} gold–extracted pairs |",
        f"| Checked | {rep['checked_at']} |",
        "",
        "## Summary",
        "",
        "| Field | Metric | Value |",
        "|---|---|---:|",
        f"| modal | exact | {_pct(s['modal_exact'])} |",
        f"| | same polarity (positive vs NOT) | {_pct(s['modal_same_polarity'])} |",
        f"| | same strength (MUST > SHOULD > MAY) | {_pct(s['modal_same_strength'])} |",
        f"| | stronger · weaker · not a valid modal | {s['modal_stronger']} · {s['modal_weaker']} · {s['modal_invalid']} |",
        f"| | differing pairs that stage 2 judged covered · partial | {s['modal_diff_covered']} · {s['modal_diff_partial']} |",
        f"| force | exact | {_pct(s['force_exact'])} |",
        f"| actor | same actor family (roles such as PASSER count as their DRIVER) | {_pct(s['actor_family'])} |",
        f"| | same head term (after vocabulary mapping) | {_pct(s['actor_head'])} |",
        f"| | whole actor | {_pct(s['actor_exact'])} |",
    ]
    if na_ev:
        lines.append("| evidence | (no handbook, no citations) | n/a |")
    else:
        lines += [
            f"| evidence | block precision · recall · Jaccard | {_pct(s['evidence_precision'])} · {_pct(s['evidence_recall'])} · {_pct(s['evidence_jaccard'])} |",
            f"| | section precision · recall · Jaccard | {_pct(s['section_precision'])} · {_pct(s['section_recall'])} · {_pct(s['section_jaccard'])} |",
            f"| | cited ids not in the corpus | {s['evidence_not_in_corpus']} |",
        ]
    lines += [
        f"| vague terms | gold terms found (recall) · extracted terms in gold (precision) | {_pct(s['vague_recall'])} · {_pct(s['vague_precision'])} |",
        f"| penalty | gold penalties kept | {s['penalty_kept']} of {s['penalty_gold']} |",
        f"| | penalties added (none in gold) | {s['penalty_added']} |",
        f"| vocabulary | gold terms mapped | {len(v['gold_mapped'])} of {v['gold_terms']} ({_pct(v['gold_mapped_share'])}) |",
        f"| | extracted terms with no gold equivalent | {len(v['cand_no_gold'])} of {v['cand_terms']} |",
        f"| | gold terms split over several extracted terms | {len(v['gold_split'])} |",
    ]
    if na_ev:
        lines.append("")
    elif rep["modality"] == "no-images":
        lines += ["", "For no-images, figure and caption ids were removed from the gold citations before scoring."]

    def table(title, head, rows):
        nonlocal lines
        lines += ["", f"## {title} ({len(rows)})", ""]
        if not rows:
            lines.append("None.")
            return
        lines += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
        lines += ["| " + " | ".join(_md(c) for c in r) + " |" for r in rows]

    lines += ["", "Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is "
              "usually a rewording with the same meaning (\"MUST NOT … UNLESS x\" for \"MUST … when x\", or MAY ONLY "
              "for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error."]
    table("Modal differences", ["Gold rule", "Stage 2", "Extracted rule", "Gold modal", "Extracted modal", "Strength"],
          [(m["gold"], m["status"] + (f" ({p['stage2']['dim']})" if p["stage2"]["dim"] else ""), p["cand"],
            p["modal"]["gold"], p["modal"]["cand"], p["modal"]["strength"] or "invalid")
           for m in rep["matches"] for p in m["pairs"] if not p["modal"]["exact"]])
    table("Force differences", ["Gold rule", "Extracted rule", "Gold force", "Extracted force"],
          [(m["gold"], p["cand"], p["force"]["gold"], p["force"]["cand"])
           for m in rep["matches"] for p in m["pairs"] if not p["force"]["exact"]])
    table("Actor differences (head term)", ["Gold rule", "Extracted rule", "Gold actor", "Extracted actor",
                                            "Same family?"],
          [(m["gold"], p["cand"], p["actor"]["gold"], p["actor"]["cand"],
            f"yes ({p['actor']['gold_family']})" if p["actor"]["family"] else
            f"no ({p['actor']['gold_family']} vs {p['actor']['cand_family']})")
           for m in rep["matches"] for p in m["pairs"] if not p["actor"]["head"]])
    if not na_ev:
        table("Evidence with no cited block in common", ["Gold rule", "Extracted rules", "Gold blocks", "Extracted blocks", "Section recall"],
              [(m["gold"], ", ".join(m["cands"]), ", ".join(m["evidence"]["gold"]), ", ".join(m["evidence"]["cand"]) or "(none)",
                _pct(m["evidence"]["section_recall"]))
               for m in rep["matches"] if m["evidence"] and not m["evidence"]["recall"]])
    table("Gold vague terms not found", ["Gold rule", "Extracted rules", "Gold terms not found", "Extracted terms"],
          [(m["gold"], ", ".join(m["cands"]),
            "; ".join(t for t in m["vague_terms"]["gold"] if t not in m["vague_terms"]["found"]),
            "; ".join(m["vague_terms"]["cand"]) or "(none)")
           for m in rep["matches"] if m["vague_terms"]["recall"] is not None and m["vague_terms"]["recall"] < 1])
    table("Gold penalties not kept", ["Gold rule", "Extracted rules", "Gold penalty"],
          [(m["gold"], ", ".join(m["cands"]), m["penalty"]["gold"]) for m in rep["matches"] if m["penalty"]["kept"] is False])
    lines += ["", "## Vocabulary mapping (from stage 2)", ""]
    if v["map"]:
        lines += ["| Extracted term | Gold term |", "|---|---|"]
        lines += [f"| {_md(x['cand'])} | {_md(x['gold'] or '(no gold equivalent)')} |" for x in v["map"]]
        if v["gold_split"]:
            lines += ["", "Gold terms split over several extracted terms: " +
                      "; ".join(f"{g} ← {', '.join(cs)}" for g, cs in v["gold_split"].items())]
    else:
        lines.append("The extraction has no vocabulary.")
    if rep["warnings"]:
        lines += ["", "## Warnings", ""] + [f"- {_md(w)}" for w in rep["warnings"]]
    return "\n".join(lines) + "\n"


COLUMNS = ["matched_gold", "pairs", "modal_exact", "modal_same_polarity", "modal_same_strength",
           "modal_diff_covered", "modal_diff_partial", "force_exact", "actor_family", "actor_head", "evidence_precision", "evidence_recall", "section_recall", "vague_recall",
           "vague_precision", "penalty_gold", "penalty_kept", "penalty_added", "vocab_gold_mapped_share",
           "vocab_cand_no_gold"]
SUMMARY_COLUMNS = [("modal exact", "modal_exact"), ("modal polarity", "modal_same_polarity"),
                   ("force", "force_exact"), ("actor family", "actor_family"), ("evidence P", "evidence_precision"),
                   ("evidence R", "evidence_recall"), ("section R", "section_recall"),
                   ("vague R", "vague_recall"), ("vocab mapped", "vocab_gold_mapped_share")]
# counts, summed over the cell's extractions: (header, how to render the cell's rows)
SUMMARY_COUNTS = [
    ("penalty kept", lambda rows: f"{sum(r['penalty_kept'] or 0 for r in rows)}/{sum(r['penalty_gold'] or 0 for r in rows)}"),
    ("penalty added", lambda rows: str(sum(r["penalty_added"] or 0 for r in rows))),
    ("invented vocab", lambda rows: str(sum(r["vocab_cand_no_gold"] or 0 for r in rows)))]


def summarize(reps, out_dir=None):
    out_dir = out_dir or common.EVALUATIONS
    with open(os.path.join(out_dir, "fields_summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["extraction", "extractor", "handbook", "topic", "modality"] + COLUMNS)
        for r in reps:
            w.writerow([r["extraction"], r["extractor"], r["handbook"], r["topic"], r["modality"]] +
                       ["" if r["summary"][c] is None else r["summary"][c] for c in COLUMNS])
    cells = defaultdict(list)
    for r in reps:
        cells[r["extractor"], r["modality"]].append(r["summary"])
    lines = ["# Field agreement summary", "",
             f"Stage 3 of the candidate check pipeline, run {datetime.datetime.now():%Y-%m-%d %H:%M}, on "
             f"{len(reps)} extractions with a stage 2 match. Each value is the mean over the cell's extractions "
             "(each extraction's own value is a mean over its matched gold rules). Secondary metrics: read them next "
             "to coverage. The last three columns are counts summed over the cell's extractions: *penalty kept* = "
             "matched gold rules with a penalty whose extracted rules kept one / matched gold rules with a penalty; "
             "*penalty added* = matches where the extracted rules have a penalty and the gold rule has none; "
             "*invented vocab* = extraction vocabulary terms with no gold equivalent in stage 2's `vocab_map`. "
             "One row per extraction is in `fields_summary.csv`.", "",
             "| Extractor | Modality | n | " + " | ".join(h for h, _ in SUMMARY_COLUMNS + SUMMARY_COUNTS) + " |",
             "|---|---|---:|" + "---:|" * (len(SUMMARY_COLUMNS) + len(SUMMARY_COUNTS))]
    for (e, mod), rows in sorted(cells.items(), key=lambda x: (x[0][0], common.MODALITIES.index(x[0][1]))):
        lines.append(f"| {e} | {mod} | {len(rows)} | " +
                     " | ".join([_pct(_mean([r[k] for r in rows])) for _, k in SUMMARY_COLUMNS] +
                                [render(rows) for _, render in SUMMARY_COUNTS]) + " |")
    with open(os.path.join(out_dir, "fields_summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("extractions", nargs="*", help="extraction JSON files under extraction_outputs/")
    ap.add_argument("--all", action="store_true", help="every extraction that has a stage 2 match, with a summary")
    ap.add_argument("--match", help="use this stage 2 match file (one extraction only)")
    ap.add_argument("--out-dir", help="write the reports here instead of the extraction's folder (one extraction only)")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    if (a.match or a.out_dir) and (a.all or len(a.extractions) != 1):
        ap.error("--match and --out-dir take exactly one extraction")
    paths = common.all_extractions() if a.all else a.extractions
    if not paths:
        ap.error("give extraction files or --all")
    reps, skipped = [], 0
    for p in paths:
        try:
            rep = run(p, a.match, a.out_dir)
        except FileNotFoundError as e:
            skipped += 1
            if not a.all:
                print(f"skipped: {e}")
            continue
        reps.append(rep)
        s = rep["summary"]
        print(f"{s['matched_gold']:3d}/{s['gold_rules']:3d} matched  modal {_pct(s['modal_exact']):>6}  "
              f"evidence R {_pct(s['evidence_recall']):>6}  {rep['extraction']}")
    if a.all:
        print(f"{len(reps)} extractions compared, {skipped} skipped (no stage 2 match yet)")
        if reps:
            summarize(reps)
            print(f"summary: {common.rel(os.path.join(common.EVALUATIONS, 'fields_summary.md'))}")


if __name__ == "__main__":
    main()
