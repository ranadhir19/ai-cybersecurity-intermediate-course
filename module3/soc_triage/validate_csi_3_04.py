#!/usr/bin/env python3
"""Validate the CSI 3.04 repo artefacts. Stdlib only."""
import re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
FAILURES = []
def check(label, ok, detail=""):
    print(("PASS" if ok else "FAIL") + ": " + label + ((" - " + detail) if detail else ""))
    if not ok: FAILURES.append(label)
def flat(t): return re.sub(r"\s+", " ", t)
def main():
    proc = subprocess.run([sys.executable, str(HERE / "triage_lab.py")], capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0, proc.stderr.strip()[:200])
    check("lab prints corpus and single-detector numbers", all(s in proc.stdout for s in ["alerts_total=200 true_incidents=42 benign=158", "v1_single_detector: flagged=61 tp=34 fp=27 fn=8"]))
    check("lab prints ensemble numbers", all(s in proc.stdout for s in ["ensemble_escalate: n=41 tp=39 fp=2", "human_queue: n=97 (true=3)", "auto_close_candidates: n=62 wrongly_incident=0 benign=62", "ensemble_disagreements_routed_to_humans=69"]))
    check("lab prints summariser numbers", "summaries: total=40 unsupported_claims=6 verification_caught=5 slipped=1" in proc.stdout)
    check("lab prints agent numbers", all(s in proc.stdout for s in ["investigated=12", "human_approved=10 overridden=2", "agent_injection: injected_alerts=3 blocked=3", "total=47 readonly=45 gated_consequential=2 audit_entries=59"]))
    check("lab prints reconciliation and data numbers", all(s in proc.stdout for s in ["packets=53 dns=11 log_lines=23 verdict=attempt_blocked", "fields_scanned=14 redacted_or_hashed=4 retention_days=30", "scoped_service_identities=3"]))
    check("lab prints honest limit", "synthetic alerts with known ground truth flatter every number here" in proc.stdout and "read-only tools do not make its outputs safe" in proc.stdout)
    check("lab prints LAB CHECK PASSED", "LAB CHECK PASSED" in proc.stdout)
    res = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry counts", all(s in res for s in ["200 alerts, 42 true", "flagged 61", "escalated 41 (39 true, 2 false)", "97 alerts (3 true)", "disagreements routed to humans 69", "62, of which 0 are true", "40 summaries drafted, 6 unsupported claims", "investigated 12 alerts; 47 tool calls (45 read-only, 2 gated", "53 packets (11 DNS) and 23 log lines", "14 fields scanned at ingest, 4 redacted or hashed", "3 scoped service identities"]))
    check("results state synthetic warning and honest limit", "synthetic-data warning" in res and "flatter every number here" in res and "read-only tools do not make its outputs safe" in res)
    rd = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("README states legality rule", "Only systems you own, or systems you hold written permission to test" in rd)
    check("README states synthetic-corpus scope", "only on the provided synthetic corpus" in rd)
    tpl = flat((REPO / "module3" / "templates" / "human_in_the_loop_rules.md").read_text(encoding="utf-8"))
    check("template carries rule sections", all(s in tpl for s in ["Rule traced to measurement", "May close alone", "May only recommend", "May never close", "Agent-specific rules", "Summary verification rule"]))
    check("template carries sampling and unassessed", "Sampling and suspension condition" in tpl and "Unassessed" in tpl)
    ex = REPO / "module3" / "exercises" / "csi_3_04"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief carries the rules task", "human-in-the-loop rules" in brief and "62 auto-close candidates" in brief)
    check("exercise brief states legality rule", "written permission to test" in brief)
    template = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template has fields", all(s in template for s in ["Measurement citation", "never-close list", "sampling rate and suspension condition", "unassessed"]))
    rubric = flat((ex / "rubric.md").read_text(encoding="utf-8"))
    marks = [int(m) for m in re.findall(r"— (\d+) marks", rubric)]
    check("rubric sums to 10 marks (4/3/3)", marks == [4, 3, 3] and sum(marks) == 10, str(marks))
    check("rubric bars unsampled auto-close and exempt summaries", "without a sampling and suspension" in rubric and "exempts agent summaries from the verification rule" in rubric)
    ref = flat((ex / "reference_solution.md").read_text(encoding="utf-8"))
    check("reference works the closure category", "May close alone:" in ref and "62 auto-close candidates" in ref and "sampling and suspension condition is therefore part of the rule" in ref)
    check("reference traces rules to measurements", "1 slipped" in ref and "2 overrides in 12" in ref and "synthetic" in ref)
    check("reference never-close list is complete", "irreversible action" in ref and "attempted injection is itself an incident" in ref)
    check("reference addresses agent-specific risks", all(s in ref for s in ["untrusted inputs", "read-and-propose ceiling", "audit review cadence", "no fluency exemption"]))
    check("reference owns residual", "Owner: the SOC lead" in ref)
    print()
    if FAILURES:
        print("VALIDATION FAILED:", len(FAILURES)); return 1
    print("ALL CHECKS PASSED"); return 0
if __name__ == "__main__": sys.exit(main())
