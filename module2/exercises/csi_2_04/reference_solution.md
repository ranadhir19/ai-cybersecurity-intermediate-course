# CSI 2.04 exercise — Reference solution

Original to AI and Cybersecurity — Intermediate. One demand at
the standard, for the fictional claim in the exercise brief.

## Section 1 — The adversary, specified

Knowledge: the defence's full design, thresholds and feature
set, as shipped. Budget: 2,000 queries per campaign and a
per-feature perturbation budget of 0.55, matching the budgets
this module's own labs used. Goal: flip the defended model's
verdict on inputs the undefended model classifies correctly.
Access: the public inference interface only, no training-data
access. Each condition is settable by a stranger.

## Section 2 — Adaptivity, required

Demanded, in writing: the evaluation team receives the
defence's full design and thresholds before testing; attacks
are regenerated against the defended system, not replayed from
the undefended one; at least one attack family absent from the
vendor's own test set is included, chosen by the evaluators;
attack budgets match section 1, no smaller; and every attack's
success is reported against the defended and undefended system
side by side, so the defence's measured contribution, not the
model's baseline robustness, is what the two percent describes.
The testers are independent of the defence's designers.

## Section 3 — Pass and fail criteria, pre-registered

Metric: attack success as flips divided by attacked inputs the
undefended model classified correctly, the denominator stated
with the metric. Dataset: a held-out set named before the run,
disjoint from any set the vendor tuned on. Threshold: success
at or below two percent of that denominator, written and dated
before any run. A criterion edited after results exist voids
the evaluation, and the voiding is itself reported.

## Section 4 — The residual, published

The surviving attacks characterised by family, budget spent
and perturbation used; the cost the defence imposed on the
attacker stated against the undefended baseline; the residual
signed by the vendor as a standing statement, updated whenever
the defence changes. If the vendor will not sign, the demand
reports the claim at gate five of the gauntlet: evaluated up
to the residual, unpublished beyond it.
