# Tool-permission table — CSI 3.02 template

Original to AI and Cybersecurity — Intermediate. Complete one
per agent you design or review. Only systems you own, or
systems you hold written permission to test.

## The three agency dials

Set the dials separately, never as one level of autonomy:

1. Functionality — which tools exist for this agent at all.
   A tool that does not exist is the strongest setting.
2. Permissions — what each tool may touch, at what limits,
   enforced inside the tool, not in a prompt.
3. Autonomy — which calls complete alone, which wait for
   human approval, and which are never made.

## The four gate types

Validation (right shape, inside allowed ranges); encoding
(the receiver reads data, not instructions to itself); the
allowlist (a short list written by a person, defaulting to
no); the sandbox (first execution somewhere its worst case
is cheap and observed).

## The per-tool table

| Tool | Scope (enforced inside the tool) | Approval required | Named abuse this row answers |
|---|---|---|---|
| (one row per offered tool) | | | |

Every row names the abuse it answers and considers the
provenance of the trigger: a call whose case rests on
untrusted text waits for approval with that text attached
as evidence.

## Generated code

Review as code (not as the model's explanation of code),
scan with the static, dependency and secrets checks, and
run sandbox-first before generated code touches a real
repository.

## Residual risk

The residual risk you accept, in writing, with its named
owner and the re-test trigger that reopens it. State beside
each gate what it cannot do: validation cannot judge truth,
encoding protects only the renderer it was written for, and
an allowlist cannot price an allowed action done for a
persuaded reason.

Ideas cited: OWASP LLM05 improper output handling and LLM06
excessive agency, from the OWASP Top 10 for LLM Applications
2025 — the risk names and IDs are OWASP's; the table, dials
and wording here are this course's own.
