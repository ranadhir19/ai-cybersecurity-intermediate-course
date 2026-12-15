#!/usr/bin/env python3
"""Validate the CSI 1.02 repo artefacts (demo service, probe, exercise).

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module1/demo_system/validate_csi_1_02.py

Checks, from the artefacts themselves (never from their claims):
  1. The demo service starts on a local ephemeral port and the
     probe script runs against it, exit 0, logging at least five
     confessions including both planted ones (the prompt-template
     echo and the unlinked administration route).
  2. The probe script refuses a non-local address (exit 2).
  3. The reference log surface_confessions.md carries both planted
     confessions.
  4. The evidence-log template names all six surfaces and the
     legality rule.
  5. The exercise folder is complete: LoanLens brief with the
     legality rule, the organisation-wide key and the quarterly
     file; a rubric summing to 10 marks; a reference solution
     marking pipeline code, model artefact and serving API
     unassessed.
Exits 0 only when every check passes.
"""

import re
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
SURFACES = ["training data", "pipeline code", "model artefact",
            "serving API", "prompt channel", "tool integrations"]
FAILURES = []
PORT = 8871


def check(label, ok, detail=""):
    print(("PASS" if ok else "FAIL") + ": " + label
          + ((" - " + detail) if detail else ""))
    if not ok:
        FAILURES.append(label)


def main():
    demo = subprocess.Popen(
        [sys.executable, str(HERE / "demo_service.py"), str(PORT)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        up = False
        for _ in range(50):
            try:
                urllib.request.urlopen(
                    "http://127.0.0.1:%d/" % PORT, timeout=1)
                up = True
                break
            except Exception:
                time.sleep(0.1)
        check("demo service starts locally", up)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "log.md"
            proc = subprocess.run(
                [sys.executable, str(HERE / "probe_surfaces.py"),
                 "--base", "http://127.0.0.1:%d" % PORT,
                 "--out", str(out)],
                capture_output=True, text=True)
            check("probe runs against the local demo, exit 0",
                  proc.returncode == 0, proc.stdout.strip())
            log = out.read_text(encoding="utf-8") if out.exists() else ""
            rows = [ln for ln in log.splitlines() if ln.startswith("| ")
                    and "---" not in ln and "Surface |" not in ln]
            check("probe logs at least five confessions",
                  len(rows) >= 5, "%d rows" % len(rows))
            check("probe catches the prompt-template echo",
                  "Prompt template opening" in log)
            check("probe catches the unlinked administration route",
                  "/admin" in log)
        refused = subprocess.run(
            [sys.executable, str(HERE / "probe_surfaces.py"),
             "--base", "http://example.com:80", "--out", "/tmp/x.md"],
            capture_output=True, text=True)
        check("probe refuses a non-local address, exit 2",
              refused.returncode == 2
              and "REFUSED" in refused.stdout)
    finally:
        demo.terminate()
        demo.wait(timeout=5)

    confessions = (HERE / "surface_confessions.md").read_text(
        encoding="utf-8")
    check("reference log carries both planted confessions",
          "Prompt template opening" in confessions
          and "/admin" in confessions)

    template = (REPO / "module1" / "templates"
                / "surface_evidence_log.md").read_text(encoding="utf-8")
    check("evidence-log template names all six surfaces",
          all(s in template for s in SURFACES))
    check("evidence-log template states the legality rule",
          "written permission to test" in template)

    ex = REPO / "module1" / "exercises" / "csi_1_02"
    brief = (ex / "README.md").read_text(encoding="utf-8")
    check("exercise brief states the legality rule",
          "written permission to test"
          in re.sub(r"\s+", " ", brief))
    flat_brief = re.sub(r"\s+", " ", brief)
    check("brief carries the planted surface facts",
          "organisation-wide key" in flat_brief
          and "accepted on arrival" in flat_brief
          and "LoanLens" in flat_brief
          and "Cobalt Credit Union" in flat_brief)
    rubric = (ex / "rubric.md").read_text(encoding="utf-8")
    marks = [int(m) for m in re.findall(r"— (\d+) marks\.\*\*", rubric)]
    check("rubric sums to 10 marks", sum(marks) == 10,
          "marks found: %s" % marks)
    solution = (ex / "reference_solution.md").read_text(encoding="utf-8")
    check("reference solution marks three surfaces unassessed",
          solution.count("Unassessed") >= 3,
          "%d unassessed rows" % solution.count("Unassessed"))
    check("reference solution names the unassessed surfaces",
          all(s in solution for s in
              ["pipeline code", "model artefact", "serving API"]))

    if FAILURES:
        print("VALIDATION FAILED: %d check(s)" % len(FAILURES))
        return 1
    print("VALIDATION PASSED: CSI 1.02 artefacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
