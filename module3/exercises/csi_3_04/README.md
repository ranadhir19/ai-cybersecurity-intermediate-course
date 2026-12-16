# CSI 3.04 Exercise — The Human-in-the-Loop Rules

You are given the measured error table for the provided triage
pipeline: the single detector's 61 flagged (34 true, 27 false, 8
missed), the ensemble's 41 escalations (39 true, 2 false), the 97-alert
human queue with 3 true incidents in it, the 62 auto-close candidates
with their synthetic-data warning, the summariser's 6 unsupported
claims with 5 caught and 1 slipped, and the agent's 12 investigations
with 10 approvals and 2 overrides.

Write the human-in-the-loop rules for this pipeline: what it may close
alone, what it may only recommend, and what it may never close — every
rule traced to a measurement.

The legality rule: only systems you own, or systems you hold written
permission to test. The corpus is synthetic and provided for this
exercise; every event happened inside the lab model.
