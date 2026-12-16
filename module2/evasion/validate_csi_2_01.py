#!/usr/bin/env python3
"""Validate the CSI 2.01 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module2/evasion/validate_csi_2_01.py

Checks, from the artefacts themselves:
  1. evasion_lab.py runs, exit 0, and prints the exact measured
     numbers of record (200 clean, 137 flips undefended, 50 flips
     defended, 150 abstained, 0 clean abstentions).
  2. lab_results.md carries those numbers with the budget, the
     synthetic-set limit, and the grid-aware limit stated.
  3. The evasion README states the legality rule and both defences.
  4. The residual-risk template carries the four sentences, the
     legality rule, and the sign-off block with re-earned wording.
  5. The exercise folder is complete: brief with the legality rule,
     a template requiring the learner's own run, a rubric summing
     to 10 marks, and a reference solution with the measured rate,
     the untested grid-aware attack, and the abstention-rate signal.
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
        [sys.executable, str(HERE / "evasion_lab.py")],
        capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0,
          proc.stderr.strip()[:200])
    check("lab prints the numbers of record",
          all(s in proc.stdout for s in [
              "Clean accuracy (undefended): 200/200",
              "Adversarial success vs undefended model: 137/200",
              "Adversarial flips after both defences: 50/200",
              "Adversarial inputs abstained on: 150/200",
              "Clean inputs abstained on (cost of Defence B): 0/200",
              "LAB CHECK PASSED"]))

    results = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry the budget and the numbers",
          all(s in results for s in ["0.55", "137/200", "50/200",
                                     "150/200", "0/200"]))
    check("results state the synthetic-set limit",
          "far from the boundary by construction" in results)
    check("results state the grid-aware limit",
          "aim at the grid" in results)
    check("results never call the model secure as a claim",
          "never described as secure" in results)

    readme = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("lab README states the legality rule",
          "written permission to test" in readme)
    check("lab README names both defences",
          "quantisation" in readme and "abstention" in readme)

    template = flat((REPO / "module2" / "templates"
                     / "residual_risk_paragraph.md").read_text(
                         encoding="utf-8"))
    check("template carries the four sentences",
          all(s in template for s in ["Sentence 1", "Sentence 2",
                                      "Sentence 3", "Sentence 4"]))
    check("template states the legality rule",
          "written permission to test" in template)
    check("template carries the sign-off block",
          "Sign-off" in template and "re-earned" in template)

    ex = REPO / "module2" / "exercises" / "csi_2_01"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief states the legality rule",
          "written permission to test" in brief)
    check("exercise brief names the deliverable",
          "residual-risk paragraph" in brief)
    tmpl = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template requires the learner's own run",
          "someone else's run" in tmpl)
    rubric = (ex / "rubric.md").read_text(encoding="utf-8")
    marks = [int(m) for m in re.findall(r"— (\d+) marks\.\*\*", rubric)]
    check("rubric sums to 10 marks", sum(marks) == 10,
          "marks found: %s" % marks)
    solution = flat((ex / "reference_solution.md").read_text(
        encoding="utf-8"))
    check("reference solution states the measured rate and budget",
          "50 of 200" in solution and "0.55" in solution)
    check("reference solution states the grid attack as untested",
          "has not been run yet" in solution)
    check("reference solution names the abstention-rate signal",
          "abstention rate itself" in solution)
    check("reference solution never claims the model is secure",
          "never says the model is secure" in solution)

    if FAILURES:
        print("VALIDATION FAILED: %d check(s)" % len(FAILURES))
        return 1
    print("VALIDATION PASSED: CSI 2.01 artefacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
