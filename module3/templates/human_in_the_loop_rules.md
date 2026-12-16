# Human-in-the-Loop Rules Template — CSI 3.04

## Rule traced to measurement
Every rule names the measured figure that justifies it (for example the
auto-close candidates, the summariser slip, or the agent overrides).
A rule that cites no measurement is an opinion, not a rule.

## May close alone
Categories the pipeline may close without a human verdict, stated
narrowly, with the corpus categories actually covered named.

## May only recommend
Categories the pipeline may rank, draft, or propose on, where a human
must decide — disagreements, drafted summaries, and consequential
agent proposals belong here by default.

## May never close
The never-close list: irreversible actions, claims verification has
flagged, and alerts carrying an attempted instruction to the agent.
An empty never-close list fails this template.

## Sampling and suspension condition
The human sampling rate per shift for anything closed alone, and the
condition that suspends auto-close for a category until it is
re-measured. A rule set with no sampling and suspension condition
is incomplete.

## Agent-specific rules
Untrusted inputs, the read-and-propose ceiling on tools, approval
gates on consequential actions, and the audit review cadence.

## Summary verification rule
No summary is signed against its prose; it is signed only against its
evidence panel. This rule applies to agent-written summaries with no
exemption.

## Unassessed
Mark any category, field, or alert class the measurements have not
covered as unassessed rather than silent. Residual risk owned by a
named owner.
