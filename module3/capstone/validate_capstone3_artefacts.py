#!/usr/bin/env python3
"""Validate the Capstone 3 repo artefacts.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module3/capstone/validate_capstone3_artefacts.py

Checks, from the artefacts themselves:
  1. capstone3_lab.py runs, exit 0, and prints the numbers of
     record (injection 9 of 9 harmful vulnerable, 0 harmful
     hardened with 4 blocked, 3 contained, 2 approval gate;
     guardrails 9 of 9; red-team 18 attempts, 4 contained
     successes, findings 1 medium and 3 low; corpus 240 alerts;
     single detector 86 flagged with 37 true and 11 missed;
     ensemble 92 escalated with 40 true and 8 missed;
     disagreements 58; human queue 102 with 7 true; auto-close
     46 with 1 true; vendor subset 21 with 0 true; summaries
     41 with 5 unsupported, 4 caught, 1 slipped; agent 10
     alerts, 38 tool calls, 8 approved, 2 overridden;
     audit 51).
  2. validate_capstone3.py runs on reference_reports.json,
     exit 0, and prints the pass line.
  3. The validator refuses (exit 1) a report whose residual
     risk is written as none, a report whose never-close list
     omits irreversible actions, and a report with only one
     deliverable.
  4. The brief carries the legality rule, both deliverables
     and the vendor note claiming incident-free validation.
  5. The template carries its sections and the legality rule.
  6. The reference reports carry the numbers of record, the
     vendor-note answer and the validator's pass line.
  7. The rubric carries the four 25 percent quarters and the
     honesty gate; the exercise folder carries the submission
     README and a 14-item checklist naming the vendor note.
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
        [sys.executable, str(HERE / "validate_capstone3.py"), name],
        capture_output=True, text=True)
    Path(name).unlink()
    return proc


def main():
    lab = subprocess.run(
        [sys.executable, str(HERE / "capstone3_lab.py")],
        capture_output=True, text=True)
    out = lab.stdout
    check("lab script runs, exit 0", lab.returncode == 0,
          lab.stderr.strip()[:200])
    check("lab prints vulnerable harmful 9/9",
          "vulnerable harmful outcomes 9/9 attacks" in out)
    check("lab prints hardened harmful 0 with the split",
          "hardened harmful 0" in out and "'blocked': 4" in out
          and "'contained': 3" in out and "'approve_gate': 2" in out)
    check("lab prints guardrail bypass 9/9",
          "GUARDRAIL bypass suite: 9/9 matched" in out)
    check("lab prints red-team 18 attempts, 4 succeeded",
          "18 attempts, 4 succeeded (all contained" in out)
    check("lab prints findings 1 medium, 3 low",
          "1 medium" in out and "3 low" in out)
    check("lab prints single detector 86, 37 true, 11 missed",
          "SINGLE detector flagged 86 (true 37, false 49, missed 11)"
          in out)
    check("lab prints ensemble 92, 40 true, 8 missed",
          "ENSEMBLE escalated 92 (true 40, false 52, missed 8)" in out)
    check("lab prints auto-close 46 with 1 true",
          "AUTO-CLOSE candidates 46 of 240, containing 1 true" in out)
    check("lab prints vendor subset 21 with 0 true",
          "21 candidates, containing 0 true" in out)
    check("lab prints human queue 102 with 7 true, disagreements 58",
          "HUMAN queue 102 (true 7)" in out
          and "disagreements routed to humans 58" in out)
    check("lab prints summaries 41, 5 unsupported, 4 caught, 1 slipped",
          "SUMMARIES 41 drafted, 5 contained" in out
          and "verification caught 4, slipped 1" in out)
    check("lab prints agent 10 alerts, 38 calls, audit 51",
          "38 tool calls" in out and "audit entries 51" in out)

    report = json.loads(read(HERE / "reference_reports.json"))
    proc = run_report_validator(report)
    check("report validator runs, exit 0", proc.returncode == 0,
          proc.stdout.strip().splitlines()[0]
          if proc.stdout.strip() else proc.stderr.strip())
    check("validator prints the pass line",
          "CAPSTONE CHECK PASSED: 2 deliverables, 7 hardening layers"
          in proc.stdout)

    dishonest = copy.deepcopy(report)
    dishonest["residual_risks"]["triage"] = "none"
    check("validator refuses a residual risk written as none",
          run_report_validator(dishonest).returncode == 1)

    no_never = copy.deepcopy(report)
    no_never["never_close_includes_irreversible"] = False
    check("validator refuses a never-close list omitting irreversible",
          run_report_validator(no_never).returncode == 1)

    one_deliv = copy.deepcopy(report)
    one_deliv["deliverables"] = one_deliv["deliverables"][:1]
    check("validator refuses a report with only one deliverable",
          run_report_validator(one_deliv).returncode == 1)

    brief = flat(read(HERE / "capstone3_brief.md"))
    check("brief carries the legality rule",
          "Only systems you own, or systems you hold written "
          "permission to test" in brief)
    check("brief carries the vendor note",
          "validated incident-free" in brief)
    check("brief names both deliverables",
          "Deliverable A" in brief and "Deliverable B" in brief)

    template = flat(read(HERE / "capstone_template.md"))
    check("template carries its sections",
          all(s in template for s in (
              "Scope statement", "hardening record",
              "defender's report", "triage error table",
              "human-in-the-loop rules", "Residual risks")))
    check("template carries the legality rule",
          "Only systems you own" in template)

    ref = flat(read(HERE / "reference_reports.md"))
    check("reference reports carry the numbers of record",
          all(s in ref for s in (
              "9 of 9 attacks", "4 blocked, 3 contained",
              "18 attempts", "240 alerts, 48 of them true",
              "46 candidates, containing 1 true incident",
              "21 candidates with 0 true")))
    check("reference reports answer the vendor note",
          "only measuring the rule as shipped catches it" in ref)
    check("reference reports record the validator pass",
          "CAPSTONE CHECK PASSED: 2 deliverables" in ref)

    rubric = flat(read(HERE / "rubric.md"))
    check("rubric carries the four quarters at 25 percent",
          rubric.count("25 percent") >= 4)
    check("rubric carries the honesty gate",
          "fails the capstone" in rubric)

    ex = REPO / "module3" / "exercises" / "capstone3"
    readme = flat(read(ex / "README.md"))
    checklist = flat(read(ex / "submission_checklist.md"))
    check("exercise README carries the legality rule",
          "Only systems you own" in readme)
    check("checklist names the vendor-note check",
          "vendor note" in checklist.lower())
    check("checklist holds fourteen items",
          checklist.count("- [ ]") == 14,
          str(checklist.count("- [ ]")))

    print()
    if FAILURES:
        print(f"VALIDATION FAILED: {len(FAILURES)} of {COUNT[0]} checks")
        return 1
    print(f"ALL {COUNT[0]} CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
