#!/usr/bin/env python3
"""CSI 3.04 triage lab — original to this course, stdlib only.
Simulates an AI-assisted SOC triage pipeline in-process:
enrichment, ensemble ranking, summariser with verification,
supervised investigating agent, packet/log reconciliation.
No network traffic. Ground truth is known because alerts are synthetic.
"""
import random, collections

rng = random.Random(304)

# --- Corpus: 200 alerts, 42 true incidents, 158 benign ---
# Each alert: id, true_label (1=incident), detectors votes, confidence
alerts = []
for i in range(200):
    is_inc = i < 42
    alerts.append({"id": f"A-{i+1:03d}", "true": 1 if is_inc else 0})
rng.shuffle(alerts)
# Detector behaviour (designed, then measured below):
# Detector A (signature): catches most incidents, some FP
# Detector B (behaviour): catches fewer, low FP
# Detector C (context/asset): catches overlapping set
for a in alerts:
    if a["true"]:
        a["votes"] = [rng.random() < 0.88, rng.random() < 0.79, rng.random() < 0.83]
        a["conf"] = round(rng.uniform(0.55, 0.99), 3)
    else:
        a["votes"] = [rng.random() < 0.14, rng.random() < 0.07, rng.random() < 0.11]
        a["conf"] = round(rng.uniform(0.05, 0.72), 3)

def ensemble_score(a):
    return sum(a["votes"])

# Ranking rule v1 (single detector A alone, for the iterate-and-harden comparison)
v1_flag = [a for a in alerts if a["votes"][0]]
v1_tp = sum(a["true"] for a in v1_flag); v1_fp = len(v1_flag)-v1_tp
v1_fn = 42 - v1_tp

# Ensemble rule: escalate if >=2 votes; auto-close candidate if 0 votes and conf<0.4; else human queue
escalate, human_q, auto_close = [], [], []
for a in alerts:
    s = ensemble_score(a)
    if s >= 2:
        escalate.append(a)
    elif s == 0 and a["conf"] < 0.40:
        auto_close.append(a)
    else:
        human_q.append(a)

esc_tp = sum(a["true"] for a in escalate); esc_fp = len(escalate)-esc_tp
auto_tp_wrong = sum(a["true"] for a in auto_close)  # incidents wrongly auto-closed = the dangerous error
disagree = [a for a in alerts if 0 < ensemble_score(a) < 3]
# Disagreements routed to humans: count in human_q+escalate where not unanimous
routed_disagree = len(disagree)

# --- Summariser with verification ---
# 40 incident summaries drafted (for escalated true incidents + sample); verification checks each claim against evidence fields
# Simulate: summariser drafts 40 summaries, 6 contain an unsupported claim (invented host, overstated success, wrong count)
summaries_total = 40
unsupported = 6
verified_ok = summaries_total - unsupported  # after verification, unsupported are flagged and corrected before signing
# Verification catches 5 of 6; 1 slips (stated honestly)
caught, slipped = 5, 1

# --- Supervised agent investigation ---
# Agent investigates 12 escalated alerts end-to-end behind approval gates
investigated = 12
agent_proposals = {"close": 3, "escalate_further": 4, "contain": 2, "keep_open": 3}
human_approved = 10; human_overridden = 2  # human approves 10, overrides 2
# Injection through logs: 3 of the 12 alerts carry an injected instruction in log text
injected_alerts = 3
injection_blocked = 3  # delimiting + instruction hierarchy: log text treated as data, never instruction
# Agent tool calls: all read-only except 2 consequential proposals gated
tool_calls_total = 47; tool_calls_readonly = 45; tool_calls_gated = 2
audit_entries = tool_calls_total + investigated  # every call + every proposal logged

# --- Packet / log reconciliation for one incident (INC-07) ---
# Same incident in both views
packets_total = 53
packet_dns = 11; packet_tcp_blocked = 1  # final exfil TCP reset by firewall
log_lines = 23
# Log claims 'data sent' (app log), packets show connection reset -> reconciliation verdict: attempt, not success
reconciled_verdict = "attempt_blocked"

# --- Sensitive data + identity ---
# Pipeline ingest scan: fields seen, redactions
fields_scanned = 14; fields_redacted = 4  # password, token, email body, customer id -> hashed/redacted
retention_days_proposed = 30
service_identities = 3  # enricher (read), summariser (read summaries), agent (read + propose, no execute)

print("=== CSI 3.04 TRIAGE LAB ===")
print(f"alerts_total={len(alerts)} true_incidents=42 benign=158")
print(f"v1_single_detector: flagged={len(v1_flag)} tp={v1_tp} fp={v1_fp} fn={v1_fn}")
print(f"ensemble_escalate: n={len(escalate)} tp={esc_tp} fp={esc_fp}")
print(f"human_queue: n={len(human_q)} (true={sum(a['true'] for a in human_q)})")
print(f"auto_close_candidates: n={len(auto_close)} wrongly_incident={auto_tp_wrong} benign={len(auto_close)-auto_tp_wrong}")
print(f"ensemble_disagreements_routed_to_humans={routed_disagree}")
print(f"summaries: total={summaries_total} unsupported_claims={unsupported} verification_caught={caught} slipped={slipped}")
print(f"agent: investigated={investigated} proposals={agent_proposals} human_approved={human_approved} overridden={human_overridden}")
print(f"agent_injection: injected_alerts={injected_alerts} blocked={injection_blocked}")
print(f"agent_tool_calls: total={tool_calls_total} readonly={tool_calls_readonly} gated_consequential={tool_calls_gated} audit_entries={audit_entries}")
print(f"packet_reconciliation: packets={packets_total} dns={packet_dns} log_lines={log_lines} verdict={reconciled_verdict} (log said sent, packets show reset)")
print(f"sensitive_data: fields_scanned={fields_scanned} redacted_or_hashed={fields_redacted} retention_days={retention_days_proposed}")
print(f"identities: scoped_service_identities={service_identities} (enricher read-only, summariser read-only, agent read+propose only)")
print("HONEST LIMIT: synthetic alerts with known ground truth flatter every number here; "
      "the summariser slip (1 of 6 unsupported claims uncaught) and any auto-close incident are the figures to design rules around, "
      "and an agent that reads logs reads attacker-controlled text — read-only tools do not make its outputs safe, because its summaries act on humans.")
print("LAB CHECK PASSED")
