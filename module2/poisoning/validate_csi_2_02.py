#!/usr/bin/env python3
"""Validate the CSI 2.02 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module2/poisoning/validate_csi_2_02.py

Checks, from the artefacts themselves:
  1. poisoning_lab.py runs, exit 0, and prints the exact measured
     numbers of record (194 clean, flips 195/194/192, backdoor
     clean 186 with trigger 11/100 against 0/100, screening 41/50
     caught and 9/50 missed, corpus 5 planted retrievals to 0).
  2. lab_results.md carries those numbers with the noise, boundary
     and provenance limits stated.
  3. The poisoning README states the legality rule and names the
     screening pipeline.
  4. The checklist frame carries provenance first, verification in
     order, rejection criteria, the corpus gate, the legality rule
     and the sign-off block.
  5. The exercise folder is complete: brief with the legality rule,
     a template requiring the learner's own run, a rubric summing
     to 10 marks, and a reference solution with per-row provenance,
     stated samples and thresholds, and the corpus governed.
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
        [sys.executable, str(HERE / "poisoning_lab.py")],
        capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0,
          proc.stderr.strip()[:200])
    check("lab prints the numbers of record",
          all(s in proc.stdout for s in [
              "Clean test accuracy (clean training): 194/200",
              "Label flips at 2 percent: test accuracy 195/200",
              "Label flips at 5 percent: test accuracy 194/200",
              "Label flips at 10 percent: test accuracy 192/200",
              "Backdoor (30 planted rows): clean test accuracy 186/200",
              "classified as target 'routine': 11/100 (clean model: 0/100)",
              "Screening caught: 41/50 / Missed: 9/50",
              "Poisoned documents retrieved before screening: 5/105 retrieved",
              "after provenance screening: 0/100 retrieved",
              "LAB CHECK PASSED"]))

    results = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry the numbers",
          all(s in results for s in ["194/200", "195/200", "192/200",
                                     "186/200", "11 of 100", "41 of 50",
                                     "misses 9"]))
    check("results state the noise limit",
          "inside run-to-run noise" in results)
    check("results state the boundary limit",
          "cannot tell malice from honest error at the boundary" in results)
    check("results state the provenance limit",
          "Provenance proves origin, not innocence" in results)
    check("results never call screened data clean as a claim",
          "never described as clean" in results)

    readme = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("lab README states the legality rule",
          "written permission to test" in readme)
    check("lab README names the screening pipeline",
          "provenance, range validation, outlier screening" in readme)

    frame = flat((REPO / "module2" / "templates"
                  / "data_acceptance_checklist.md").read_text(
                      encoding="utf-8"))
    check("frame puts provenance first",
          "Provenance first" in frame and "quarantine, never silent acceptance" in frame)
    check("frame states the legality rule",
          "written permission to test" in frame)
    check("frame carries rejection criteria and the corpus gate",
          "Rejection criteria, stated in advance" in frame
          and "The corpus gate" in frame)
    check("frame carries the sign-off block",
          "Sign-off" in frame and "re-earned on every ingest" in frame)

    ex = REPO / "module2" / "exercises" / "csi_2_02"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief states the legality rule",
          "written permission to test" in brief)
    check("exercise brief names the deliverable",
          "data-acceptance checklist" in brief)
    tmpl = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template requires the learner's own run",
          "someone else's run" in tmpl)
    rubric = (ex / "rubric.md").read_text(encoding="utf-8")
    marks = [int(m) for m in re.findall(r"— (\d+) marks\.\*\*", rubric)]
    check("rubric sums to 10 marks", sum(marks) == 10,
          "marks found: %s" % marks)
    solution = flat((ex / "reference_solution.md").read_text(
        encoding="utf-8"))
    check("reference solution requires per-row provenance",
          "not provenance for a row" in solution)
    check("reference solution states sample and thresholds",
          "200 randomly sampled rows" in solution
          and "4 percent" in solution and "8 percent" in solution)
    check("reference solution governs the corpus",
          "retrieval corpus" in solution and "right signer" in solution)
    check("reference solution never calls screened data trusted",
          "never calls screened data trusted or clean" in solution)

    if FAILURES:
        print("VALIDATION FAILED: %d check(s)" % len(FAILURES))
        return 1
    print("VALIDATION PASSED: CSI 2.02 artefacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
