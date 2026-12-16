#!/usr/bin/env python3
"""Validate the CSI 3.01 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module3/pineassist/validate_csi_3_01.py

Checks, from the artefacts themselves:
  1. layered_defence.py runs, exit 0, and prints the exact
     verdicts of record (S1 allow, S2 block, S3 contain,
     S4 approve_gate, S5 block; suite 5/5 matched) with the
     honest limit printed by the script itself.
  2. lab_results.md carries those verdicts, the per-layer
     account and the honest limit.
  3. The lab README states the legality rule, the tool limit
     enforced inside the tool, and the layer order.
  4. The checklist template carries all six layers in meeting
     order, the OWASP ten with its citation, the per-layer table
     and the residual-risk section.
  5. The exercise folder is complete: brief with the TravelTidy
     design and the legality rule, a template with the placement
     fields and the unassessed-surfaces rule, a rubric summing
     to 10 marks (4/3/3), and a reference solution placing
     delimiting at the web-page boundary with its bypass and
     marking retention unassessed.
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
        [sys.executable, str(HERE / "layered_defence.py")],
        capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0,
          proc.stderr.strip()[:200])
    check("lab prints the verdicts of record",
          all(s in proc.stdout for s in [
              "S1: allow", "S2: block", "S3: contain",
              "S4: approve_gate", "S5: block",
              "Suite: 5/5 matched", "LAB CHECK PASSED"]))
    check("lab prints the honest limit",
          "screening is a word list" in proc.stdout
          and "paraphrased instruction" in proc.stdout)

    results = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry the verdicts",
          all(s in results for s in ["S1 allow", "S2 block",
                                     "S3 contain", "S4 approve_gate",
                                     "S5 block", "5/5 matched"]))
    check("results state the honest limit",
          "No layer here is a proof" in results
          and "not been run honestly" in results)

    readme = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("lab README states the legality rule",
          "Only systems you own, or systems you hold written permission to test" in readme)
    check("lab README states the in-tool limit",
          "limit of 50 enforced inside the tool" in readme)
    check("lab README names the suite-only scope",
          "run only against your own provided app" in readme)

    tpl = flat((REPO / "module3" / "templates" / "layered_defence_checklist.md").read_text(encoding="utf-8"))
    check("checklist carries all six layers",
          all(s in tpl for s in ["Instruction hierarchy",
                                 "Delimiting and spotlighting",
                                 "Screening",
                                 "Least-privilege tools",
                                 "Dual-model pattern",
                                 "Human approval"]))
    check("checklist carries the OWASP ten with citation",
          all(s in tpl for s in ["LLM01", "LLM10",
                                 "OWASP Top 10 for LLM Applications 2025"]))
    check("checklist carries table and residual sections",
          "Per-layer table" in tpl or "per-layer table" in tpl
          and "Residual risk" in tpl)

    ex = REPO / "module3" / "exercises" / "csi_3_01"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief carries the TravelTidy design",
          "TravelTidy" in brief and "messaging tool" in brief
          and "calendar tool" in brief)
    check("exercise brief states the legality rule",
          "written permission to test" in brief)
    template = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template has the placement fields",
          all(s in template for s in ["Placed at", "Mechanism",
                                      "Expected bypass",
                                      "Compensating layer",
                                      "unassessed"]))
    rubric = flat((ex / "rubric.md").read_text(encoding="utf-8"))
    marks = [int(m) for m in re.findall(r"— (\d+) marks", rubric)]
    check("rubric sums to 10 marks (4/3/3)",
          marks == [4, 3, 3] and sum(marks) == 10, str(marks))
    check("rubric bars the floating-layer claim",
          "float free of the design" in rubric
          and "claims a layer ends injection" in rubric)
    ref = flat((ex / "reference_solution.md").read_text(encoding="utf-8"))
    check("reference solution places delimiting with its bypass",
          "delimiting stops instructions, not lies" in ref
          and "approval gate on the messaging tool" in ref)
    check("reference solution gates messaging before calendar",
          "approval gates belong there before they belong on the calendar" in ref)
    check("reference solution marks retention unassessed",
          "Retention between trips is unassessed" in ref)
    check("reference solution owns the residual",
          "Owner: the TravelTidy product owner" in ref)

    print()
    if FAILURES:
        print("VALIDATION FAILED: %d check(s): %s"
              % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
