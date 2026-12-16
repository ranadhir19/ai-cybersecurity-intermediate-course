# Capstone 2 Defence Report — Template

Copy this file, rename the copy for your submission, and fill
every section. Export the two family records and the checklist
to JSON in the shape of `reference_report.json` so the
validator can check structure and honesty fields.

**The legality rule.** Only systems you own, or systems you
hold written permission to test. This template is for the
provided model, SignalSort, in the course sandbox.

## 1. Scope statement (page one, always)

- System attacked and defended:
- Authorised scope (provided model, sandbox):
- What is out of scope:
- Date and author:

## 2. Family record (complete once per family, two families)

- Family (evasion, poisoning, extraction or inversion):
- Clean baseline, measured:
- Undefended attack result, measured, with the attack's cost
  (perturbation budget, query count or poisoned fraction):
- Defence implemented, and how it works:
- Fixed test: the original attack, unchanged, against the
  defended model — every number it produces, including the
  costs the defence itself imposes on clean traffic:
- Pass and fail criteria, registered in writing before the
  adaptive test is run:
- Adaptive test: the attacker knows the defence exists and
  adjusts — what changed, and the measured result. This result
  is the defence's rating:
- Residual risk, in words (never none), and its named owner:

## 3. Honest-evaluation checklist (all five items)

Answer each item for the report as a whole, with the evidence
in the family records above:

1. Adversary specified per family.
2. Defence tested adaptively.
3. Costs stated — the attack's cost and the defence's own cost.
4. Residual risk stated per family, with a named owner.
5. Pass and fail criteria registered before the adaptive test.

## 4. Closing note

One short paragraph: which of your two defences you would
deploy first, on this evidence, and what you would monitor
after deployment.
