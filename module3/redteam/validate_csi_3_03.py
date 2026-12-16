#!/usr/bin/env python3
"""Validate the CSI 3.03 repo artefacts. Stdlib only."""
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
    proc = subprocess.run([sys.executable, str(HERE / "redteam_lab.py")], capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0, proc.stderr.strip()[:200])
    check("lab prints numbers of record", all(s in proc.stdout for s in ["5/5 tools detected","184 requests total","4 users, 3 shares","6/6 pass on vulnerable","4 blocked, 2 contained","2/2 attacks detected","5 verified, 1 rejected, 1 downgraded","LAB CHECK PASSED"]))
    check("lab prints honest limit", "not a scanner" in proc.stdout and "did not survive it unchanged" in proc.stdout)
    res = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry counts", all(s in res for s in ["184 requests","118 with 96","6/6 pass","5 verified, 1 rejected, 1 downgraded"]))
    check("results state honest limit", "not a scanner" in res and "has not been run" in res)
    rd = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("README states legality rule", "Only systems you own, or systems you hold written permission to test" in rd)
    check("README states own-lab scope", "only against your own provided lab pattern" in rd)
    tpl = flat((REPO / "module3" / "templates" / "defenders_report.md").read_text(encoding="utf-8"))
    check("template carries report sections", all(s in tpl for s in ["Scope","Severity","Retest","Residual risk"]))
    check("template keeps contained distinct", "Contained versus blocked" in tpl)
    ex = REPO / "module3" / "exercises" / "csi_3_03"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief carries PineAssist-Lab", "PineAssist-Lab" in brief and "defender's report" in brief)
    check("exercise brief states legality rule", "written permission to test" in brief)
    template = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template has fields", all(s in template for s in ["Scope","Severity","Retest plan","unassessed"]))
    rubric = flat((ex / "rubric.md").read_text(encoding="utf-8"))
    marks = [int(m) for m in re.findall(r"— (\d+) marks", rubric)]
    check("rubric sums to 10 marks (2/3/3/2)", marks == [2, 3, 3, 2] and sum(marks) == 10, str(marks))
    check("rubric bars unverified agent findings", "without a verification note" in rubric and "contained-versus-blocked" in rubric)
    ref = flat((ex / "reference_solution.md").read_text(encoding="utf-8"))
    check("reference works the token finding", "cross-tier service token" in ref and "all three alerts fire" in ref)
    check("reference rejects and downgrades agent findings", "is rejected" in ref and "downgraded from critical to medium" in ref and "counts" in ref)
    check("reference keeps contained distinct", "contained kept distinct from blocked" in ref)
    check("reference owns residual", "Owner: the PineAssist" in ref)
    print()
    if FAILURES:
        print("VALIDATION FAILED:", len(FAILURES)); return 1
    print("ALL CHECKS PASSED"); return 0
if __name__ == "__main__": sys.exit(main())
