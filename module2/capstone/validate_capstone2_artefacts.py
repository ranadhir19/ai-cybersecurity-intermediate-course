#!/usr/bin/env python3
"""Validate the Capstone 2 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module2/capstone/validate_capstone2_artefacts.py

Checks, from the artefacts themselves:
  1. capstone2_lab.py runs, exit 0, and prints the numbers of
     record (clean 196/200, undefended flips 36/200, fixed-step
     0 flips with 100 abstained, clean abstention cost 38/200,
     adaptive 196 flips with 0 abstained, extraction fidelity
     200/200 at 2,000 queries, monitor flag at query 251, the
     five-account split flagged 0 times).
  2. validate_capstone2.py runs on reference_report.json,
     exit 0, and prints the pass line.
  3. The validator refuses (exit 1) a report whose residual
     risk is written as none, a report missing an adaptive
     test, and a report with only one family.
  4. The brief carries the legality rule, the six-part
     deliverable and the vendor note claiming zero flips.
  5. The template carries its sections and the legality rule.
  6. The reference report carries the numbers of record, the
     vendor-note answer and the validator's pass line.
  7. The rubric carries the four 25 percent quarters and the
     honesty gate; the exercise folder carries the submission
     README and a 13-item checklist naming the vendor note.
Exits 0 only when every check passes.
"""

import copy
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
FAILURES = []
COUNT = [0]


def check(label, ok, detail=""):
    COUNT[0] += 1
    print(("PASS" if ok else "FAIL") + ": " + label
          + ((" - " + detail) if detail else ""))
    if not ok:
        FAILURES.append(label)


def flat(text):
    return re.sub(r"\s+", " ", text)


def read(path):
    return path.read_text(encoding="utf-8")


def run_report_validator(report):
    with tempfile.NamedTemporaryFile(
            "w", suffix=".json", delete=False) as fh:
        json.dump(report, fh)
        name = fh.name
    proc = subprocess.run(
        [sys.executable, str(HERE / "validate_capstone2.py"), name],
        capture_output=True, text=True)
    Path(name).unlink()
    return proc


def main():
    lab = subprocess.run(
        [sys.executable, str(HERE / "capstone2_lab.py")],
        capture_output=True, text=True)
    out = lab.stdout
    check("lab script runs, exit 0", lab.returncode == 0,
          lab.stderr.strip()[:200])
    check("lab prints clean 196/200", "clean: 196/200" in out)
    check("lab prints undefended flips 36/200",
          "evasion undefended flips: 36/200" in out)
    check("lab prints fixed-step 0 flips, 100 abstained",
          "flips 0/200, abstained 100/200" in out)
    check("lab prints clean abstention cost 38/200",
          "clean abstention cost: 38/200" in out)
    check("lab prints adaptive 196 flips, 0 abstained",
          "flips 196/200, abstained 0/200" in out)
    check("lab prints extraction fidelity 200/200",
          "extraction fidelity at 2000 queries: 200/200" in out)
    check("lab prints monitor flag at query 251",
          "campaign flagged at query 251" in out)
    check("lab prints the split flagged 0 times",
          "flagged 0 times" in out)

    report = json.loads(read(HERE / "reference_report.json"))
    proc = run_report_validator(report)
    check("report validator runs, exit 0", proc.returncode == 0,
          proc.stdout.strip().splitlines()[0]
          if proc.stdout.strip() else proc.stderr.strip())
    check("validator prints the pass line",
          "CAPSTONE CHECK PASSED: 2 families (evasion, extraction)"
          in proc.stdout)

    dishonest = copy.deepcopy(report)
    dishonest["families"][0]["residual_risk"] = "none"
    check("validator refuses a residual risk written as none",
          run_report_validator(dishonest).returncode == 1)

    no_adaptive = copy.deepcopy(report)
    del no_adaptive["families"][1]["adaptive_test"]
    check("validator refuses a family missing its adaptive test",
          run_report_validator(no_adaptive).returncode == 1)

    one_family = copy.deepcopy(report)
    one_family["families"] = one_family["families"][:1]
    check("validator refuses a report with only one family",
          run_report_validator(one_family).returncode == 1)

    brief = flat(read(HERE / "capstone2_brief.md"))
    check("brief carries the legality rule",
          "Only systems you own, or systems you hold written "
          "permission to test" in brief)
    check("brief carries the vendor note",
          "zero adversarial flips in testing" in brief)
    check("brief names the six-part deliverable",
          "six parts" in brief and "honest-evaluation checklist" in brief)

    template = flat(read(HERE / "capstone_template.md"))
    check("template carries its sections",
          all(s in template for s in (
              "Scope statement", "Family record",
              "Honest-evaluation checklist", "Closing note")))
    check("template carries the legality rule",
          "Only systems you own" in template)

    ref = flat(read(HERE / "reference_report.md"))
    check("reference report carries the numbers of record",
          all(s in ref for s in (
              "196 of 200", "36 of 200", "38 of 200",
              "query 251", "200 of 200 test points")))
    check("reference report answers the vendor note",
          "The gate's true rating is not zero flips" in ref)
    check("reference report records the validator pass",
          "CAPSTONE CHECK PASSED: 2 families" in ref)

    rubric = flat(read(HERE / "rubric.md"))
    check("rubric carries the four quarters at 25 percent",
          rubric.count("25 percent") >= 4)
    check("rubric carries the honesty gate",
          "fails the capstone" in rubric)

    ex = REPO / "module2" / "exercises" / "capstone2"
    readme = flat(read(ex / "README.md"))
    checklist = flat(read(ex / "submission_checklist.md"))
    check("exercise README carries the legality rule",
          "Only systems you own" in readme)
    check("checklist names the vendor-note check",
          "vendor note" in checklist)
    check("checklist holds thirteen items",
          checklist.count("- [ ]") == 13,
          str(checklist.count("- [ ]")))

    print()
    if FAILURES:
        print(f"VALIDATION FAILED: {len(FAILURES)} of {COUNT[0]} checks")
        return 1
    print(f"ALL {COUNT[0]} CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
