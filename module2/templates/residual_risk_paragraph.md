# Residual-risk paragraph — template

Original to AI and Cybersecurity — Intermediate. Use this template
for the defended model from any evasion lab in this course.

The legality rule covers every statement in the paragraph: the
attacks described are the ones run in the sandbox, against a provided
model or a model you own, on a machine you own — only systems you
own, or systems you hold written permission to test.

## The four sentences

**Sentence 1 — the surviving attack, measured.** Name which attack
still works, at which budget, succeeding how often, in the run you
actually performed. A rate without its budget cannot pass.

**Sentence 2 — the defence's known limit.** Name the attacker who
does better against this defence (for example, the attacker who
knows the quantisation grid), and the borderline inputs the defence
cannot help. Attacks not yet run are stated as untested, with no
rate claimed for them.

**Sentence 3 — the monitoring.** Name the signal, the threshold on
it, and the action the threshold triggers. "We will watch for
attacks" names no signal, no threshold and no action, and cannot
pass.

**Sentence 4 — the re-test trigger.** Name the change — new data,
new threshold, new attacker knowledge — after which this paragraph
expires and the contest must be re-run.

## Sign-off

- Author: ____________________
- Model and version: ____________________
- Date of the run the paragraph reports: ____________________
- The word secure is never asserted of the defended model. A
  paragraph that promises a zero abstention cost in production, from
  a synthetic set built to sit far from the boundary, is an overclaim
  and must be rewritten before sign-off. Sign-off is re-earned after
  every re-test trigger fires.
