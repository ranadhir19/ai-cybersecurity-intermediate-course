# My RentReady Threat Model — Exercise Copy

A learner copy of the course threat-model template for CSI 1.03.
The template of record is `module1/templates/threat_model.md`;
this copy exists so the exercise folder is self-contained.

**Lab and legality rule.** For systems you own, or systems you
hold written permission to test and defend. RentReady is fictional
and provided for this exercise.

## 1. System in one paragraph

(Your paragraph here.)

## 2. Asset table

| Asset | Class | Owner | If lost, stolen or corrupted |
|---|---|---|---|

Classes: data; model artefacts; prompts and configuration; code
and pipeline; serving and interfaces; credentials and tool access.

## 3. Adversary budgets

| Adversary | Wants | Already holds | Plausible effort |
|---|---|---|---|

## 4. Risk register

| ID | Threat (a sentence) | Likelihood (1-5) | Impact (1-5) | Score | Mitigation (mechanism) | Residual risk | Residual owner |
|---|---|---|---|---|---|---|---|

Write the ranking argument under the table, one breath per row.
The ranking script in `module1/capstone/` ranks a JSON register
in this shape and refuses any row missing a mitigation, a
residual statement or a named owner.

## 5. Phase-pairing table

| Phase | Attacker's likely move on RentReady | Defensive counterpart | Evidence |
|---|---|---|---|
| Recon | | Attack-surface management | |
| Scanning | | Detection and hardening | |
| Exploitation | | Patching, segmentation, least privilege | |
| Access | | Monitoring, credential hygiene, incident response | |
| Reporting | (attacker's trail ends) | The defender's report | |

## 6. Scope and unassessed surfaces

List every surface you could not assess, marked unassessed, with
the evidence you would request for each.
