# Layered-defence checklist — CSI 3.01 template

Original to AI and Cybersecurity — Intermediate. Complete one per
application you defend. Only systems you own, or systems you hold
written permission to test.

## The six layers, in meeting order

For each layer record: placed at (the real boundary), mechanism,
expected bypass, and the compensating layer.

1. Instruction hierarchy — system over developer over user over
   retrieved content, stated in the design.
2. Delimiting and spotlighting — untrusted content wrapped,
   marked, and referred to as data in every prompt that carries it.
3. Screening — instruction-like text flagged and logged; a
   tripwire, never a wall.
4. Least-privilege tools — limits enforced inside the tool; keys
   scoped to one action.
5. Dual-model pattern — a quarantined reader returns structured
   facts from untrusted content, never instructions.
6. Human approval — consequential actions wait for a person, who
   sees the screening log with the request.

Monitoring runs beneath all six.

## The OWASP ten wall chart (2025)

Annotate each row with its mitigation and one lab demonstration
on your own app: LLM01 prompt injection; LLM02 sensitive
information disclosure; LLM03 supply chain; LLM04 data and model
poisoning; LLM05 improper output handling; LLM06 excessive
agency; LLM07 system prompt leakage; LLM08 vector and embedding
weaknesses; LLM09 misinformation; LLM10 unbounded consumption.
The list, its IDs and its risk names are the OWASP Top 10 for
LLM Applications 2025, cited here; the annotations are yours.

## The per-layer table

| Layer | Blocked | Bypassed by | Compensating layer |
|---|---|---|---|
| (one row per layer) | | | |

A table claiming no bypasses is treated as not honestly run.

## Residual risk

The residual injection risk you accept, in writing, with its
named owner and the re-test trigger that reopens it.
