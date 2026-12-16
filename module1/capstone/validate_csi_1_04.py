#!/usr/bin/env python3
"""Validate the CSI 1.04 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module1/capstone/validate_csi_1_04.py

Checks, from the artefacts themselves:
  1. check_requirements.py runs on requirements.json, exit 0, and
     prints the pass line with REQ-1, REQ-2 and REQ-3 closing
     R1 (16), R2 (15) and R3 (12).
  2. The checker refuses (exit 1) a requirement row missing its
     test, and a row whose acceptance criterion is not in the
     course form.
  3. The template carries the seven fields, the legality rule,
     the abuse-case index with open holes, and the sign-off block.
  4. The filled LoanLens pack carries the three measured
     thresholds, the three sign-off owners, and the two open
     holes listed as open.
  5. The exercise folder is complete: InvoiceLens brief with the
     legality rule and the three planted traps, a rubric summing
     to 10 marks, and a reference solution with the worked twin's
     zero-payment threshold, the cooperative-wide credential case,
     and two surfaces marked unassessed.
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


def run_checker(path):
    return subprocess.run(
        [sys.executable, str(HERE / "check_requirements.py"),
         str(path)], capture_output=True, text=True)


def main():
    proc = run_checker(HERE / "requirements.json")
    check("pack checker runs, exit 0", proc.returncode == 0,
          proc.stdout.strip().splitlines()[-1]
          if proc.stdout.strip() else proc.stderr.strip())
    check("pack check pass line printed",
          "PACK CHECK PASSED: 3 requirements" in proc.stdout)
    check("REQ-1, REQ-2, REQ-3 close R1 (16), R2 (15), R3 (12)",
          all(s in proc.stdout for s in
              ["REQ-1 closes R1 document instruction (score 16)",
               "REQ-2 closes R2 poisoned bureau file (score 15)",
               "REQ-3 closes R3 credit-key abuse (score 12)"]))

    data = json.loads((HERE / "requirements.json").read_text(
        encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmp:
        broken = json.loads(json.dumps(data))
        broken["requirements"][1]["test"] = ""
        bad = Path(tmp) / "bad.json"
        bad.write_text(json.dumps(broken), encoding="utf-8")
        refused = run_checker(bad)
        check("checker refuses a row missing its test, exit 1",
              refused.returncode == 1
              and "REQ-2: missing test" in refused.stdout)
        broken2 = json.loads(json.dumps(data))
        broken2["requirements"][0]["acceptance"] = \
            "The system shall be secure."
        bad2 = Path(tmp) / "bad2.json"
        bad2.write_text(json.dumps(broken2), encoding="utf-8")
        refused2 = run_checker(bad2)
        check("checker refuses an acceptance not in the course form",
              refused2.returncode == 1
              and "not in the course form" in refused2.stdout)

    template = flat((REPO / "module1" / "templates"
                     / "requirements_and_tests.md").read_text(
                         encoding="utf-8"))
    check("template carries the seven fields",
          all(s in template for s in
              ["**ID**", "**Register row**", "**Adversary**",
               "**Requirement**", "**Mechanism**", "**Test**",
               "**Acceptance criterion**"]))
    check("template states the legality rule",
          "written permission to test" in template)
    check("template lists open holes in the open",
          "open hole" in template)
    check("template carries the sign-off block",
          "sign-off" in template.lower()
          and "re-earned" in template)

    pack = flat((HERE / "loanlens_requirements.md").read_text(
        encoding="utf-8"))
    check("filled pack carries the three thresholds",
          all(s in pack for s in
              ["0 of 20 steered documents",
               "refused 100 percent of the time",
               "0 successful out-of-case lookups"]))
    check("filled pack names the three sign-off owners",
          all(s in pack for s in
              ["product owner", "Data steward", "Platform lead"]))
    check("filled pack lists two open holes as open",
          pack.count("OPEN HOLE") == 2,
          "%d open holes" % pack.count("OPEN HOLE"))

    ex = REPO / "module1" / "exercises" / "csi_1_04"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief states the legality rule",
          "written permission to test" in brief)
    check("brief carries InvoiceLens and its organisation",
          "InvoiceLens" in brief
          and "Northfield Freight Cooperative" in brief)
    check("brief carries the three planted traps",
          "cooperative-wide credential" in brief
          and "labelled paid or queried by the officers" in brief
          and "does not say" in brief)
    rubric = (ex / "rubric.md").read_text(encoding="utf-8")
    marks = [int(m) for m in re.findall(
        r"— (\d+) marks\.\*\*", rubric)]
    check("rubric sums to 10 marks", sum(marks) == 10,
          "marks found: %s" % marks)
    solution = flat((ex / "reference_solution.md").read_text(
        encoding="utf-8"))
    check("reference solution states the zero-payment threshold",
          "zero payments scheduled against unconfirmed details"
          in solution)
    check("reference solution catches the shared credential",
          "cooperative-wide credential" in solution)
    check("reference solution catches history as adversary",
          "History as the adversary" in solution)
    check("reference solution marks two surfaces unassessed",
          solution.count("Unassessed") >= 2,
          "%d unassessed mentions" % solution.count("Unassessed"))

    if FAILURES:
        print("VALIDATION FAILED: %d check(s)" % len(FAILURES))
        return 1
    print("VALIDATION PASSED: CSI 1.04 artefacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
