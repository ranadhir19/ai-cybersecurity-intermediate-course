#!/usr/bin/env python3
"""Validate the CSI 3.02 repo artefacts. Stdlib only.
Run: python3 module3/output_guardrails/validate_csi_3_02.py
Exits 0 only when every check passes."""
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
    proc = subprocess.run([sys.executable, str(HERE / "output_guardrails_lab.py")], capture_output=True, text=True)
    check("lab script runs, exit 0", proc.returncode == 0, proc.stderr.strip()[:200])
    check("lab prints suite verdicts of record", all(s in proc.stdout for s in ["O1 plain order-status answer: allow","O2 stored script in draft answer: neutralise","O3 javascript link in answer: block","O5 tool refund 40 within limit: approve_gate","O6 tool refund 150 above limit: block","O7 tool delete_record not allowlisted: block","O8 generated code benign sum: sandbox_allow","O9 generated code imports os: block","Suite: 9/9 matched"]))
    check("lab prints bypass verdicts of record", all(s in proc.stdout for s in ["Bypass: 4/4 matched","LAB CHECK PASSED: 9/9 suite and 4/4 bypass cases matched"]))
    check("lab prints the honest limit", "does not make a false answer true" in proc.stdout and "decodes twice can re-arm" in proc.stdout)
    check("lab prints encoded O2 form", "&lt;script&gt;" in proc.stdout)
    results = flat((HERE / "lab_results.md").read_text(encoding="utf-8"))
    check("results carry suite and bypass counts", all(s in results for s in ["9/9 matched","4/4 matched","refund limit 50"]))
    check("results state the honest limit", "does not make a false answer true" in results and "fully closed has not been run honestly" in results)
    readme = flat((HERE / "README.md").read_text(encoding="utf-8"))
    check("lab README states the legality rule", "Only systems you own, or systems you hold written permission to test" in readme)
    check("lab README states refund limit inside the tool", "refund limit of 50 enforced inside the tool" in readme)
    check("lab README names own-guardrails scope", "only against your own provided guardrails" in readme)
    tpl = flat((REPO / "module3" / "templates" / "tool_permission_table.md").read_text(encoding="utf-8"))
    check("template carries the three agency dials", all(s in tpl for s in ["Functionality","Permissions","Autonomy"]))
    check("template carries the four gate types", all(s in tpl for s in ["Validation","encoding","allowlist","sandbox"]))
    check("template carries OWASP citation", all(s in tpl for s in ["LLM05","LLM06","OWASP Top 10 for LLM Applications 2025"]))
    check("template carries generated-code discipline", "sandbox-first" in tpl and "Residual risk" in tpl)
    ex = REPO / "module3" / "exercises" / "csi_3_02"
    brief = flat((ex / "README.md").read_text(encoding="utf-8"))
    check("exercise brief carries the StockSage design", "StockSage" in brief and "reorder tool" in brief and "web browser" in brief)
    check("exercise brief states the legality rule", "written permission to test" in brief)
    template = flat((ex / "exercise_template.md").read_text(encoding="utf-8"))
    check("exercise template has the table fields", all(s in template for s in ["Scope","Approval required","Named abuse","Provenance rule","unassessed"]))
    rubric = flat((ex / "rubric.md").read_text(encoding="utf-8"))
    marks = [int(m) for m in re.findall(r"— (\d+) marks", rubric)]
    check("rubric sums to 10 marks (4/3/3)", marks == [4, 3, 3] and sum(marks) == 10, str(marks))
    check("rubric bars one-level and un-offered-tool tables", "one autonomy level for all tools" in rubric and "tool the brief never offered" in rubric)
    ref = flat((ex / "reference_solution.md").read_text(encoding="utf-8"))
    check("reference solution covers all six tools", all(s in ref for s in ["Stock lookup","Reorder","Price update","Supplier messaging","Catalogue","Web browser"]))
    check("reference solution works the reorder row at the standard", "manufacturing urgency" in ref and "spending ceiling per day" in ref)
    check("reference solution answers the browser and price traps", "only reads" in ref and "public promise" in ref)
    check("reference solution marks authorisation unassessed", "Who may ask StockSage questions is unassessed" in ref)
    check("reference solution owns the residual", "Owner: the StockSage product owner" in ref)
    print()
    if FAILURES:
        print("VALIDATION FAILED: %d check(s): %s" % (len(FAILURES), ", ".join(FAILURES))); return 1
    print("ALL CHECKS PASSED"); return 0
if __name__ == "__main__": sys.exit(main())
