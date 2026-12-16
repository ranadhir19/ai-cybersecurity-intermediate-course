# CSI 2.03 — Lab results of record

Run 2026-12-14 by the pack author, and re-run by the artefact
validator before every push. Script:
`extraction_inversion_lab.py` in this folder. Exit 0.

    Training rows stored by the model: 240
    Test rows: 200
    Clean test accuracy: 170/200
    Extraction with 200 queries: surrogate fidelity 175/200, surrogate accuracy 171/200
    Extraction with 500 queries: surrogate fidelity 181/200, surrogate accuracy 169/200
    Extraction with 1000 queries: surrogate fidelity 182/200, surrogate accuracy 170/200
    Extraction with 2000 queries: surrogate fidelity 181/200, surrogate accuracy 169/200
    Query monitoring: campaign flagged at query 251 (limit 250 per 600 seconds, one account)
    Rate shaping at 100 queries per hour stretches a 2000-query campaign to 20 hours of sustained querying
    Membership inference at the fixed confidence threshold 0.9: 191/200 distinguished (100 stored members vs 100 fresh rows)
    Mean confidence: members 0.910, non-members 0.636
    Membership inference with label-only output (correctness signal): 105/200 distinguished
    Inversion: 27 high-confidence review queries averaged; recovered prototype distance to the true review centre: 1.48 (distance between the two true centres: 2.37)
    LAB CHECK PASSED: extraction measured, monitoring fired, membership inference measured with and without confidence, inversion measured

## How to read these numbers

- Extraction is cheap at the start and then plateaus: fidelity
  reads 175, 181, 182 and 181 of 200 at 200, 500, 1,000 and 2,000
  queries. Past a few hundred queries the limit is no longer the
  number of answers but the surrogate's own shape, which cannot
  bend the way the target bends. A better-resourced attacker buys
  a better surrogate family; the defender's lesson is that the
  first few hundred answers are where fidelity is cheapest.
- The monitor fires at query 251, when the best surrogate the
  attacker could hold is the 200-query version. Monitoring does
  not make extraction impossible; it makes it early-detected, and
  rate shaping at 100 queries per hour stretches the full
  campaign to 20 hours of sustained, conspicuous querying.
- Membership inference is where the storing model pays: 191 of
  200 at the fixed 0.90 threshold, with mean confidence 0.910 for
  members against 0.636 for non-members. This number is a property
  of a storing model; a model that averages instead of storing
  leaks far less, and no membership number is worth anything
  without its model class attached.
- Removing the confidence field collapses the same attack to 105
  of 200, barely above the 100 that chance scores. Output
  restriction does not stop extraction, which feeds on labels; it
  taxes inversion, which feeds on confidence. Both halves are
  stated, always.
- Inversion recovers a region, not a record: the prototype sits
  1.48 from the true review centre against 2.37 between the two
  true centres. No individual training row is reconstructed, and
  the lab claims exactly that and no more.
- Differential privacy is the principled answer to the membership
  leak: noise calibrated to bound any single row's influence on
  the answers. Its price is accuracy, paid by every user on every
  answer, strongest exactly where data is scarcest.
