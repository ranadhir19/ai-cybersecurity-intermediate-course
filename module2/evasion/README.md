# CSI 2.01 — Evasion lab: Signpost

Original to AI and Cybersecurity — Intermediate. Standard library only.

Signpost is the course's provided sign-reading model: a small, fully
inspectable linear classifier over six numeric features, standing in
for a vision model that reads stop and proceed signs for a fictional
depot shuttle. Every weight is printed in `evasion_lab.py`, because
the lesson is the geometry of the decision boundary, not the
architecture.

## The lab rule

Run this lab only on the provided model, in the sandbox, on a machine
you own. Only systems you own, or systems you hold written permission
to test. The generation loop in this lab is run against the provided
model and against no other system, ever. Every attack technique here
is paired with its detection and mitigation.

## Run it

    python3 module2/evasion/evasion_lab.py
    python3 module2/evasion/validate_csi_2_01.py

## What the lab measures

Three runs in one script: the clean model, the budgeted attack, and
the defended pipeline (input quantisation with range validation,
then abstention on a small decision margin). The recorded results
are in `lab_results.md`, stated with their limits attached.
