#!/usr/bin/env python3
"""Validate the CSI 2.04 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module2/honest_evaluation/validate_csi_2_04.py

Checks, from the artefacts themselves:
  1. honest_eval_lab.py runs, exit 0, and prints the exact
     measured numbers of record (clean 194/200, gate flips
     11/200 fixed with 57 abstained and 157/200 adaptive with
     0 abstained, screen 49/50 careless and 26/50 targeted,
     monitor flagged at query 251 single-account and 0 times
     against the five-account split, 2000 queries in 2 windows).
  2. lab_results.md carries those numbers with a revised rating
     and the further control per defence.
  3. The lab README states the legality rule, names the three
     defence patterns and their thresholds.
  4. The demand frame carries adversary, adaptivity,
     pre-registered criteria, residual publication, the legality
     rule and the sign-off block.
  5. The exercise folder is complete: brief with the vendor
     claim and the legality rule, a template with all four
     sections, a rubric summing to 10 marks (3/4/3), and a
     reference solution demanding adaptivity with its conditions.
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
        [sys.executable, str(HERE / "honest_eval_lab.py")],
        capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0,
          proc.stderr.strip()[:200])
    check("lab prints the numbers of record",
          all(s in proc.stdout for s in [
              "Evasion clean correct: 194/200",
              "flips 11/200, abstained 57/200",
              "flips 157/200, abstained 0/200",
              "random flips caught 49/50, targeted near-boundary flips caught 26/50",
              "single-account campaign flagged at query 251",
              "2000 queries in 2 windows, flagged 0 times",
              "LAB CHECK PASSED"]))

    results = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry the numbers",
          all(s in results for s in ["194/200", "11/200", "157/200",
                                     "49/50", "26/50", "query 251",
                                     "0 times", "2 windows"]))
    check("results revise every rating",
          results.count("Revised rating") == 3)
    check("results name the further controls",
          all(s in results for s in ["larger-perturbation visibility",
                                     "provenance",
                                     "cross-account correlation"]))
    check("results state the honest limit",
          "changes the claim, not the artefact" in results)

    readme = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("lab README states the legality rule",
          "Only systems you own, or systems you hold written permission to test" in readme)
    check("lab README names the defence patterns",
          all(s in readme for s in ["abstention gate at 0.30",
                                    "distance screen at 1.2",
                                    "250-per-600-seconds"]))
    check("lab README names the simplification honestly",
          "stand for the earlier defence patterns" in readme)

    frame = flat((REPO / "module2" / "templates" / "evaluation_demand_frame.md").read_text(encoding="utf-8"))
    check("frame carries the four sections",
          all(s in frame for s in ["The adversary, specified",
                                  "Adaptivity, required",
                                  "Pass and fail criteria, pre-registered",
                                  "The residual, published"]))
    check("frame states the legality rule",
          "written permission to test" in frame)
    check("frame requires independence and side-by-side reporting",
          "independent of its designers" in frame
          and "side by side" in frame)
    check("frame voids post-hoc criterion edits",
          "voids the evaluation" in frame)
    check("frame carries the sign-off block", "Sign-off" in frame)

    ex = REPO / "module2" / "exercises" / "csi_2_04"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief carries the vendor claim",
          "under two percent" in brief and "independently tested" in brief)
    check("exercise brief states the legality rule",
          "written permission to test" in brief)
    template = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template has all four sections",
          all(s in template for s in ["The adversary, specified",
                                      "Adaptivity, required",
                                      "Pass and fail criteria, pre-registered",
                                      "The residual, published"]))
    rubric = flat((ex / "rubric.md").read_text(encoding="utf-8"))
    marks = [int(m) for m in re.findall(r"— (\d+) marks", rubric)]
    check("rubric sums to 10 marks (3/4/3)",
          marks == [3, 4, 3] and sum(marks) == 10, str(marks))
    check("rubric names the three traps",
          all(s in rubric for s in ["demands the impossible",
                                    "vendor's own test report",
                                    "before the denominator exists"]))
    ref = flat((ex / "reference_solution.md").read_text(encoding="utf-8"))
    check("reference solution demands adaptivity with conditions",
          all(s in ref for s in ["full design and thresholds before testing",
                                 "not replayed from the undefended one",
                                 "chosen by the evaluators",
                                 "side by side"]))
    check("reference solution pre-registers its criterion",
          "written and dated before any run" in ref
          and "voids the evaluation" in ref)
    check("reference solution publishes the residual",
          "signed by the vendor as a standing statement" in ref)

    print()
    if FAILURES:
        print("VALIDATION FAILED: %d check(s): %s"
              % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
