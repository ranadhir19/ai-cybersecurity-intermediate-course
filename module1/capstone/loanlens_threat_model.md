# LoanLens Threat Model — Reference Model (CSI 1.03)

The filled reference model for LoanLens, the small-business loan
pre-screening system of the fictional Cobalt Credit Union. Built
with `module1/templates/threat_model.md`; ranked by
`module1/capstone/rank_register.py` on `register.json`.

**Lab and legality rule.** LoanLens is a fictional system provided
for this course. The method is for systems you own, or systems you
hold written permission to test and defend.

## 1. System in one paragraph

Brokers upload an applicant's documents through a portal. An
extraction model reads the documents and fills the application
fields. A classifier scores eligibility. A language model drafts
the case summary a loan officer reviews and signs. Two tools act:
a document store, and an external credit-lookup service queried
with an organisation-wide key. Training data arrives quarterly
from a partner bureau, as a file, accepted on arrival.

## 2. Assets and adversaries, in brief

Assets: the applicant documents and extracted record, the bureau
training file, the eligibility model, the prompt channel, the
pipeline code, the document store, and the credit-lookup key.
Adversaries as budgets: the applicant who wants a yes, the broker
whose fee depends on approvals, the competitor who wants the
bureau's data and the model's judgement, and the insider whose
reach is their job.

## 3. Risk register (ranked)

| ID | Threat | L | I | Score | Mitigation (mechanism) | Residual risk | Owner |
|---|---|---|---|---|---|---|---|
| R1 | An applicant hides an instruction in an uploaded document, and the extraction model obeys it | 4 | 4 | 16 | Documents delimited and treated as data; extracted fields validated against visible content; summary labelled machine-drafted from untrusted documents | A subtle instruction can still colour a summary's emphasis | product owner |
| R2 | A quarterly bureau file arrives poisoned, and the classifier learns the wrong lesson for a whole quarter | 3 | 5 | 15 | Provenance recorded before acceptance; validation and screening before training; drift monitoring after release | A screened file can still drift from the population it claims to describe | data steward |
| R3 | The organisation-wide credit-lookup key is used beyond the case it was opened for | 3 | 4 | 12 | Key scoped per case and expiring with the case; limit enforced inside the lookup service; use audited | The key can still be misused inside its own scope until the audit catches it | platform lead |
| R5 | An unreviewed pipeline change alters scoring silently | 2 | 5 | 10 | Reviewed changes; pinned dependencies; pre-release scoring comparison on a fixed case set | A reviewed change can still interact with new data in ways the fixed set does not show | ML engineering lead |
| R4 | A patient querier extracts the eligibility model through the portal, one answer at a time | 2 | 3 | 6 | Labels returned over scores; query monitoring that can hear a campaign's rhythm | A slow, distributed querier can still learn the broad shape of the boundary | product owner |

The ranking argument, in one breath per row: R1 first because
documents are adversary-supplied on every case and a steered
extraction falsifies a signed record; R2 second because it is
rarer but corrupts every decision until found; R3 third because
the shared key is in daily use; R5 fourth because review discipline
makes it unlikely and silence makes it severe; R4 last because the
portal returns labels, not scores, which bounds what patience buys.

## 4. Phase-pairing table (the table of record)

| Phase | Attacker's likely move on LoanLens | Defensive counterpart | Evidence |
|---|---|---|---|
| Recon | Reads the portal and the bureau's public documentation | Attack-surface management | Route inventory (CSI 1.02) |
| Scanning | Probes the portal's routes | Detection and hardening | Probe log from the sandbox pass |
| Exploitation | Submits a steered document to the extraction model | Patching, segmentation, least privilege | Tool-gate configuration |
| Access | Uses the credit-lookup key beyond its case | Monitoring, credential hygiene, incident response | Per-case key register and audit |
| Reporting | — (attacker's trail ends) | The defender's report: findings, remediation, retest | This threat model, reviewed |

## 5. Scope

This model covers the portal, extraction, classifier, summary,
document store and credit lookup as described in the CSI 1.02
brief. Surfaces marked unassessed in CSI 1.02 stay unassessed here;
no row in this register invents evidence for them.
