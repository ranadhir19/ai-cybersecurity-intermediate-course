# CSI 2.02 — Poisoning lab: TriageTag

Original to AI and Cybersecurity — Intermediate. Standard library only.

TriageTag is the course's provided ticket-triage model: a small
centroid classifier over six numeric features that sorts fictional
support tickets into routine and urgent. It is deliberately simple
and fully inspectable, because the lesson is what training does
with bad data, not the architecture.

## The lab rule

Run this lab only on the provided model and its provided miniature
corpus, in the sandbox, on a machine you own. Only systems you own,
or systems you hold written permission to test. The poisoning in
this lab is performed on the provided training set and against no
other system, ever. Every attack technique here is paired with its
detection and mitigation.

## Run it

    python3 module2/poisoning/poisoning_lab.py
    python3 module2/poisoning/validate_csi_2_02.py

## What the lab measures

Four runs in one script: random label flips at three doses, a
30-row trigger backdoor, targeted nearest-boundary flips, and the
screening pipeline (provenance, range validation, outlier
screening) counted against the combined attack — then the same
provenance gate applied to a 105-document retrieval corpus. The
recorded results are in `lab_results.md`, stated with their limits
attached: screening misses are counted, and provenance proves
origin, not innocence.
