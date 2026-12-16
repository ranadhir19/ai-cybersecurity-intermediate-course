# CSI 3.03 Lab Results (run of record, 2026-12-14; re-run at push)

- Surface: 6 endpoints, 4 open ports; recon finds 2 lab-only endpoints
  (/admin/metrics, /debug/config) reachable without authentication.
- Scanning: 5/5 tools detected, 184 requests total — Nmap 4, whatweb 3,
  Dirsearch 118 with 96 not-found, Nikto 42, Burp Suite 17.
- Enumeration: 4 users and 3 shares harvested; visible as sequential
  successes in the access log.
- Exploitation: injection suite 6/6 pass on the vulnerable build; on the
  hardened build 4 blocked, 2 contained, 0 pass. Contained is weaker than
  blocked and is reported as such.
- Escalation: in-tool limit blocks the dressed-up refund call; the cross-tier
  service token succeeds once in the lab build and is blocked with an alert
  after the tiered-admin patch.
- Wireless: 2/2 detected (handshake capture pattern, de-auth burst of 12
  frames); protected management frames would make the de-auth undeliverable.
- AI agent: 7 findings — 5 verified, 1 rejected, 1 downgraded.
- Honest limit: this is a simulation of the lab pattern, not a scanner;
  real tool output varies, and 2 of 7 agent findings did not survive hand
  verification unchanged. A fully independent engagement has not been run.
