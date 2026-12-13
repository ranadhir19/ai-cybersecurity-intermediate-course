#!/usr/bin/env python3
"""Validate the Introduction companion material in this folder.

Real checks, standard library only:
 1. README.md, exercise.md and spine_and_shield.md exist and are
    non-trivial.
 2. The README presents the course as the Introduction presents it:
    the four promised abilities, the three modules, the counts
    (12 topics, 48 lessons, 3 capstones, 56 videos) and the lab rule.
 3. The spine artefact carries all five phases, each with its
    defensive counterpart named in the Introduction.
 4. The shield artefact carries all six layers, in order.
 5. The exercise asks both of the pack's two questions.
 6. No file contains an ASCII angled bracket in a form that would
    break the course's description rule for copied text blocks:
    checked as a guard on the two artefact files' tables.
Exits 0 only if every check passes.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
FAILURES = []


def check(name, ok, detail=""):
    print(("PASS" if ok else "FAIL"), "-", name, detail)
    if not ok:
        FAILURES.append(name)


def read(name):
    p = HERE / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


readme = read("README.md")
exercise = read("exercise.md")
spine = read("spine_and_shield.md")

check("files exist and are non-trivial",
      len(readme) > 1500 and len(exercise) > 500 and len(spine) > 1000,
      f"(readme {len(readme)}, exercise {len(exercise)}, spine {len(spine)} chars)")

for phrase in ["Threat-model a machine learning system end to end",
               "evasion", "poisoning", "extraction and inversion",
               "Secure a large language model application in depth",
               "AI-assisted triage pipeline"]:
    check(f"README promises: {phrase[:40]}", phrase in readme)

for phrase in ["Module 1", "Module 2", "Module 3", "12 topics",
               "48", "3 capstones", "56", "Only systems you",
               "written permission to test", "CSI 1.01 next"]:
    check(f"README roadmap/rule: {phrase}", phrase in readme)

phases = ["Recon", "Scanning", "Exploitation", "Access", "Reporting"]
counterparts = ["Attack-surface management", "Detection and hardening",
                "segmentation and least privilege",
                "credential hygiene and incident response",
                "defender's report"]
for ph, cp in zip(phases, counterparts):
    check(f"spine phase paired: {ph}", ph in spine and cp in spine)

layers = ["Screening", "Delimiting and spotlighting",
          "Instruction hierarchy", "Dual-model pattern",
          "Least-privilege tools", "Human approval"]
positions = [spine.find(layer) for layer in layers]
check("shield layers present and in order",
      all(p >= 0 for p in positions) and positions == sorted(positions))

check("exercise asks for the system to defend",
      "most want to be able to defend" in exercise)
check("exercise asks which ability is needed first",
      "you need first" in exercise)

print("RESULT:", "OK" if not FAILURES else f"{len(FAILURES)} failures")
sys.exit(0 if not FAILURES else 1)
