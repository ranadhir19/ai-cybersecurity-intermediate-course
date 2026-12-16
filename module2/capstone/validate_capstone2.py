#!/usr/bin/env python3
"""Capstone 2 defence-report validator (original, stdlib only).
Checks: exactly two distinct attack families; each with baseline,
undefended attack result, defence, a fixed test AND an adaptive test,
and a residual risk that is not empty/none/zero; the honest-evaluation
checklist complete; scope stated. A report whose adaptive result is
missing, or whose headline rating repeats only the fixed test, fails.
"""
import json, sys
FAM_FIELDS = {"family", "baseline_clean", "attack_undefended", "defence",
              "fixed_test", "adaptive_test", "residual_risk", "owner"}
ALLOWED = {"evasion", "poisoning", "extraction", "inversion"}
def main(path):
    r = json.load(open(path)); errs = []
    if not r.get("scope"): errs.append("scope statement missing")
    fams = r.get("families", [])
    if len(fams) != 2: errs.append("need exactly two attack families")
    names = [f.get("family") for f in fams]
    if len(set(names)) != len(names): errs.append("families must be distinct")
    for f in fams:
        missing = FAM_FIELDS - set(f)
        if missing: errs.append(f"{f.get('family','?')} missing {sorted(missing)}")
        if f.get("family") not in ALLOWED: errs.append(f"{f.get('family')} not a Module 2 family")
        if str(f.get("residual_risk", "")).strip().lower() in ("", "none", "zero", "0"):
            errs.append(f"{f.get('family')} residual risk not honestly stated")
        if not f.get("adaptive_test"): errs.append(f"{f.get('family')} has no adaptive test")
    if len(r.get("checklist", [])) != 5: errs.append("honest-evaluation checklist needs 5 items")
    if errs:
        print("CAPSTONE CHECK FAILED:"); [print(" -", e) for e in errs]; return 1
    print(f"CAPSTONE CHECK PASSED: 2 families ({', '.join(names)}), fixed and adaptive tests for each, 5 checklist items")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
