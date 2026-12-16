# CSI 2.01 — Lab results of record

Run 2026-12-13 by the pack author, and re-run by the artefact
validator before every push. Script: `evasion_lab.py` in this folder.
Exit 0.

    Examples: 200
    Clean accuracy (undefended): 200/200
    Adversarial success vs undefended model: 137/200
    Adversarial flips after both defences: 50/200
    Adversarial inputs abstained on: 150/200
    Clean inputs abstained on (cost of Defence B): 0/200
    LAB CHECK PASSED: attack measured, defences measured, cost stated

## How to read these numbers

- The attack budget is a per-feature budget of 0.55. A flip rate
  without its budget means nothing: a larger budget buys a larger
  number.
- The defences are quantisation to a half-unit grid with range
  clamping to the honest sensor range, and abstention below a
  decision margin of 0.9.
- The clean abstention cost of 0 of 200 is a property of this
  synthetic set, whose clean examples sit far from the boundary by
  construction. On real data, with real borderline cases, the cost
  will not be zero. The honest reading is that the cost is
  unmeasured by this set, not that the cost is zero.
- An attacker who knows the grid exists can aim at the grid's own
  boundary instead. That adaptive attack is the subject of CSI 2.04;
  no rate is claimed for it here.
- The defended model is never described as secure in this course.
  Fifty of two hundred adversarial inputs still flip it outright.
