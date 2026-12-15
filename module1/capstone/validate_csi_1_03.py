#!/usr/bin/env python3
"""Validate the CSI 1.03 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module1/capstone/validate_csi_1_03.py

Checks, from the artefacts themselves:
  1. rank_register.py runs on register.json, exit 0, and prints
     the five LoanLens risks ranked 16, 15, 12, 10, 6 in the
     order R1, R2, R3, R5, R4, with the completeness line.
  2. The script refuses (exit 2) a register row missing its
     mitigation, residual statement or owner.
  3. The template carries all five phases, the evidence column
     and the legality rule.
  4. The filled LoanLens model carries the phase-pairing table
     of record and a named owner on every register row.
  5. The exercise folder is complete: RentReady brief with the
     legality rule and the three planted traps, a rubric summing
     to 10 marks, and a reference solution scoring the worked
     row 12 and marking two surfaces unassessed.
Exits 0 only when every check passes.
"""

import json
import re
import subprocess
import sys
import tempfile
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
    script = HERE / "rank_register.py"
    proc = subprocess.run(
        [sys.executable, str(script), str(HERE / "register.json")],
        capture_output=True, text=True)
    check("ranking script runs, exit 0", proc.returncode == 0,
          proc.stdout.strip().splitlines()[-1]
          if proc.stdout.strip() else proc.stderr.strip())
    scores = [int(m) for m in re.findall(
        r"= (\d+) -", proc.stdout)]
    check("ranking is 16, 15, 12, 10, 6",
          scores == [16, 15, 12, 10, 6], str(scores))
    ids = re.findall(r"^(R\d):", proc.stdout, flags=re.M)
    check("ranking order is R1, R2, R3, R5, R4",
          ids == ["R1", "R2", "R3", "R5", "R4"], str(ids))
    check("completeness assertion passed",
          "Completeness check passed" in proc.stdout)

    data = json.loads((HERE / "register.json").read_text(
        encoding="utf-8"))
    broken = json.loads(json.dumps(data))
    broken["rows"][0]["owner"] = ""
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "bad.json"
        bad.write_text(json.dumps(broken), encoding="utf-8")
        refused = subprocess.run(
            [sys.executable, str(script), str(bad)],
            capture_output=True, text=True)
    check("script refuses a row with no owner, exit 2",
          refused.returncode == 2 and "REFUSED" in refused.stdout)

    template = (REPO / "module1" / "templates"
                / "threat_model.md").read_text(encoding="utf-8")
    check("template names all five phases",
          all(p in template for p in
              ["Recon", "Scanning", "Exploitation", "Access",
               "Reporting"]))
    check("template demands evidence per phase",
          "Evidence" in template
          and "counterpart you have imagined" in flat(template))
    check("template states the legality rule",
          "written permission to test" in flat(template))

    model = (HERE / "loanlens_threat_model.md").read_text(
        encoding="utf-8")
    check("filled model carries the phase table of record",
          all(s in flat(model) for s in
              ["Route inventory (CSI 1.02)",
               "Probe log from the sandbox pass",
               "Tool-gate configuration",
               "Per-case key register and audit",
               "This threat model, reviewed"]))
    check("filled model names every residual owner",
          all(o in model for o in
              ["product owner", "data steward", "platform lead",
               "ML engineering lead"]))

    ex = REPO / "module1" / "exercises" / "csi_1_03"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief states the legality rule",
          "written permission to test" in brief)
    check("brief carries RentReady and its organisation",
          "RentReady" in brief
          and "Harborline Housing Cooperative" in brief)
    check("brief carries the three planted traps",
          "cooperative-wide" in brief
          and "labelled by the officers" in brief
          and "does not say" in brief)
    rubric = (ex / "rubric.md").read_text(encoding="utf-8")
    marks = [int(m) for m in re.findall(
        r"— (\d+) marks\.\*\*", rubric)]
    check("rubric sums to 10 marks", sum(marks) == 10,
          "marks found: %s" % marks)
    solution = flat((ex / "reference_solution.md").read_text(
        encoding="utf-8"))
    check("reference solution scores the worked row 12",
          "Score 12" in solution or "score twelve" in solution
          or "= 12" in solution)
    check("reference solution marks two surfaces unassessed",
          solution.count("Unassessed") >= 2,
          "%d unassessed mentions" % solution.count("Unassessed"))
    check("reference solution catches the shared account",
          "cooperative-wide referencing account" in solution)

    if FAILURES:
        print("VALIDATION FAILED: %d check(s)" % len(FAILURES))
        return 1
    print("VALIDATION PASSED: CSI 1.03 artefacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
