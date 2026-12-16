# Evaluation demand — frame

Original to AI and Cybersecurity — Intermediate. Use this frame
to write the evaluation you would demand before believing any
defence claim: one section per gate of the honest-evaluation
gauntlet, in this order, every time.

The legality rule covers every demand below: the claim assessed
concerns a system the team owns, or a system the team holds
written permission to test. Every attack technique referenced is
paired with its detection and mitigation.

## Section 1 — The adversary, specified

Name the adversary as testable conditions, not adjectives:
knowledge of the defence (design, thresholds, training data),
budget in queries, perturbation or planted rows, goal, and the
access assumed. A section that says a skilled attacker earns
nothing. The standard is conditions a stranger could set up and
run.

## Section 2 — Adaptivity, required

The attacks must be redesigned against the defence as shipped,
by testers independent of its designers. The evaluation team
receives the defence's full design and thresholds before
testing; attacks are regenerated against the defended system,
not replayed from the undefended one; at least one attack family
absent from the vendor's own test set is included, chosen by the
evaluators; budgets match the adversary of section 1, no
smaller; and every attack's success is reported against the
defended and undefended system side by side.

## Section 3 — Pass and fail criteria, pre-registered

Exact metrics, denominators, datasets and thresholds, written
and dated before the run. A criterion edited after results exist
voids the evaluation. Negotiating a threshold before the
denominator, the attack and the adversary exist is negotiating
the price of a house described only by its colour.

## Section 4 — The residual, published

Whatever survives, characterised, with the cost it imposed on
the attacker, signed by the vendor as a standing statement
rather than a private letter. A claim that cannot say which
gate it stopped at has not been evaluated. It has been
advertised.

## Sign-off

- Claim and claimant: ____________________
- Evaluator: ____________________
- Date the criteria were registered: ____________________
- The claimant accepts the published residual in writing, or
  the claim is reported at the gate where it stopped. Sign-off
  is re-earned whenever the defence, the adversary or the
  criteria change.
