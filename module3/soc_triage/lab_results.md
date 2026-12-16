# CSI 3.04 Lab Results (run of record, 2026-12-14; re-run at push)

- Corpus: 200 alerts, 42 true incidents, 158 benign, synthetic with
  known ground truth.
- Single detector: flagged 61 — 34 true, 27 false, 8 true incidents
  missed entirely.
- Ensemble: escalated 41 (39 true, 2 false); the human queue behind
  the escalations holds 97 alerts (3 true); disagreements routed to
  humans 69.
- Auto-close candidates: 62, of which 0 are true incidents on this
  synthetic corpus — synthetic-data warning: known ground truth
  flatters this zero, so the auto-close rule built on it must be
  narrow, sampled, and reversible, never broad or permanent.
- Summarisation: 40 summaries drafted, 6 unsupported claims,
  verification caught 5, 1 slipped through to the human's desk.
- Supervised agent: investigated 12 alerts; 47 tool calls (45
  read-only, 2 gated consequential); the human approved 10 proposals
  and overrode 2; injection through logs blocked 3 of 3; audit trail
  59 entries.
- Reconciliation: one incident read in 53 packets (11 DNS) and 23 log
  lines; the log claimed data was sent, the packets show the final
  connection reset — verdict attempt blocked, a conclusion neither
  view gave alone.
- Sensitive data: 14 fields scanned at ingest, 4 redacted or hashed;
  retention 30 days.
- Identities: 3 scoped service identities — enricher read-only,
  summariser read-only, agent read and propose only.
- Honest limit: synthetic alerts with known ground truth flatter
  every number here; the summariser slip (1 of 6 unsupported claims
  uncaught) and any auto-close incident are the figures to design
  rules around, and an agent that reads logs reads attacker-controlled
  text — read-only tools do not make its outputs safe, because its
  summaries act on humans.
