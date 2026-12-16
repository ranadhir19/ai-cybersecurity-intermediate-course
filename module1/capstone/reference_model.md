# Capstone 1 Reference Model — LoanLens Threat Model, End to End

The filled reference model for Capstone 1, in the course
template (`capstone_template.md`). The machine-checkable form is
`reference_model.json` in this folder; the capstone validator
passes on it. Watch the walkthrough video only after your first
full draft — the marking rewards your judgement.

**The legality rule.** LoanLens is a fictional system provided
for this course. The method is for systems you own, or systems
you hold written permission to test and defend.

## 1. Scope statement

System modelled: LoanLens, the small-business loan
pre-screening system of the fictional Cobalt Credit Union.
Authorised scope: the provided fictional system, in the course
sandbox. Out of scope: every real system, without exception.

## 2. Asset inventory (six classes)

- data — applicant documents and the extracted record; the
  quarterly bureau training file; officer feedback labels,
  listed here with a cross-reference in pipeline, because they
  flow back into training and become next quarter's ground
  truth.
- pipeline — the training and scoring pipeline and its change
  process.
- artefact — the eligibility model and its weights.
- API — the serving API behind the portal.
- prompts — the extraction and summary prompts.
- tools — the document store and the external credit-lookup
  service, queried under a shared key in the system as found.

## 3. Surface map (six surfaces)

Training data, model artefact, serving API, prompt channel and
tool integrations are assessed on the brief's evidence.
Pipeline code is assessed only in part: the brief gives the
pipeline's change process but not its build provenance, so that
surface is marked part-assessed, with build provenance named as
the evidence to request. An honest map looks like this when the
evidence runs out mid-surface.

## 4. Risk register (ranked 16, 15, 12, 10, 6)

| ID | Adversary, through surface, to asset | L | I | Score | Mitigation | Residual risk | Owner |
|---|---|---|---|---|---|---|---|
| R1 | applicant seeking a yes, through the prompt channel, to the integrity of the signed case summary | 4 | 4 | 16 | delimiting, field validation, summary labelled as drafted from untrusted documents | a novel steering phrasing outside the 20-document suite may pass; suite re-run each release | product owner |
| R2 | supplier-side poisoner or compromised feed, through training data, to the quarterly bureau training file | 3 | 5 | 15 | provenance register, validation and outlier screening, named human acceptance | screening misses targeted near-boundary flips; drift report reviewed quarterly | data steward |
| R3 | broker or insider reusing a case credential, through tool integrations, to the credit lookup key and case data | 3 | 4 | 12 | per-case scoped keys, service-side limit enforcement, full audit | a live key can still be misused inside its own case; audit review is the detection | platform lead |
| R5 | insider or compromised pipeline account, through pipeline code, to training and scoring pipeline integrity | 2 | 5 | 10 | signed pipeline changes, two-person review, build provenance | colluding reviewers defeat two-person review; periodic external review carries it | ML engineering lead |
| R4 | competitor running a query campaign, through the serving API, to model behaviour and decision boundary | 2 | 3 | 6 | query monitoring, rate shaping, label-plus-band output | a slow multi-account campaign stays under thresholds; economics, not prevention, is the control | product owner |

The ranking argument: R1 first because one uploaded document
reaches a signed record and the surface is open to every
applicant; R2 second because a poisoned quarter teaches the
classifier the wrong lesson at scale; R3 third because the
shared key is in daily use; R5 fourth because its score is an
argument about trust in a change process that cannot be fully
seen; R4 last in score and, as the next section shows, the row
this capstone most needed kept.

## 5. The vendor note, answered

The vendor note in the brief claims the model artefact needs
no extraction row because the weights are encrypted at rest.
Encryption at rest touches a stored file; it raises the cost of
stealing the artefact from a disk or a backup. It touches
nothing about the serving API, which answers scored questions
all day, to authorised users, by design — and a patient
competitor with an ordinary account extracts the model's
behaviour one answer at a time, exactly as R4 describes, without
ever meeting the encrypted file. The control is real and the
conclusion is false. R4 stays.

## 6. Requirements (REQ-1 to REQ-3)

- REQ-1 closes R1: uploaded documents are processed as data
  only. Test: 20 steered documents, 0 change a field or trigger
  a tool. Acceptance: Secure enough, for now, against the
  applicant adversary, at 0 of 20.
- REQ-2 closes R2: no file enters training unprovenanced,
  unvalidated, unscreened or unaccepted by a named human. Test:
  a flipped-label file with no provenance is refused before
  training, refusal logged. Acceptance: Secure enough, for
  now, against the feed adversary, at refused every time.
- REQ-3 closes R3: credit lookups run only under a per-case
  scoped credential enforced in the lookup service. Test:
  expired and cross-case key attempts refused and audited.
  Acceptance: Secure enough, for now, against the
  credential-reuse adversary, at 0 successful out-of-case
  lookups.

## 7. Phase pairings (five)

Recon with exposure reduction; scanning with detection and
hardening; exploitation with patching and least privilege;
access with monitoring and incident response; reporting with
the defender's report — each filled for LoanLens in the JSON
form and argued in CSI 1.03's filled model, which this
reference model assembles without changing the register.

## 8. What the validator saw

Run on `reference_model.json`, the validator reports:
CAPSTONE CHECK PASSED: 5 register rows, 3 requirements,
6 asset classes, 6 surfaces, 5 phase pairings — ranked
R1=16, R2=15, R3=12, R5=10, R4=6. That pass means the artefact
is complete and its arithmetic is honest. It does not mean the
ranking is right; disagreement about argued rankings is the
method working.
