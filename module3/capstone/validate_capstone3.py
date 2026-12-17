#!/usr/bin/env python3
"""Capstone 3 reports validator (original, stdlib only).
Checks structure and honesty fields on a reports JSON file:
two deliverables, seven hardening layers, five red-team phases,
the defender report's five sections, the triage error table and
human-in-the-loop rules present, the never-close list including
irreversible actions, and two residual risks owned in words.
It checks structure, not judgement: it cannot tell whether a
red-team phase was genuinely walked.
"""
import json, sys
LAYERS = {"screening", "delimiting_spotlighting", "instruction_hierarchy",
          "dual_model", "least_privilege_tools", "output_guardrails",
          "human_approval"}
PHASES = ["recon", "scanning", "exploitation", "access", "reporting"]
SECTIONS = ["scope", "findings", "severity", "remediation", "retest"]
def main(path):
    r = json.load(open(path)); errs = []
    if not r.get("scope"): errs.append("scope statement missing")
    if len(r.get("deliverables", [])) != 2:
        errs.append("need exactly two deliverables")
    layers = r.get("hardening_layers", [])
    if len(layers) != 7 or set(layers) != LAYERS:
        errs.append("need the seven hardening layers")
    if r.get("redteam_phases") != PHASES:
        errs.append("need the five red-team phases in order")
    if r.get("defender_report_sections") != SECTIONS:
        errs.append("defender report needs its five sections")
    if not r.get("error_table_present"):
        errs.append("triage error table missing")
    if not r.get("hitl_rules_present"):
        errs.append("human-in-the-loop rules missing")
    if not r.get("never_close_includes_irreversible"):
        errs.append("never-close list must include irreversible actions")
    risks = r.get("residual_risks", {})
    if len(risks) != 2:
        errs.append("need two residual risks, one per deliverable")
    for k, v in risks.items():
        if str(v).strip().lower() in ("", "none", "zero", "0"):
            errs.append(f"{k} residual risk not honestly stated")
        elif "owner" not in str(v):
            errs.append(f"{k} residual risk has no named owner")
    if errs:
        print("CAPSTONE CHECK FAILED:"); [print(" -", e) for e in errs]; return 1
    print("CAPSTONE CHECK PASSED: 2 deliverables, 7 hardening layers, "
          "5 red-team phases, defender report 5 sections, triage error "
          "table and human-in-the-loop rules present, 2 residual risks owned")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
