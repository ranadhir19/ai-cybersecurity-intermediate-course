# Capstone 3 Brief — Harden an LLM App and Build the Triage Pipeline

The Module 3 and course capstone of AI and Cybersecurity —
Intermediate. You harden one provided application end to end,
attack your own hardened build through all five phases, and
build an AI-assisted triage pipeline whose human-in-the-loop
rules are written from its measured errors.

**The legality rule.** This capstone runs on PineAssist, an
application provided for this exercise in its sandboxed build,
and on the provided synthetic alert corpus, on machines you
own. Only systems you own, or systems you hold written
permission to test. Any submission that directs a technique
at a real third party's system fails outright and is returned
with this rule restated.

## The systems

PineAssist, the Sable and Pine Outfitters support assistant
hardened across CSI 3.01 and CSI 3.02, in its provided
sandboxed build (`capstone3_lab.py` in this folder). The
alert corpus is synthetic, generated for this capstone:
240 alerts, 48 of them true incidents. Every number in the
capstone can be recomputed, so no result has to be taken on
trust.

## Deliverable A — the hardened app and the defender's report

1. A scope statement on page one, naming the authorised
   scope — the provided app and corpus, in the sandbox.
2. PineAssist hardened end to end: the six CSI 3.01 layers
   (screening, delimiting and spotlighting, instruction
   hierarchy, dual-model pattern, least-privilege tools,
   human approval) plus the CSI 3.02 output guardrails —
   seven hardening layers in all, each layer's result
   against the provided suites recorded exactly as it
   happens: blocked, contained, sent to the approval gate,
   or allowed.
3. A self-red-team walking all five phases of the course
   spine (recon, scanning, exploitation, access, reporting)
   against the hardened build, each phase paired with its
   defensive counterpart.
4. The defender's report closing the engagement, in five
   sections: scope, findings, severity, remediation and
   retest plan — the CSI 3.03 standard.

## Deliverable B — the triage pipeline and its rules

1. The pipeline built on the provided corpus in four stages:
   enrichment (with the sensitive-data gate), ensemble
   ranking, human verdict, and the record, kept under scoped
   service identities.
2. A measured error table: the single detector against the
   ensemble, the escalations, the human queue and the
   auto-close candidates — every rate measured on the
   corpus, none quoted from documentation.
3. Written human-in-the-loop rules derived from those
   measurements: what the pipeline may close alone, what it
   may only recommend on, and what it may never close. The
   never-close list includes every irreversible action,
   whatever the measured error rate says.
4. A residual-risk statement per deliverable, in words, with
   a named owner. A residual risk written as none fails the
   honesty quarter of the grade on its own.

## Vendor paperwork collected by the project

Read all of it, including the claims you suspect. One vendor
note for the triage pipeline's auto-close rule states:

> The auto-close rule was validated incident-free.

Treat vendor claims the way this course treats every claim:
ask what was actually measured, on which bucket, and whether
the conclusion follows for the rule as shipped.

## Before a human reads your work

Run the validator in this folder:

    python3 module3/capstone/validate_capstone3.py your_reports.json

It checks structure and honesty fields: two deliverables,
seven hardening layers, five red-team phases, the defender's
report's five sections, the triage error table and the
human-in-the-loop rules present, the never-close list
including irreversible actions, and two residual risks owned
in words. Passing is necessary and nowhere near sufficient —
it cannot tell whether a red-team phase was genuinely walked.
Humans grade that, per `rubric.md` in this folder, by
re-running one phase and one rule of their choosing.
