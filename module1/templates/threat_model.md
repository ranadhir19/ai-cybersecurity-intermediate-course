# Threat Model Template — AI and Cybersecurity, Intermediate

Original to this course. Copy this file for each system you model.
Complete every section. A section left blank is a finding, not a
shortcut.

**Lab and legality rule.** This template is for systems you own, or
systems you hold written permission to test and defend. Work only
on provided fictional systems or your own sandboxed systems.
Nothing in this course is instruction for attacking third parties.

## 1. System in one paragraph

Name the system, its owner organisation, what it decides or does,
who uses it, and what a wrong output costs. One paragraph, in plain
language a new engineer could build from.

## 2. Asset table

List the assets in the six classes used in CSI 1.01: data, model
artefacts, prompts and configuration, code and pipeline, serving
and interfaces, and credentials and tool access. For each asset
name its owner and what its loss, theft or corruption would mean.

## 3. Adversary budgets

Name each adversary as a budget, not a stereotype: who they are,
what they want from this system, what access they already hold,
and what effort or money they can plausibly spend.

## 4. Risk register

One row per threat. A threat is a sentence: an adversary does
something to an asset, and the system is worse for it.

| ID | Threat (adversary, action, asset) | Likelihood (1-5) | Impact (1-5) | Score | Mitigation (with mechanism) | Residual risk | Residual owner |
|---|---|---|---|---|---|---|---|

Rules for this table:

- Likelihood and impact are argued in writing under the table,
  never asserted. The score is likelihood multiplied by impact.
- Every mitigation names its mechanism: what it does, where it
  sits, and how it changes the threat's path.
- Every row carries a residual risk statement and a named owner.
  A row without a mitigation, a residual statement or an owner
  cannot be ranked — the ranking script refuses it.

## 5. Phase-pairing table

Walk the system along the five phases. For each phase name the
attacker's likely move on this system, the defensive counterpart,
and the evidence that the counterpart exists — a log, a
configuration, a test. A counterpart you cannot evidence is a
counterpart you have imagined.

| Phase | Attacker's likely move on this system | Defensive counterpart | Evidence |
|---|---|---|---|
| Recon | | Attack-surface management | |
| Scanning | | Detection and hardening | |
| Exploitation | | Patching, segmentation, least privilege | |
| Access | | Monitoring, credential hygiene, incident response | |
| Reporting | (attacker's trail ends) | The defender's report: findings, remediation, retest | |

## 6. Scope and unassessed surfaces

State what this model covers and what it does not. Mark every
surface you could not assess as unassessed, and name the evidence
you would request. Never invent a row to fill a gap.

## 7. Review

Reviewer, date, and the change that would make you re-rank the
register. Ranking changes are argued in the commit message or the
review note, where a reviewer can see them.
