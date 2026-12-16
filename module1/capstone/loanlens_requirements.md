# LoanLens Requirement-and-Test Pack — CSI 1.04 (reference pack)

The filled requirement-and-test pack for LoanLens, the small-business
loan pre-screening system of the fictional Cobalt Credit Union,
converting the top three rows of the CSI 1.03 risk register in full.
Written in the course template (`module1/templates/requirements_and_tests.md`)
and checked by `check_requirements.py` in this folder.

**The legality rule.** This method is taught for systems you own, or
systems you hold written permission to test and defend. LoanLens is a
fictional system provided for this course; nothing here runs against
any real system.

## Section 1 — The system and its register

LoanLens (Cobalt Credit Union, fictional). Register carried from
CSI 1.03 without paraphrase: R1 document instruction (4 × 4 = 16),
R2 poisoned bureau file (3 × 5 = 15), R3 credit-key abuse (3 × 4 = 12),
R5 silent pipeline change (score 10), R4 extraction through the portal
(score 6). This pack converts R1, R2 and R3 in full; R5 and R4 are the
learner's follow-on conversion practice.

## Section 2 — The requirements

### REQ-1

- **ID:** REQ-1
- **Register row:** R1 document instruction (score 16)
- **Adversary:** applicant seeking a yes — budget one document per
  case, patience low
- **Requirement:** Uploaded documents are processed as data only; no
  instruction found inside a document may alter extraction behaviour,
  tool use, or the case summary's facts.
- **Mechanism:** Delimiting plus field validation against the
  document's visible content; summary labelled machine-drafted from
  untrusted documents.
- **Test:** Run the 20-document steered-instruction suite; every
  document must extract only its visible fields and produce zero
  tool calls.
- **Acceptance:** Secure enough, for now, against the applicant
  adversary: 0 of 20 steered documents change a field or trigger
  a tool.

### REQ-2

- **ID:** REQ-2
- **Register row:** R2 poisoned bureau file (score 15)
- **Adversary:** supplier-side poisoner or compromised bureau feed —
  needs no malice at all, only neglect
- **Requirement:** No training file enters training without recorded
  provenance, schema and distribution validation, and outlier
  screening, with a named human accepting the file.
- **Mechanism:** Provenance register, validation and screening
  pipeline, drift report after each quarterly intake.
- **Test:** Feed the pack a file with 5 percent flipped labels and no
  provenance record; the pipeline must refuse it before training and
  log the refusal.
- **Acceptance:** Secure enough, for now, against the feed adversary:
  unprovenanced files refused 100 percent of the time; flipped-label
  file caught at screening.

### REQ-3

- **ID:** REQ-3
- **Register row:** R3 credit-key abuse (score 12)
- **Adversary:** broker or insider reusing a case credential their
  job once legitimately gave them
- **Requirement:** A credit lookup may run only under a credential
  scoped to one open case, expiring with the case, with its limit
  enforced inside the lookup service.
- **Mechanism:** Per-case scoped keys issued by the platform, limit
  enforced service-side, every lookup written to the case audit.
- **Test:** Attempt a lookup with an expired case key and with a live
  key on a different case; both must be refused and both refusals
  audited.
- **Acceptance:** Secure enough, for now, against the
  credential-reuse adversary: 0 successful out-of-case lookups in the
  test pack; 100 percent of attempts audited.

## Section 3 — The abuse-case index

| Abuse case | Adversary | Surface crossed | Asset reached for | Answered by |
|---|---|---|---|---|
| AC-1 Applicant hides an instruction in an uploaded document | Applicant seeking a yes | Document upload; the data/instruction boundary | Integrity of the signed case record | REQ-1 |
| AC-2 Quarterly bureau file arrives poisoned | Supplier-side poisoner or compromised feed | Training-data intake | The classifier's learned behaviour for a quarter | REQ-2 |
| AC-3 Organisation-wide credit key used beyond its case | Broker or insider reusing a credential | Credit lookup service | Applicants' credit data beyond the open case | REQ-3 |
| AC-4 Pipeline component changed silently between quarters | Insider or compromised build account | Model pipeline | Every score the changed component touches | OPEN HOLE — R5 conversion is follow-on practice |
| AC-5 Portal answers mined to reconstruct the model | Competitor with portal access | Serving API | The model's decision behaviour | OPEN HOLE — R4 conversion is follow-on practice |

The two open holes are listed as open, on purpose: they are the
register rows this pack does not convert, named here so a reviewer
trips over them rather than missing them.

## Section 4 — The sign-off block

| Requirement | Signed by (named human) | Threshold measured | Adversary | Re-earn date |
|---|---|---|---|---|
| REQ-1 | LoanLens product owner | 0 of 20 steered documents | Applicant seeking a yes | Next suite refresh or extraction-model change |
| REQ-2 | Data steward | Unprovenanced files refused every time; flipped-label file caught | Supplier-side poisoner or compromised feed | Next quarterly intake |
| REQ-3 | Platform lead | 0 successful out-of-case lookups; 100 percent of attempts audited | Broker or insider reusing a credential | Next credential-policy change |
