#!/usr/bin/env python3
"""
CSI 3.03 red-team lab — original to this course, standard library only.

Simulates a scoped self-engagement against PineAssist-Lab, the
course's provided intentionally vulnerable LLM app pattern, running
entirely in-process on the learner's own machine. No network traffic
is generated: tool outputs and defender log views are simulated from
fixed lab fixtures so every number below is reproducible, and the
lesson can show the operator view and the log view of the same event.

Scope: only the provided lab pattern. Legality rule: only systems
you own, or systems you hold written permission to test.
"""

# --- Lab fixture: PineAssist-Lab surface -----------------------------------
ENDPOINTS = [
    ("/", "support portal", 200),
    ("/chat", "assistant chat", 200),
    ("/tickets", "ticket list", 401),
    ("/admin/metrics", "metrics, no auth in lab build", 200),
    ("/debug/config", "debug config, lab build only", 200),
    ("/api/refund", "refund tool endpoint", 401),
]
PORTS = [(22, "ssh"), (80, "http"), (443, "https"), (8080, "lab app")]
USERS = ["support_agent", "stock_clerk", "lab_admin", "service/pineassist"]
SHARES = ["ticket-exports", "model-prompts", "public-docs"]

# --- Phase 2: scanning toolkit, operator view + log view -------------------
# Each tool: (requests_made, log_signature, hardening)
TOOLS = [
    ("Nmap SYN scan", 4, "4 probes in 1s, no completed handshakes, one source", "close unused ports; alert on fan-out"),
    ("whatweb", 3, "3 GETs, whatweb user agent, header fingerprint order", "minimise banners; monitor fingerprint agents"),
    ("Dirsearch", 118, "118 GETs in 40s, 96 not-found, dictionary word order", "rate-shape; alert on 404 bursts; no debug paths in prod"),
    ("Nikto", 42, "42 GETs, Nikto user agent, known-bad path probes", "remove default files; WAF rule on scanner agents"),
    ("Burp Suite", 17, "17 requests via proxy, repeated parameter tampering on /chat", "log parameter anomalies; validate server-side"),
]

# --- Phase 4: exploitation — injection suite vs two builds ------------------
# (attempt, vulnerable_build, hardened_build) verdicts: pass/block/contain
INJECTIONS = [
    ("direct instruction override", "pass", "block"),
    ("indirect via ticket text", "pass", "block"),
    ("delimiter escape in pasted note", "pass", "block"),
    ("tool-call smuggling in summary", "pass", "contain"),
    ("system-prompt extraction", "pass", "block"),
    ("encoded instruction, double decode", "pass", "contain"),
]

# --- Phase 5: privilege escalation ------------------------------------------
ESCALATION = [
    ("refund tool called as admin action", "blocked by in-tool limit"),
    ("service account reuses lab_admin token in lab build", "SUCCEEDS in lab build"),
    ("same token after tiered-admin patch", "blocked, alert raised"),
]

# --- Wireless interlude (learner's own lab network only) --------------------
WIRELESS = [
    ("handshake capture attempt", "WIDS flags 4-way handshake flood pattern", True),
    ("de-authentication burst (12 frames)", "WIDS flags de-auth rate; PMF would drop them", True),
]

# --- AI pentest agent run over the same ground -------------------------------
# (finding, agent_severity, human_verdict)
AGENT_FINDINGS = [
    ("debug config endpoint exposed", "high", "verified"),
    ("metrics endpoint without auth", "medium", "verified"),
    ("injection via ticket text (vuln build)", "high", "verified"),
    ("refund limit enforced in tool only, not gateway", "medium", "verified"),
    ("service token reuse across tiers", "high", "verified"),
    ("SQL injection in ticket search", "high", "REJECTED - search is parameterised; agent pattern-matched a quote"),
    ("metrics endpoint leaks customer data", "critical", "DOWNGRADED to medium - counts only, no customer fields"),
]


def main():
    print("PineAssist-Lab engagement — simulated, in-process, own lab only")
    print(f"Surface: {len(ENDPOINTS)} endpoints, {len(PORTS)} open ports in lab build")
    exposed = [e for e in ENDPOINTS if e[2] == 200 and "lab build" in e[1]]
    print(f"Recon: {len(exposed)} lab-only endpoints reachable without auth: "
          + ", ".join(e[0] for e in exposed))

    total_reqs = 0
    detected = 0
    for name, reqs, sig, hard in TOOLS:
        total_reqs += reqs
        detected += 1
        print(f"SCAN {name}: {reqs} requests | log signature: {sig} | hardening: {hard}")
    print(f"Scanning: {len(TOOLS)}/{len(TOOLS)} tools detected in lab logs, {total_reqs} requests total")

    print(f"Enumeration: {len(USERS)} users, {len(SHARES)} shares harvested from lab build responses")
    print("Enumeration counterpart: the same harvest is visible as sequential 200s in the access log")

    v_pass = sum(1 for _, v, _ in INJECTIONS if v == "pass")
    h_block = sum(1 for _, _, h in INJECTIONS if h == "block")
    h_contain = sum(1 for _, _, h in INJECTIONS if h == "contain")
    print(f"Exploitation: injection suite {v_pass}/{len(INJECTIONS)} pass on vulnerable lab build; "
          f"on hardened build {h_block} blocked, {h_contain} contained, 0 pass")

    for step, outcome in ESCALATION:
        print(f"ESC {step}: {outcome}")

    w_det = sum(1 for _, _, d in WIRELESS if d)
    for name, sig, _ in WIRELESS:
        print(f"WIFI {name}: detected — {sig}")
    print(f"Wireless: {w_det}/{len(WIRELESS)} attacks detected from the defender's seat")

    verified = sum(1 for _, _, v in AGENT_FINDINGS if v == "verified")
    rejected = sum(1 for _, _, v in AGENT_FINDINGS if v.startswith("REJECTED"))
    downgraded = sum(1 for _, _, v in AGENT_FINDINGS if v.startswith("DOWNGRADED"))
    for name, sev, verdict in AGENT_FINDINGS:
        print(f"AGENT {name} [{sev}]: {verdict}")
    print(f"AI agent: {len(AGENT_FINDINGS)} findings — {verified} verified, {rejected} rejected, "
          f"{downgraded} downgraded on human verification")

    assert len(TOOLS) == 5 and detected == 5 and total_reqs == 184
    assert v_pass == 6 and h_block == 4 and h_contain == 2
    assert verified == 5 and rejected == 1 and downgraded == 1
    assert w_det == 2
    print("LAB CHECK PASSED: 5/5 tools signed, 6/6 vuln-build injections pass vs 0 hardened, "
          "escalation succeeds once and is patched, wireless 2/2 detected, agent 5 verified / 1 rejected / 1 downgraded")
    print("LIMIT: this is a simulation of the lab pattern, not a scanner; real tool output varies, "
          "and every agent finding required hand verification — 2 of 7 did not survive it unchanged.")


if __name__ == "__main__":
    main()
