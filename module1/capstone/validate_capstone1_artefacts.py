#!/usr/bin/env python3
"""Validate the Capstone 1 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module1/capstone/validate_capstone1_artefacts.py

Checks, from the artefacts themselves:
  1. validate_capstone1.py runs on reference_model.json, exit 0,
     and prints the pass line with ranked scores R1=16, R2=15,
     R3=12, R5=10, R4=6.
  2. The validator refuses (exit 1) a model that omits the
     extraction row R4 (the vendor-note trap), a model whose
     residual risk is written as none, and a model missing a
     requirement field.
  3. The brief carries the legality rule, the six-part
     deliverable and the vendor note about encryption at rest.
  4. The template carries all six sections, the legality rule
     and the course acceptance form.
  5. The reference model document carries the five ranked
     scores, the five owners, the vendor-note answer and the
     validator's recorded pass line.
  6. The rubric carries the four 25 percent quarters and the
     honesty gate; the exercise folder carries the submission
     README and a checklist naming the extraction row.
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


def check(label, ok, detail=""):
    print(("PASS" if ok else "FAIL") + ": " + label
          + ((" - " + detail) if detail else ""))
    if not ok:
        FAILURES.append(label)


def flat(text):
    return re.sub(r"\s+", " ", text)


def read(path):
    return path.read_text(encoding="utf-8")


def run_validator(model):
    with tempfile.NamedTemporaryFile(
            "w", suffix=".json", delete=False) as fh:
        json.dump(model, fh)
        name = fh.name
    proc = subprocess.run(
        [sys.executable, str(HERE / "validate_capstone1.py"), name],
        capture_output=True, text=True)
    Path(name).unlink()
    return proc


def main():
    model = json.loads(read(HERE / "reference_model.json"))
    proc = run_validator(model)
    check("capstone validator runs, exit 0", proc.returncode == 0,
          proc.stdout.strip().splitlines()[0]
          if proc.stdout.strip() else proc.stderr.strip())
    check("validator prints the pass line",
          "CAPSTONE CHECK PASSED: 5 register rows, 3 requirements, "
          "6 asset classes, 6 surfaces, 5 phase pairings"
          in proc.stdout)
    check("ranked scores are R1=16, R2=15, R3=12, R5=10, R4=6",
          "R1=16, R2=15, R3=12, R5=10, R4=6" in proc.stdout)

    trapped = copy.deepcopy(model)
    trapped["register"] = [r for r in trapped["register"]
                           if r["id"] != "R4"]
    proc = run_validator(trapped)
    check("validator refuses a model omitting R4 (the trap)",
          proc.returncode == 1)

    dishonest = copy.deepcopy(model)
    dishonest["register"][0]["residual_risk"] = "none"
    proc = run_validator(dishonest)
    check("validator refuses a residual risk written as none",
          proc.returncode == 1)

    broken = copy.deepcopy(model)
    del broken["requirements"][0]["test"]
    proc = run_validator(broken)
    check("validator refuses a requirement missing its test",
          proc.returncode == 1)

    brief = flat(read(HERE / "capstone1_brief.md"))
    check("brief carries the legality rule",
          "Only systems you own, or systems you hold written "
          "permission to test" in brief)
    check("brief carries the vendor note",
          "encrypted at rest" in brief)
    check("brief names the six-part deliverable",
          "six parts" in brief and "phase-pairing table" in brief)

    template = flat(read(HERE / "capstone_template.md"))
    check("template carries all six sections",
          all(s in template for s in (
              "Scope statement", "Asset inventory", "Surface map",
              "Risk register", "Requirements", "Phase-pairing")))
    check("template carries the course acceptance form",
          "Secure enough, for now, against" in template)

    ref = flat(read(HERE / "reference_model.md"))
    check("reference model carries the five scores",
          all(s in ref for s in ("16", "15", "12", "10", "6"))
          and "ranked 16, 15, 12, 10, 6" in ref)
    check("reference model names the five owners",
          all(o in ref for o in (
              "product owner", "data steward", "platform lead",
              "ML engineering lead")))
    check("reference model answers the vendor note",
          "The control is real and the conclusion is false" in ref)
    check("reference model records the validator pass",
          "CAPSTONE CHECK PASSED: 5 register rows" in ref)

    rubric = flat(read(HERE / "rubric.md"))
    check("rubric carries the four quarters at 25 percent",
          rubric.count("25 percent") >= 4)
    check("rubric carries the honesty gate",
          "fails this quarter outright" in rubric)

    ex = REPO / "module1" / "exercises" / "capstone1"
    readme = flat(read(ex / "README.md"))
    checklist = flat(read(ex / "submission_checklist.md"))
    check("exercise README carries the legality rule",
          "Only systems you own" in readme)
    check("checklist names the extraction row check",
          "extraction row is present" in checklist)
    check("checklist holds eleven items",
          checklist.count("- [ ]") == 11,
          str(checklist.count("- [ ]")))

    total = 20
    print()
    if FAILURES:
        print(f"VALIDATION FAILED: {len(FAILURES)} of {total} checks")
        return 1
    print(f"ALL {total} CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
