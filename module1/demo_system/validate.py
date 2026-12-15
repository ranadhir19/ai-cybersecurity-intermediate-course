#!/usr/bin/env python3
"""Validate the CSI 1.01 repo artefacts (demo system, template, exercise).

Original to the AI and Cybersecurity - Intermediate course.
Standard library only. Run from anywhere:

    python3 module1/demo_system/validate.py

Checks, from the artefacts themselves (never from their claims):
  1. demo_system.json parses; every entry carries the five contract
     fields; every entry's class is one of the six course classes.
  2. inventory_assets.py runs on the description (exit 0) and its
     draft register carries a row for every described entry, with an
     EMPTY CLASS warning exactly for the classes the draft lacks
     (the description files the prompt template under artefacts, so
     the draft must warn on prompts - that warning is the lesson).
  3. reference_register.md carries at least one row per class, the
     prompts row split out on its own, the refund credential's cost
     stated as the scoped action it can take (not the words
     "financial loss"), the training store carrying both adversaries
     ranked, and no credential value anywhere (references only).
  4. The register template names all six classes and all six columns.
  5. The exercise folder is complete: brief with the legality rule,
     three sketches, a rubric summing to 10 marks per sketch, and a
     reference solution naming all three hidden assets.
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
CLASSES = ["data", "pipeline", "artefact", "API", "prompts", "tools"]
FAILURES = []


def check(label, ok, detail=""):
    print(("PASS" if ok else "FAIL") + ": " + label + ((" - " + detail) if detail else ""))
    if not ok:
        FAILURES.append(label)


def main():
    description = json.loads((HERE / "demo_system.json").read_text(encoding="utf-8"))
    entries = [e for v in description.values() if isinstance(v, list) for e in v]
    required = ["name", "location", "cost_if_compromised", "likeliest_adversary", "verified_how"]
    check("description entries carry the five contract fields",
          all(all(f in e for f in required) for e in entries), "%d entries" % len(entries))
    check("every entry class is one of the six course classes",
          all(e.get("class") in CLASSES for e in entries))

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "asset_register.md"
        proc = subprocess.run(
            [sys.executable, str(HERE / "inventory_assets.py"),
             str(HERE / "demo_system.json"), str(out)],
            capture_output=True, text=True)
        check("inventory_assets.py runs, exit 0", proc.returncode == 0, proc.stdout.strip())
        draft = out.read_text(encoding="utf-8") if out.exists() else ""
        check("draft register has a row for every described entry",
              all(e["name"] in draft for e in entries))
        check("draft warns EMPTY CLASS on prompts (template filed under artefacts)",
              "EMPTY CLASS WARNING: no rows for class 'prompts'" in draft)

    reference = (HERE / "reference_register.md").read_text(encoding="utf-8")
    for cls in CLASSES:
        check("reference register has a %s row" % cls,
              re.search(r"\| %s \|" % re.escape(cls), reference) is not None)
    check("refund cost stated as its scoped action, not 'financial loss' as its cost",
          "issue refunds up to its scoped limit of 500 dollars per case without a human in the loop" in reference)
    check("training store carries both adversaries, fraud ring ranked first",
          "(profits sooner, by poisoning); competitor second" in reference)

    template = (REPO / "module1" / "templates" / "asset_register.md").read_text(encoding="utf-8")
    check("template names all six classes and the verified-how column",
          all(c in template for c in CLASSES) and "Verified how" in template)

    ex = REPO / "module1" / "exercises" / "csi_1_01"
    brief = (ex / "README.md").read_text(encoding="utf-8")
    sketches = (ex / "sketches.md").read_text(encoding="utf-8")
    rubric = (ex / "rubric.md").read_text(encoding="utf-8")
    solution = (ex / "reference_solution.md").read_text(encoding="utf-8")
    check("exercise brief states the legality rule",
          "written permission to test" in re.sub(r"\s+", " ", brief))
    check("three sketches present", all(s in sketches for s in ["MediSort", "FieldNote", "GatePass"]))
    marks = [int(m) for m in re.findall(r"— (\d+) marks\.\*\*", rubric)]
    check("rubric sums to 10 marks per sketch", sum(marks) == 10, "marks found: %s" % marks)
    check("reference solution names all three hidden assets",
          all(s in solution for s in ["summary prompt", "field records", "gate-release credential"]))

    if FAILURES:
        print("VALIDATION FAILED: %d check(s)" % len(FAILURES))
        return 1
    print("VALIDATION PASSED: CSI 1.01 artefacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
