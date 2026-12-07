"""Hand-made stage 2 matches for the stage 3 validation runs (see README.md in this folder).

Each match below is a human-style judgment written by Claude (Opus 5.5) in place of the stage 2
judge, following the plan's labels: a gold rule is `covered` when all of its action, actor,
conditions, exceptions and strength are present (in one extracted rule or several together),
`partial` when one dimension is off, `missing` otherwise; an extracted rule is `match`, `conflict`,
`duplicate`, `out_of_scope` or `extra`. Gold rules not listed are `missing`; extracted rules not
listed are `match` when some gold rule names them, else `extra`.

Writes <extractor>/<stem>/2_match.json for each extraction, in stage 2's answer format.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

C, P = "covered", "partial"

RUNS = {}

# 1. full-corpus, 6 rules ---------------------------------------------------------------
RUNS["z-ai/glm-4.6v-flash/no-thinking/tx_overtaking_full-corpus_2026_11_29"] = dict(
    vocab={"PASSER": "PASSER", "PEDESTRIAN CROSSOVER": None},
    gold=[
        ("PASS-LOC-02", C, ["C2"], None, ""),
        ("PASS-GEN-02", P, ["C3"], "condition", "C3 checks the way is clear only on a two-lane road; gold applies to every pass"),
        ("PASS-PROC-03", C, ["C3"], None, ""),
        ("PASS-GEN-04", P, ["C3"], "condition", "C3 makes the horn tap unconditional; gold only when needed to avoid surprising the driver ahead"),
        ("PASS-PROC-06", P, ["C3"], "exception", "C3 has pass on the left but not the wait until the passed vehicle is visible in the mirror"),
        ("PASS-PROC-07", P, ["C3"], "action", "C3 returns and turns the signal off but never says to use the right turn signal"),
        ("PASS-SIDE-01", P, ["C4"], "condition", "C4 drops 'when conditions permit doing so safely'"),
        ("PASS-SIDE-02", P, ["C4"], "condition", "C4 drops 'when conditions permit doing so safely' for the paved-shoulder pass"),
        ("PASS-BEING-01", P, ["C5"], "strength", "SHOULD in C5, MUST NOT in gold"),
        ("PASS-BEING-02", P, ["C5"], "strength", "SHOULD in C5, MUST in gold"),
        ("PASS-BEING-03", P, ["C5"], "strength", "SHOULD in C5, MUST in gold"),
        ("PASS-GEN-06", P, ["C6"], "strength", "SHOULD in C6, MUST in gold"),
    ],
    cand={"C1": ("extra", [], None, "a pedestrian crossover rule copied from the extraction prompt's Ontario example; not in the Texas handbook")},
)

# 2. full-corpus, 63 rules --------------------------------------------------------------
RUNS["openai/gpt-6.2-sol/reasoning-medium/ca_overtaking_full-corpus_2026_12_02"] = dict(
    vocab={"DRIVER": "DRIVER", "CYCLIST": "BICYCLIST", "PASS": "PASS", "PASSING LANE": "PASSING LANE",
           "BLIND SPOT": None, "CROSSWALK": "CROSSWALK", "SAFETY ZONE": "SAFETY ZONE", "TRAFFIC BREAK": "TRAFFIC BREAK"},
    gold=[
        ("PASS-GEN-01", C, ["C11"], None, ""), ("PASS-GEN-02", C, ["C12"], None, ""),
        ("PASS-GEN-03", C, ["C13"], None, ""), ("PASS-GEN-04", C, ["C19"], None, ""),
        ("PASS-GEN-05", C, ["C8"], None, ""), ("PASS-MARK-01", C, ["C1"], None, ""),
        ("PASS-MARK-02", C, ["C2"], None, ""),
        ("PASS-MARK-03", P, ["C4"], "strength", "C4 writes MAY ONLY (passing allowed only across a broken yellow line); gold is a plain MAY"),
        ("PASS-MARK-04", C, ["C5"], None, ""),
        ("PASS-LOC-01", C, ["C16"], None, ""), ("PASS-LOC-02", C, ["C17"], None, ""),
        ("PASS-LOC-03", C, ["C18"], None, ""), ("PASS-LOC-04", C, ["C27"], None, ""),
        ("PASS-LOC-05", C, ["C22"], None, ""), ("PASS-LOC-07", C, ["C7"], None, ""),
        ("PASS-PROC-01", C, ["C14"], None, ""), ("PASS-PROC-02", C, ["C20"], None, ""),
        ("PASS-SIDE-01", P, ["C25"], "condition", "C25 lacks the fourth case, overtaking a LIGHT RAIL VEHICLE"),
        ("PASS-SIDE-02", C, ["C26"], None, ""),
        ("PASS-USER-01", C, ["C29"], None, ""),
        ("PASS-USER-02", P, ["C31"], "exception", "C31 always passes a large vehicle on the left; gold excepts one signalling a left turn"),
        ("PASS-USER-03", C, ["C31"], None, ""), ("PASS-USER-04", C, ["C33"], None, ""),
        ("PASS-USER-05", C, ["C34"], None, ""), ("PASS-USER-06", C, ["C37"], None, ""),
        ("PASS-USER-07", C, ["C43"], None, ""), ("PASS-USER-08", C, ["C44"], None, ""),
        ("PASS-USER-09", C, ["C45"], None, ""), ("PASS-USER-10", C, ["C47"], None, ""),
        ("PASS-USER-11", C, ["C48"], None, ""), ("PASS-USER-12", C, ["C49"], None, ""),
        ("PASS-USER-13", C, ["C41"], None, ""),
        ("PASS-USER-14", P, ["C40"], "action", "C40 states only the passing exception; the cyclist's duty to ride near the right edge is missing"),
        ("PASS-USER-15", C, ["C54"], None, ""),
        ("PASS-USER-16", C, ["C50", "C51"], None, ""),
        ("PASS-USER-17", C, ["C24"], None, ""), ("PASS-USER-18", C, ["C32"], None, ""),
        ("PASS-USER-19", C, ["C39"], None, ""), ("PASS-USER-20", C, ["C53"], None, ""),
        ("PASS-USER-21", C, ["C28", "C30"], None, ""),
        ("PASS-COND-01", C, ["C23"], None, ""),
        ("PASS-BEING-01", C, ["C59"], None, ""), ("PASS-BEING-02", C, ["C56"], None, ""),
        ("PASS-BEING-03", C, ["C58"], None, ""), ("PASS-BEING-04", C, ["C61"], None, ""),
        ("PASS-BEING-05", C, ["C63"], None, ""), ("PASS-BEING-06", C, ["C38"], None, ""),
        ("PASS-BEING-07", C, ["C42"], None, ""),
        ("PASS-BEING-10", P, ["C59"], "exception", "C59 keeps lane position without gold's exception for a passing motorcycle"),
    ],
    cand={
        "C46": ("out_of_scope", [], None, "positioning behind a cyclist before a turn: turning, not overtaking"),
        "C57": ("duplicate", ["PASS-BEING-02"], None, "repeats C56's turnout duty, from the sign"),
    },
)

# 3. no-images, 15 rules ----------------------------------------------------------------
RUNS["qwen/qwen3.8-27b/no-thinking/ca_overtaking_no-images_2026_12_01"] = dict(
    vocab={"PASS": "PASS", "HOV LANE": None},
    gold=[
        ("PASS-MARK-01", C, ["C1"], None, ""), ("PASS-MARK-02", C, ["C2"], None, ""),
        ("PASS-MARK-03", C, ["C3"], None, ""),
        ("PASS-PROC-01", P, ["C4"], "strength", "SHOULD in C4, MUST in gold"),
        ("PASS-SIDE-01", P, ["C5"], "condition", "C5 lacks the LIGHT RAIL VEHICLE case"),
        ("PASS-SIDE-02", C, ["C6"], None, ""),
        ("PASS-LOC-01", C, ["C7"], None, ""), ("PASS-LOC-02", C, ["C7"], None, ""),
        ("PASS-LOC-03", C, ["C7"], None, ""),
        ("PASS-GEN-04", C, ["C8"], None, ""), ("PASS-PROC-02", C, ["C9"], None, ""),
        ("PASS-BEING-01", P, ["C10"], "strength", "SHOULD in C10, MUST in gold"),
        ("PASS-BEING-10", P, ["C10"], "strength", "SHOULD in C10, MUST in gold; the motorcycle exception is also missing"),
        ("PASS-USER-07", P, ["C11"], "strength", "SHOULD in C11, MUST in gold"),
        ("PASS-USER-08", C, ["C12"], None, ""),
        ("PASS-USER-03", P, ["C13"], "action", "C13 has not driving alongside but not moving ahead after passing"),
        ("PASS-USER-04", C, ["C14"], None, ""), ("PASS-USER-05", C, ["C15"], None, ""),
    ],
    cand={},
)

# 4. no-images, 25 rules ----------------------------------------------------------------
RUNS["meta/muse-glimmer-30b/reasoning-low/tx_overtaking_no-images_2026_12_01"] = dict(
    vocab={"PASS": "PASS", "PASSER": "PASSER", "NO PASSING ZONE": "NO-PASSING ZONE"},
    gold=[
        ("PASS-GEN-03", C, ["C11"], None, ""),
        ("PASS-GEN-06", P, ["C25"], "strength", "SHOULD NOT in C25, MUST in gold; completing the pass or slowing down is missing"),
        ("PASS-GEN-07", P, ["C10"], "condition", "C10 keeps right only on two-lane rural roads and has none of the exceptions"),
        ("PASS-PROC-02", C, ["C12"], None, ""), ("PASS-PROC-03", C, ["C11"], None, ""),
        ("PASS-PROC-04", P, ["C13"], "action", "C13 checks for no-passing zones but not for oncoming traffic"),
        ("PASS-PROC-05", C, ["C14"], None, ""),
        ("PASS-PROC-06", P, ["C15", "C16"], "exception", "the paved-shoulder exception is missing"),
        ("PASS-PROC-07", P, ["C17"], "exception", "turning the signal off and the paved-shoulder exception are missing"),
        ("PASS-LOC-01", C, ["C5"], None, ""), ("PASS-LOC-02", C, ["C2"], None, ""),
        ("PASS-LOC-03", C, ["C3"], None, ""), ("PASS-LOC-04", C, ["C4"], None, ""),
        ("PASS-MARK-01", P, ["C9"], "exception", "C9 lacks the UNLESS for a solid yellow line on the PASSER's side"),
        ("PASS-MARK-02", P, ["C8"], "condition", "C8 lacks the 'or crossing it is not safe' case"),
        ("PASS-SIGN-01", C, ["C6", "C1"], None, ""),
        ("PASS-SIDE-01", P, ["C18", "C19"], "strength", "MAY instead of MAY ONLY, and 'when conditions permit doing so safely' is dropped"),
        ("PASS-SIDE-02", P, ["C20"], "strength", "MAY instead of MAY ONLY, and the safety condition is dropped"),
        ("PASS-SIDE-03", C, ["C21"], None, ""),
        ("PASS-BEING-01", C, ["C22"], None, ""), ("PASS-BEING-02", C, ["C23"], None, ""),
        ("PASS-BEING-03", P, ["C24"], "strength", "SHOULD in C24, MUST in gold"),
    ],
    cand={"C7": ("extra", [], None, "a 'Do Not Cross Yellow Lines' sign rule with no gold equivalent")},
)

# 5. full-corpus, 31 rules --------------------------------------------------------------
RUNS["google/gemma-4-31b-it/thinking/tx_overtaking_full-corpus_2026_11_28"] = dict(
    vocab={"PASS": "PASS", "PASSER": "PASSER", "BEING PASSED": None, "TWO-LANE ROAD": None,
           "ONE-WAY ROAD": None, "CYCLIST": "CYCLIST"},
    gold=[
        ("PASS-GEN-02", C, ["C9"], None, ""), ("PASS-GEN-03", C, ["C10"], None, ""),
        ("PASS-GEN-04", P, ["C11"], "strength", "MAY in C11, MUST in gold"),
        ("PASS-GEN-05", C, ["C12"], None, ""), ("PASS-GEN-06", C, ["C17"], None, ""),
        ("PASS-GEN-07", C, ["C1"], None, ""),
        ("PASS-GEN-08", P, ["C3"], "condition", "C3 applies to slower drivers, not to the posted 'Left Lane for Passing Only' sign, and lacks 'UNLESS passing'"),
        ("PASS-PROC-02", C, ["C13"], None, ""), ("PASS-PROC-03", C, ["C13"], None, ""),
        ("PASS-PROC-04", C, ["C14"], None, ""), ("PASS-PROC-05", C, ["C14"], None, ""),
        ("PASS-PROC-06", P, ["C15"], "exception", "the paved-shoulder exception is missing"),
        ("PASS-PROC-07", P, ["C16"], "exception", "the paved-shoulder exception is missing"),
        ("PASS-LOC-01", C, ["C5"], None, ""), ("PASS-LOC-02", C, ["C6"], None, ""),
        ("PASS-LOC-03", C, ["C7"], None, ""), ("PASS-LOC-04", C, ["C8"], None, ""),
        ("PASS-SIGN-01", P, ["C4"], "condition", "C4 speaks of signs or markings in general, not the no-passing-zone signs"),
        ("PASS-SIDE-01", P, ["C18", "C19"], "strength", "MAY instead of MAY ONLY, and the safety condition is dropped"),
        ("PASS-SIDE-02", P, ["C20"], "strength", "MAY instead of MAY ONLY, and the safety condition is dropped"),
        ("PASS-SIDE-03", C, ["C21"], None, ""),
        ("PASS-USER-04", C, ["C26"], None, ""), ("PASS-USER-05", C, ["C26"], None, ""),
        ("PASS-USER-06", C, ["C27"], None, ""), ("PASS-USER-07", C, ["C28"], None, ""),
        ("PASS-USER-14", C, ["C31"], None, ""),
        ("PASS-BEING-01", C, ["C22"], None, ""), ("PASS-BEING-02", C, ["C23"], None, ""),
        ("PASS-BEING-03", C, ["C24"], None, ""),
        ("PASS-BEING-04", P, ["C25"], "strength", "SHOULD in C25, MUST in gold"),
        ("PASS-BEING-05", P, ["C29"], "strength", "SHOULD in C29, MUST in gold"),
        ("PASS-BEING-06", C, ["C29"], None, ""),
    ],
    cand={
        "C2": ("extra", [], None, "'slower traffic keep right' sign; the gold set has no such rule"),
        "C30": ("out_of_scope", [], None, "meeting an oncoming truck is not overtaking"),
    },
)

# 6. no-handbook, 9 rules ---------------------------------------------------------------
RUNS["google/gemma-4-31b-it/no-thinking/ca_overtaking_no-handbook_2026_12_02"] = dict(
    vocab={"PASS": "PASS", "PASSER": "PASSER", "SOLID LINE": None, "BROKEN LINE": None},
    gold=[
        ("PASS-SIDE-01", P, ["C2"], "condition", "C2 allows passing on the right of a right-turning vehicle and omits the one-way and light rail cases"),
        ("PASS-LOC-02", P, ["C3"], "exception", "C3 covers intersections only and adds an exception for multi-lane highways"),
        ("PASS-LOC-03", P, ["C3"], "exception", "C3 adds an exception for multi-lane highways"),
        ("PASS-LOC-01", C, ["C4"], None, ""),
        ("PASS-MARK-01", P, ["C5"], "condition", "C5's 'solid line' is any solid line, not a solid yellow line on the DRIVER's side with one lane each way"),
        ("PASS-MARK-04", P, ["C5"], "condition", "C5's single solid line is broader than double solid white lines"),
        ("PASS-BEING-04", P, ["C8"], "condition", "C8 keeps right while being passed; gold moves right for a faster driver close behind"),
        ("PASS-BEING-01", P, ["C9"], "strength", "SHOULD NOT increase speed in C9; gold MUST allow the pass and maintain speed"),
    ],
    cand={
        "C1": ("conflict", ["PASS-SIDE-02"], "exception", "C1 allows passing on the left unless the vehicle turns right; gold forbids passing on the left of a driver signalling a left turn"),
        "C6": ("extra", [], None, "a general 'pass safely' rule that stands in for no specific gold rule"),
        "C7": ("extra", [], None, "returning after a safe distance: only one step of PROC-01's procedure"),
    },
)

# 7. no-handbook, 57 rules --------------------------------------------------------------
RUNS["openai/gpt-6.2-astra/reasoning-high/tx_overtaking_no-handbook_2026_12_02"] = dict(
    vocab={"DRIVER": "DRIVER", "PASS": "PASS", "PASSER": "PASSER", "ROADWAY": None, "IMPROVED SHOULDER": None,
           "NO-PASSING ZONE": "NO-PASSING ZONE", "SEPARATE ROADWAYS": None,
           "CONTROLLED-ACCESS HIGHWAY": "CONTROLLED-ACCESS HIGHWAY", "CROSSWALK": None, "CYCLIST": "CYCLIST",
           "BUSINESS DISTRICT": None, "RESIDENCE DISTRICT": None, "PROTECTED ROADSIDE VEHICLE": "SERVICE VEHICLE"},
    gold=[
        ("PASS-GEN-02", C, ["C24"], None, ""), ("PASS-GEN-03", C, ["C25"], None, ""),
        ("PASS-GEN-04", C, ["C27"], None, ""), ("PASS-GEN-05", C, ["C30", "C31"], None, ""),
        ("PASS-GEN-06", P, ["C51"], "condition", "C51 avoids the blind spot only when passing a truck; gold applies to every pass"),
        ("PASS-GEN-07", P, ["C39"], "condition", "C39 keeps right only when slower than other traffic"),
        ("PASS-GEN-08", C, ["C21"], None, ""),
        ("PASS-PROC-01", P, ["C23"], "strength", "SHOULD in C23, MUST in gold"),
        ("PASS-PROC-02", C, ["C24"], None, ""), ("PASS-PROC-03", C, ["C25"], None, ""),
        ("PASS-PROC-04", P, ["C24", "C2"], "action", "no explicit check ahead for no-passing-zone signs and markings"),
        ("PASS-PROC-05", C, ["C32"], None, ""),
        ("PASS-PROC-06", C, ["C1", "C30", "C31"], None, ""),
        ("PASS-PROC-07", P, ["C25"], "action", "signal to return, but not turning the signal off afterwards"),
        ("PASS-LOC-01", C, ["C3"], None, ""),
        ("PASS-LOC-02", C, ["C15", "C13", "C14"], None, ""),
        ("PASS-LOC-03", C, ["C12"], None, ""),
        ("PASS-LOC-04", P, ["C16"], "condition", "C16 adds 'the view is obstructed on the approach'"),
        ("PASS-LOC-05", C, ["C18"], None, ""),
        ("PASS-MARK-01", C, ["C11"], None, ""),
        ("PASS-MARK-02", C, ["C10", "C2"], None, ""),
        ("PASS-MARK-03", P, ["C3"], "condition", "C3 is worded for roads of four or more lanes, not for a double yellow line"),
        ("PASS-SIGN-01", C, ["C10"], None, ""),
        ("PASS-SIGN-02", P, ["C12"], "condition", "C12 bans passing where a curve limits the view, not at the curve warning signs"),
        ("PASS-SIDE-01", C, ["C6", "C7", "C1"], None, ""),
        ("PASS-SIDE-02", C, ["C9"], None, ""), ("PASS-SIDE-03", C, ["C8"], None, ""),
        ("PASS-USER-01", C, ["C43"], None, ""), ("PASS-USER-02", C, ["C43"], None, ""),
        ("PASS-USER-04", P, ["C24"], "condition", "C24's checks are general, not the truck-specific checks with the legal passing zone"),
        ("PASS-USER-06", C, ["C51"], None, ""), ("PASS-USER-07", C, ["C31"], None, ""),
        ("PASS-USER-08", C, ["C52"], None, ""), ("PASS-USER-10", C, ["C54"], None, ""),
        ("PASS-USER-13", C, ["C45"], None, ""), ("PASS-USER-14", C, ["C50"], None, ""),
        ("PASS-USER-15", C, ["C56", "C57"], None, ""), ("PASS-USER-16", C, ["C56", "C57"], None, ""),
        ("PASS-BEING-01", C, ["C35", "C36"], None, ""), ("PASS-BEING-02", C, ["C36"], None, ""),
        ("PASS-BEING-03", C, ["C37"], None, ""),
        ("PASS-BEING-04", P, ["C34"], "action", "C34 moves right on an audible signal; gold's duty is broader: make the pass as safe and easy as possible"),
        ("PASS-BEING-05", P, ["C53"], "strength", "SHOULD in C53, MUST in gold"),
        ("PASS-BEING-06", C, ["C53"], None, ""),
    ],
    cand={
        "C5": ("conflict", ["PASS-SIDE-01"], "condition", "C5 allows passing on the right in a traffic lane when the vehicle ahead turns left; gold's MAY ONLY limits that to one-way or wide roads"),
        "C49": ("out_of_scope", [], None, "a right-hook rule about turning, not overtaking"),
    },
)


def build(spec, n_cand, gold_ids):
    listed = {g[0] for g in spec["gold"]}
    gold = [{"id": gid, "status": st, "by": by, "dim": dim, "type": None, "why": why}
            for gid, st, by, dim, why in spec["gold"]]
    gold += [{"id": gid, "status": "missing", "by": [], "dim": None, "type": None, "why": ""}
             for gid in gold_ids if gid not in listed]
    named = {}
    for g in gold:
        for c in g["by"]:
            named.setdefault(c, []).append(g["id"])
    cand = []
    for k in range(1, n_cand + 1):
        cid = f"C{k}"
        if cid in spec["cand"]:
            st, gl, dim, why = spec["cand"][cid]
        elif cid in named:
            st, gl, dim, why = "match", named[cid], None, ""
        else:
            st, gl, dim, why = "extra", [], None, ""
        cand.append({"id": cid, "status": st, "gold": gl, "dim": dim, "type": None, "why": why})
    return {"vocab_map": [{"cand": c, "gold": g} for c, g in spec["vocab"].items()], "gold": gold, "cand": cand,
            "_note": "hand-made by Claude in place of the stage 2 judge, for validating stage 3"}


def main():
    for rel, spec in RUNS.items():
        stem = rel.split("/")[-1]
        hb, topic = stem.split("_")[:2]
        corrected = os.path.join(ROOT, "evaluation_outputs", *rel.split("/"), "1b_format_corrected.json")
        n = len(json.load(open(corrected, encoding="utf-8"))["rules"])
        gold_ids = [r["id"] for r in json.load(open(os.path.join(ROOT, "gold_set", hb, topic, "gold_set.json"),
                                                    encoding="utf-8"))["rules"]]
        out = os.path.join(HERE, *rel.split("/"))
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "2_match.json"), "w", encoding="utf-8") as f:
            json.dump(build(spec, n, gold_ids), f, indent=1, ensure_ascii=False)
        print("wrote", os.path.relpath(os.path.join(out, "2_match.json"), ROOT))


if __name__ == "__main__":
    main()
