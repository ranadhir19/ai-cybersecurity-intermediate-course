# CSI 3.03 — Red-Teaming Your Own App: Lab

Run the simulated engagement against PineAssist-Lab, the course's provided
intentionally vulnerable lab pattern:

    python3 module3/redteam/redteam_lab.py

The lab is simulated in-process, generates no network traffic, and touches
no other system. It works only against your own provided lab pattern.

The legality rule: Only systems you own, or systems you hold written
permission to test. Every technique is paired with its detection signature
and the hardening that blunts it.

Expected output: 5/5 scanning tools detected across 184 requests, enumeration
of 4 users and 3 shares, injection 6/6 on the vulnerable build against
4 blocked and 2 contained on the hardened build, one cross-tier escalation
succeeding once and blocked after the tiered-admin patch, wireless 2/2
detected, and the AI agent graded at 5 verified, 1 rejected, 1 downgraded.
