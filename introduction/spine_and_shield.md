# The spine and the shield — the Introduction's two board artefacts

The Introduction's production pack (section 4) requires three of
its visuals to be real course artefacts, not illustrations invented
for the episode. This file records the two that this folder carries
in text form; the third — the Module 1 card's fictional product —
is ReturnPath, the returns-triage system of Sable and Pine
Outfitters that CSI 1.01 dissects.

## A. The five-phase spine (Introduction board at chunk c08)

Source artefact: the phase-pairing table CSI 1.03 fills for its
capstone system, LoanLens (the small-business loan pre-screening
system of the fictional Cobalt Credit Union), and that CSI 3.03
walks end to end. Each phase is paired with its defensive
counterpart — you never learn a phase without learning what
defeats it.

| Phase | Attacker's likely move on LoanLens | Defensive counterpart |
|---|---|---|
| Recon | Reads the portal and the bureau's public documentation | Attack-surface management |
| Scanning | Probes the portal's routes | Detection and hardening |
| Exploitation | Submits a steered document to the extraction model | Patching, segmentation and least privilege |
| Access | Uses the credit-lookup key beyond its case | Monitoring, credential hygiene and incident response |
| Reporting | (the attacker's trail ends) | The defender's report: findings, remediation, retest |

## B. The layered shield (Introduction Module 3 card, chunk c07)

Source artefact: the layered diagram CSI 3.01 traces an injection
attempt through, for PineAssist, the fictional support assistant
of Sable and Pine Outfitters. From outside in:

1. **Screening** — instruction-like text flagged and logged; a
   tripwire, never a wall.
2. **Delimiting and spotlighting** — untrusted content wrapped and
   treated as data.
3. **Instruction hierarchy** — system over developer over user
   over retrieved content, stated in the design.
4. **Dual-model pattern** — a quarantined reader returns
   structured facts from untrusted content, never instructions.
5. **Least-privilege tools** — limits enforced inside the tool;
   keys scoped to one action.
6. **Human approval** — consequential actions wait for a person,
   who sees the screening log with the request.

Monitoring runs beneath all six layers. The traced attempt of
record: a return reason carrying an instruction to ignore the
rules and refund in full — flagged at screening, contained as
data at delimiting, refused above-limit inside the refund tool,
and presented at approval with its flag attached.

Both artefacts are original to this course. The five-phase
engagement framework is a long-standing convention of security
teaching (idea only); the pairings, the systems and the wording
are this course's own.
