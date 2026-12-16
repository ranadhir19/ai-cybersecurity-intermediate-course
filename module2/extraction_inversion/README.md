# CSI 2.03 — Extraction and inversion lab: FraudFlag

Original to AI and Cybersecurity — Intermediate. Standard library only.

FraudFlag is the course's provided transaction-flagging model: a
3-nearest-neighbour classifier over four numeric features that
stores its 240 synthetic training rows and sorts fictional
transactions into routine and review. It is deliberately a storing
model, because a model that memorises leaks differently from a
model that averages, and the lab measures that difference rather
than asserting it.

## The lab rule

Run this lab only on the provided model, served by the lab's own
simulated endpoint, in the sandbox, on a machine you own. Only
systems you own, or systems you hold written permission to test.
The query campaign in this lab is run against the provided endpoint
and against no other system, ever. Every attack technique here is
paired with its detection and mitigation: query monitoring, rate
shaping, output restriction, and differential privacy stated with
its price.

## Run it

    python3 module2/extraction_inversion/extraction_inversion_lab.py
    python3 module2/extraction_inversion/validate_csi_2_03.py

## What the lab measures

Five runs in one script: an extraction campaign scored for
surrogate fidelity at four campaign sizes, the same campaign
replayed through a query monitor (250 queries per account per
600 seconds), membership inference at a fixed 0.90 confidence
threshold, the same attack against label-only output, and an
inversion prototype averaged from the campaign's high-confidence
review answers. The recorded results are in `lab_results.md`,
stated with their limits attached: the fidelity plateau is a
surrogate-family limit, and inversion recovers a class region,
not a record.
