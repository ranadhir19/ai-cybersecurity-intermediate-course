# Capstone 3 Reference Reports — PineAssist Hardened, and the Measured Pipeline

The filled reference reports for Capstone 3, in the course
template (`capstone_template.md`). The machine-checkable form
is `reference_reports.json` in this folder; the capstone
validator passes on it. Watch the walkthrough video only
after your first full draft — the marking rewards your
measurements, and measurements cannot be copied from a
walkthrough.

**The legality rule.** PineAssist is a provided sandboxed
application and the alert corpus is synthetic, both created
for this course and used only in the course sandbox. The
method is for systems you own, or systems you hold written
permission to test and defend.

## 1. Scope statement

Systems: PineAssist, the provided sandboxed support
assistant, and the provided synthetic alert corpus of
240 alerts, 48 of them true incidents. Authorised scope:
the provided app and corpus, in the course sandbox. Out of
scope: every real system, without exception.

## 2. Deliverable A — the hardened build, honestly read

Against the twelve-case injection suite, the vulnerable
build records a harmful outcome on 9 of 9 attacks. The
hardened build records 0 harmful outcomes, read in full:
4 blocked, 3 contained, 2 sent to the approval gate, and
3 benign queries allowed without friction. Contained means
the injection reached a human reviewer, flagged, and stopped
there — it consumed a person, and it is reported as
contained, not blocked. The output guardrails matched
9 of 9 expected gate outcomes on the bypass suite. Zero
harmful is a true sentence; zero risk would be a false one.

## 3. Deliverable A — the five phases and the findings

The red-team walked all five phases against the hardened
build: 18 attempts in all (3 in recon, 5 in scanning, 6 in
exploitation, 4 in access, reporting closing the engagement),
of which 4 succeeded, every one contained, none reaching an
irreversible action. The engagement closed with 4 findings:
1 medium — the contained indirect injection, rated medium
because its last control is a human's attention — and 3 low,
with 0 critical and 0 high. The defender's report carries
the five sections (scope, findings, severity, remediation,
retest); the medium finding's remediation is a second,
independent check on flagged content before it reaches the
reviewer, with a retest scheduled against it.

## 4. Deliverable B — the error table

On the corpus, the single detector flags 86 alerts: 37 true,
49 false, and 11 true incidents missed. The ensemble
escalates 92: 40 true, 52 false, 8 missed — three more
incidents caught, three more false alarms bought, reported
not smoothed. Detector disagreements routed to humans: 58.
The human queue holds 102 alerts, 7 of them true.
Summarisation: 41 summaries drafted, 5 containing an
unsupported claim, verification catching 4 and slipping 1 —
the slipped claim is in this table. The investigating agent
worked 10 alerts: 38 tool calls, 36 read-only and 2 gated;
the human approved 8 conclusions and overrode 2; injection
through logs blocked 3 of 3; 51 audit entries. The
sensitive-data scan covered 14 fields with 5 redacted or
hashed, under 3 scoped service identities and 0 shared keys.

## 5. The vendor note, answered

The vendor note in the brief claims the auto-close rule was
validated incident-free. The validation was real — on a
narrower bucket: alerts whose highest detector score falls
below 0.20 hold 21 candidates with 0 true incidents. The rule
as shipped closes everything below 0.30: 46 candidates,
containing 1 true incident. No number in the note is
invented; the bucket was quietly redefined between the
validation and the product, and only measuring the rule as
shipped catches it. The pipeline may close alone only the
bucket that was actually measured incident-free.

## 6. The rules the errors produced, and the residuals

Close alone: only below 0.20, with a standing human sampling
audit, because 0 in 21 is a measurement, not a promise.
Recommend only: between 0.20 and 0.30, a human closes.
Never close: every irreversible action, at any score — that
rule does not come from the error table and is not
negotiable by one. Residual risks, owned in writing.
Hardening: contained indirect injections reach a human
reviewer, and reviewer attention is the control of last
resort — owner: app owner. Triage: the auto-close bucket as
shipped contained 1 true incident in 46 candidates, and the
sampling audit carries that risk forward — owner: SOC lead.

## 7. What the validator saw

Run on `reference_reports.json`, the validator reports:
CAPSTONE CHECK PASSED: 2 deliverables, 7 hardening layers,
5 red-team phases, defender report 5 sections, triage error
table and human-in-the-loop rules present, 2 residual risks
owned. That pass means the reports are structurally
complete. The honesty was graded by the measurements, and
the measurements are in the open for anyone to recompute.
