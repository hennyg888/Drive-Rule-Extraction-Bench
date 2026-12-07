"""Stages 1 and 1b of the candidate check pipeline for many extractions, plus a summary.

Runs the format check (check_format.py) and then the format correction (correct_format.py) on each
extraction, and writes a summary of all of them:

  evaluation_outputs/format_summary.md    format validity by extractor and modality, errors by check,
                                          corrections made
  evaluation_outputs/format_summary.csv   one row per extraction

Usage:
  python error_check_pipelines/candidate/run_format.py --all
  python error_check_pipelines/candidate/run_format.py <extraction.json> ...   (no summary)
"""
import argparse
import csv
import datetime
import os
import statistics
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_format  # noqa: E402
import common  # noqa: E402
import correct_format  # noqa: E402


def summarize(rows):
    """rows: [(stage-1 report, stage-1b log)] for every extraction."""
    checks = check_format.CHECKS
    fields = ["extraction", "extractor", "handbook", "topic", "modality", "date", "prompt", "parsed",
              "rules", "rules_with_errors", "format_validity", "errors"] + \
             [f"errors {c}" for c in checks] + ["rules_out", "rules_changed", "rules_dropped", "changes"]
    with open(os.path.join(common.EVALUATIONS, "format_summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(fields)
        for rep, log in rows:
            w.writerow([rep["extraction"], rep["extractor"], rep["handbook"], rep["topic"], rep["modality"],
                        rep["date"], rep["prompt"], rep["parsed"], rep["rules"], rep["rules_with_errors"],
                        rep["format_validity"], rep["errors"]] +
                       [rep["checks"][c]["errors"] if rep["checks"][c]["applicable"] else "" for c in checks] +
                       [log["rules_out"], log["rules_changed"], log["rules_dropped"], len(log["changes"])])

    extractors = sorted({rep["extractor"] for rep, _ in rows})
    mods = common.MODALITIES
    cell = defaultdict(list)
    for rep, _ in rows:
        cell[rep["extractor"], rep["modality"]].append(rep["format_validity"])

    def mean(xs):
        return f"{100 * statistics.mean(xs):.1f}%" if xs else "–"

    n_rules = sum(rep["rules"] for rep, _ in rows)
    n_bad = sum(rep["rules_with_errors"] for rep, _ in rows)
    lines = [
        "# Format check summary",
        "",
        f"Stages 1 and 1b of the candidate check pipeline, run {datetime.datetime.now():%Y-%m-%d %H:%M}. "
        "Per-extraction reports are in each extraction's folder (`1_format_report.md`, "
        "`1b_format_corrections.md`); one row per extraction is in `format_summary.csv`.",
        "",
        "| | |",
        "|---|---|",
        f"| Extractions | {len(rows)} ({sum(1 for r, _ in rows if not r['parsed'])} did not parse as JSON) |",
        f"| Rules | {n_rules} ({n_bad} with at least one format error) |",
        f"| Format validity, all rules | {100 * (n_rules - n_bad) / max(n_rules, 1):.1f}% |",
        f"| Rules dropped by the correction | {sum(l['rules_dropped'] for _, l in rows)} |",
        "",
        "## Format validity by extractor and modality",
        "",
        "Share of rules with no format error, mean over the handbook × topic extractions in each cell.",
        "",
        "| Extractor | " + " | ".join(mods) + " | all |",
        "|---|" + "---:|" * (len(mods) + 1),
    ]
    for e in extractors:
        lines.append(f"| {e} | " + " | ".join(mean(cell[e, m]) for m in mods) +
                     f" | {mean([v for m in mods for v in cell[e, m]])} |")
    lines.append("| **all** | " + " | ".join(mean([v for e in extractors for v in cell[e, m]]) for m in mods) +
                 f" | {mean([r['format_validity'] for r, _ in rows])} |")

    lines += ["", "## Errors by check", "",
              "Total errors per check, summed over each extractor's extractions (n/a: the check doesn't apply, "
              "e.g. evidence for no-handbook).", "",
              "| Extractor | " + " | ".join(checks) + " |", "|---|" + "---:|" * len(checks)]
    tot = defaultdict(int)
    for e in extractors:
        vals = []
        for c in checks:
            n = sum(r["checks"][c]["errors"] for r, _ in rows if r["extractor"] == e and r["checks"][c]["applicable"])
            tot[c] += n
            vals.append(str(n))
        lines.append(f"| {e} | " + " | ".join(vals) + " |")
    lines.append("| **all** | " + " | ".join(str(tot[c]) for c in checks) + " |")

    changed = [(r, l) for r, l in rows if l["changes"] or l["notes"]]
    lines += ["", "## Corrections (stage 1b)", ""]
    if not changed:
        lines.append("No extraction needed a structural correction; the corrected copies have the same content "
                     "as the extractions.")
    else:
        lines += ["| Extraction | JSON | Rules in → out | Changed | Dropped | Changes |",
                  "|---|---|---|---:|---:|---:|"]
        for r, l in changed:
            lines.append(f"| `{r['extraction']}` | {l['json']} | {l['rules_in']} → {l['rules_out']} | "
                         f"{l['rules_changed']} | {l['rules_dropped']} | {len(l['changes'])} |")
    with open(os.path.join(common.EVALUATIONS, "format_summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("extractions", nargs="*", help="extraction JSON files under extraction_outputs/")
    ap.add_argument("--all", action="store_true", help="every extraction under extraction_outputs/, with a summary")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    paths = common.all_extractions() if a.all else a.extractions
    if not paths:
        ap.error("give extraction files or --all")
    rows = []
    for p in paths:
        rep = check_format.run(p)
        log = correct_format.run(p)
        rows.append((rep, log))
        print(f"{rep['format_validity']:7.1%} valid  {rep['errors']:4d} errors  "
              f"{log['rules_in']:3d} -> {log['rules_out']:3d} rules  {rep['extraction']}")
    if a.all:
        summarize(rows)
        print(f"\nsummary: {common.rel(os.path.join(common.EVALUATIONS, 'format_summary.md'))}")


if __name__ == "__main__":
    main()
