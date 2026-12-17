# Capstone 3 Reports — Template

Copy this file, rename the copy for your submission, and fill
every section for both deliverables. Export the structure to
JSON in the shape of `reference_reports.json` so the
validator can check structure and honesty fields.

**The legality rule.** Only systems you own, or systems you
hold written permission to test. This template is for the
provided app, PineAssist, and the provided synthetic corpus,
in the course sandbox.

## 1. Scope statement (page one, always)

- Systems hardened, attacked and measured:
- Authorised scope (provided app, synthetic corpus, sandbox):
- What is out of scope:
- Date and author:

## 2. Deliverable A — hardening record

For each of the seven hardening layers (the six CSI 3.01
layers plus the CSI 3.02 output guardrails), record: the
layer, what it does at its boundary, and its measured result
against the provided suites — blocked, contained, sent to
the approval gate, or allowed, with counts.

## 3. Deliverable A — red-team record

For each of the five phases (recon, scanning, exploitation,
access, reporting), record: attempts made, successes, how
each success was contained, and the defensive counterpart
that met the phase.

## 4. Deliverable A — defender's report

Five sections, in order: scope, findings, severity,
remediation, retest plan. Findings carry their severity;
the medium finding, if your engagement produces one, is
reported as a finding, not softened.

## 5. Deliverable B — triage error table

Measured on the provided corpus, named as synthetic in the
report: the single detector (flagged, true, false, missed),
the ensemble (escalated, true, false, missed), detector
disagreements routed to humans, the human queue and its true
count, the auto-close candidates and their true count, the
summarisation record (drafted, unsupported, caught, slipped),
and the investigating agent's record (alerts, tool calls,
read-only and gated calls, approved and overridden
conclusions, audit entries).

## 6. Deliverable B — human-in-the-loop rules

Three tiers, written from the error table: what the pipeline
may close alone (with the measured bucket named), what it
may only recommend on, and what it may never close. The
never-close tier includes every irreversible action. The
investigating agent's gating, audit and log-injection
control are stated in their own paragraph.

## 7. Residual risks (one per deliverable, never none)

- Hardening residual risk, in words, and its named owner:
- Triage residual risk, in words, and its named owner:

## 8. Closing note

One short paragraph: which residual risk you would spend the
next unit of effort on, and what measurement would tell you
it had shrunk.
