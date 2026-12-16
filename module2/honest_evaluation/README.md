# CSI 2.04 — Honest-evaluation lab

Original to AI and Cybersecurity — Intermediate. Standard library only.

This lab re-evaluates three defence patterns from Module 2 against
attackers who know the defence exists: an abstention gate at 0.30
around a linear boundary (the CSI 2.01 pattern), a distance screen
at 1.2 from the claimed centroid (the CSI 2.02 pattern), and the
250-per-600-seconds per-account query monitor (the CSI 2.03
control, unchanged). The models are simplified provided models
built for this topic and named as such: they stand for the earlier
defence patterns, they are not the earlier labs themselves.

## The lab rule

Run this lab only on the provided synthetic models and defences,
in the sandbox, on a machine you own. Only systems you own, or
systems you hold written permission to test. The adaptive attacks
in this lab are run against the provided defences and against no
other system, ever. Every attack technique here is paired with its
detection and mitigation: each re-evaluation ends in a revised
defensive rating and the further control it points to.

## Run it

    python3 module2/honest_evaluation/honest_eval_lab.py
    python3 module2/honest_evaluation/validate_csi_2_04.py

## What the lab measures

Three runs in one script. The gate is attacked with a fixed 0.55
step and then with an adaptive step that knows the gate sits at
0.30 and steps to 0.35 past the boundary. The screen is tested
with careless plants and with targeted near-boundary plants. The
monitor faces a single-account campaign and then a five-account
split at 240 queries per account per window. Pass marks are
printed before the runs. The recorded results are in
`lab_results.md`: every defence keeps a revised rating, weaker
than its original claim and stated with its residual.
