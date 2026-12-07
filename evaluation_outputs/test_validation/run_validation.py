"""Runs stage 3 (field_agreement.py) on the validation extractions with the hand-made matches.

  python evaluation_outputs/test_validation/make_matches.py     # writes each 2_match.json
  python evaluation_outputs/test_validation/run_validation.py   # writes each 3_fields.* and fields_summary.*

Everything stays inside evaluation_outputs/test_validation/; the real evaluation folders are not touched.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "error_check_pipelines", "candidate"))
import field_agreement  # noqa: E402
import make_matches  # noqa: E402


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    reps = []
    for rel in make_matches.RUNS:
        out = os.path.join(HERE, *rel.split("/"))
        rep = field_agreement.run(os.path.join(ROOT, "extraction_outputs", *rel.split("/")) + ".json",
                                  os.path.join(out, "2_match.json"), out)
        reps.append(rep)
        s = rep["summary"]
        print(f"{s['matched_gold']:3d}/{s['gold_rules']:3d} matched  {rep['extraction']}")
    field_agreement.summarize(reps, HERE)
    print("summary: evaluation_outputs/test_validation/fields_summary.md")


if __name__ == "__main__":
    main()
