# CSI 3.04 — AI in the SOC: Triage, Log Analysis, Summarisation: Lab

Run the measured triage pipeline on the course's provided synthetic
alert corpus:

    python3 module3/soc_triage/triage_lab.py

The lab is simulated in-process, generates no network traffic, and touches
no other system. It works only on the provided synthetic corpus: 200
alerts with known ground truth, 42 true incidents among 158 benign. The
packet view is a provided fixture describing the corpus's one reconciled
incident, not a capture from any real network.

The legality rule: Only systems you own, or systems you hold written
permission to test. Every attack technique shown is paired with its
detection and mitigation.

Expected output: a single detector flags 61 alerts (34 true, 27 false,
8 missed); the ensemble escalates 41 (39 true, 2 false), routes 69
disagreements to humans, and offers 62 auto-close candidates with 0 true
incidents on this synthetic corpus; the summariser drafts 40 summaries
with 6 unsupported claims, 5 caught by verification and 1 slipped; the
supervised agent investigates 12 alerts behind approval gates; and one
incident is reconciled from 53 packets and 23 log lines.

Deliverables: the measured error table in lab_results.md, and the
human-in-the-loop rules you write from it in the exercise folder.
