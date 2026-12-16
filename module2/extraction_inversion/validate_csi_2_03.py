#!/usr/bin/env python3
"""Validate the CSI 2.03 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module2/extraction_inversion/validate_csi_2_03.py

Checks, from the artefacts themselves:
  1. extraction_inversion_lab.py runs, exit 0, and prints the exact
     measured numbers of record (clean 170/200, fidelity
     175/181/182/181 at 200/500/1000/2000 queries, monitor flagged
     at query 251, membership 191/200 with confidence and 105/200
     label-only, mean confidence 0.910 against 0.636, inversion
     1.48 against 2.37).
  2. lab_results.md carries those numbers with the plateau,
     storing-model, output-restriction and region-not-record
     limits stated.
  3. The lab README states the legality rule and names the
     controls paired with the attacks.
  4. The exposure-review frame carries the exposure located, the
     cheapest effective control, the residual stated, the legality
     rule and the sign-off block.
  5. The exercise folder is complete: brief with the three designs
     and the legality rule, a template requiring the learner's own
     run, a rubric summing to 10 marks, and a reference solution
     locating all three exposures with residuals as rates.
Exits 0 only when every check passes.
"""

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
FAILURES = []


def check(label, ok, detail=""):
    print(("PASS" if ok else "FAIL") + ": " + label
          + ((" - " + detail) if detail else ""))
    if not ok:
        FAILURES.append(label)


def flat(text):
    return re.sub(r"\s+", " ", text)


def main():
    proc = subprocess.run(
        [sys.executable, str(HERE / "extraction_inversion_lab.py")],
        capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0,
          proc.stderr.strip()[:200])
    check("lab prints the numbers of record",
          all(s in proc.stdout for s in [
              "Training rows stored by the model: 240",
              "Clean test accuracy: 170/200",
              "Extraction with 200 queries: surrogate fidelity 175/200",
              "Extraction with 500 queries: surrogate fidelity 181/200",
              "Extraction with 1000 queries: surrogate fidelity 182/200",
              "Extraction with 2000 queries: surrogate fidelity 181/200",
              "campaign flagged at query 251",
              "Membership inference at the fixed confidence threshold 0.9: 191/200",
              "Mean confidence: members 0.910, non-members 0.636",
              "label-only output (correctness signal): 105/200",
              "recovered prototype distance to the true review centre: 1.48",
              "LAB CHECK PASSED"]))

    results = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry the numbers",
          all(s in results for s in ["170/200", "175, 181, 182 and 181",
                                     "query 251", "191 of 200",
                                     "105 of 200", "1.48", "2.37"]))
    check("results state the plateau limit",
          "the surrogate's own shape" in results)
    check("results state the storing-model condition",
          "a property of a storing model" in results)
    check("results state both halves of output restriction",
          "does not stop extraction" in results
          and "taxes inversion" in results)
    check("results state inversion recovers a region not a record",
          "Inversion recovers a region, not a record" in results)
    check("results state the differential privacy price",
          "strongest exactly where data is scarcest" in results)

    readme = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("lab README states the legality rule",
          "written permission to test" in readme)
    check("lab README names the paired controls",
          "query monitoring, rate shaping, output restriction" in readme)

    frame = flat((REPO / "module2" / "templates"
                  / "api_exposure_review.md").read_text(
                      encoding="utf-8"))
    check("frame locates the exposure",
          "The exposure, located" in frame and "earns nothing" in frame)
    check("frame states the legality rule",
          "written permission to test" in frame)
    check("frame orders controls by cost",
          "monitoring before shaping" in frame)
    check("frame requires the residual and sign-off",
          "The residual, stated" in frame and "Sign-off" in frame
          and "is declared simply safe" in frame)

    ex = REPO / "module2" / "exercises" / "csi_2_03"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief states the legality rule",
          "written permission to test" in brief)
    check("exercise brief names all three designs",
          all(s in brief for s in ["QuoteLight", "ClinicSort",
                                   "VendorScore"]))
    tmpl = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template requires the learner's own run",
          "someone else's run" in tmpl)
    rubric = (ex / "rubric.md").read_text(encoding="utf-8")
    marks = [int(m) for m in re.findall(r"— (\d+) marks\.\*\*", rubric)]
    check("rubric sums to 10 marks", sum(marks) == 10,
          "marks found: %s" % marks)
    solution = flat((ex / "reference_solution.md").read_text(
        encoding="utf-8"))
    check("reference solution locates all three exposures",
          all(s in solution for s in ["QuoteLight", "ClinicSort",
                                      "VendorScore"]))
    check("reference solution makes the monitor ClinicSort's control",
          "The monitor, not the authentication" in solution)
    check("reference solution states VendorScore's residual as a rate",
          "slow extraction measured in months" in solution)
    check("reference solution never declares a design safe",
          "never declared safe" in solution)

    if FAILURES:
        print("VALIDATION FAILED: %d check(s)" % len(FAILURES))
        return 1
    print("VALIDATION PASSED: CSI 2.03 artefacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
