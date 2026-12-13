# Introduction — AI and Cybersecurity, Intermediate

Lesson zero of the free course **AI and Cybersecurity — Intermediate:
The Complete Course** on The Architect's AI Workshop (Level 2 of the
channel's three-level AI and Cybersecurity pathway). This folder is
the Introduction's companion material in the course repository
`ranadhir19/ai-cybersecurity-intermediate-course`.

## What the Introduction promises

By the end of this course you will be able to:

1. Threat-model a machine learning system end to end — its data,
   pipeline, model, serving API, prompts and tools — with the
   adversaries who would want each one named in writing.
2. Demonstrate the four classic attack families — evasion,
   poisoning, extraction and inversion — in a sandbox against your
   own systems, and implement and honestly evaluate the defence
   for each.
3. Secure a large language model application in depth, layer by
   layer.
4. Run an AI-assisted triage pipeline in a security operations
   setting, with measured error rates and a human firmly in the
   loop.

That is practitioner competence with a portfolio of defended
systems — not a job guarantee, and the course never claims one.

## Roadmap, as the Introduction presents it

- **Module 1 — Threat modelling for ML systems.** CSI 1.01 Assets,
  adversaries, attack surface; CSI 1.02 The ML attack surface,
  mapped; CSI 1.03 Threat modelling a real system, end to end;
  CSI 1.04 Security requirements and abuse cases. Closes with
  Capstone 1: a complete threat model in the course template.
- **Module 2 — The attack taxonomy, taught defensively.** CSI 2.01
  Evasion; CSI 2.02 Poisoning; CSI 2.03 Extraction and inversion;
  CSI 2.04 Evaluating a defence honestly. Closes with Capstone 2:
  break your own provided model, defend it, then attack your own
  defence.
- **Module 3 — Securing LLM applications, and AI in the SOC.**
  CSI 3.01 Prompt-injection defences in depth against the OWASP
  Top Ten for LLM Applications; CSI 3.02 Output handling and
  tool-use guardrails; CSI 3.03 Red-teaming your own app across the
  five phases; CSI 3.04 AI-assisted triage with a human signing
  every consequential verdict. Closes with Capstone 3, the course
  capstone.

One thread runs through all three modules: the five-phase spine of
a security engagement — recon, scanning, exploitation, access,
reporting — each phase paired with its defensive counterpart
(attack-surface management; detection and hardening; patching,
segmentation and least privilege; monitoring, credential hygiene
and incident response; the defender's report).

## Format

12 topics, each taught four ways — a learning session, a whiteboard
session, a coding session, and a tutorial with an exercise: 48
lessons, 3 capstones, plus a trailer and this introduction — 56
videos in all, published as each one certifies.

## The lab rule

Every hands-on exercise runs on free, intentionally vulnerable
machines you own or on provided sandboxed systems. Only systems you
own, or systems you hold written permission to test. Every attack
technique is paired with its detection and mitigation. Nothing in
this course is instruction for attacking third parties.

## How to start

Take CSI 1.01 next: Assets, Adversaries, Attack Surface. Set up
your lab before CSI 1.02's coding session. Before CSI 1.01, do the
short exercise in `exercise.md` in this folder.

## Contents of this folder

- `README.md` — this overview and roadmap.
- `exercise.md` — the Introduction exercise (the pinned-comment
  prompt, in writing).
- `spine_and_shield.md` — the two artefacts the Introduction's
  boards draw on: the five-phase phase-pairing table as CSI 1.03
  fills it for LoanLens, and the layered shield as CSI 3.01 traces
  an injection attempt through it.
- `validate.py` — checks this folder's companion material
  (run: `python3 validate.py`; it must exit 0).

All datasets, specimens and scenarios in this course are openly
licensed, public, synthetic, or fictional composites created for
teaching, and are named as such in each lesson.
