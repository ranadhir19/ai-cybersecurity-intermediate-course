#!/usr/bin/env python3
"""Capstone 1 threat-model completeness validator (original, stdlib only).
Checks a filled threat model (JSON) for the course's completeness rules:
6 asset classes, 6 surfaces, >=5 ranked register rows with all fields,
>=3 seven-field requirements, 5 phase pairings, no residual risk claimed as none/zero.
"""
import json, sys
ASSET_CLASSES={"data","pipeline","artefact","api","prompts","tools"}
SURFACES={"training data","pipeline code","model artefact","serving api","prompt channel","tool integrations"}
REQ_FIELDS={"id","register_row","adversary","requirement","mechanism","test","acceptance"}
ROW_FIELDS={"id","adversary","surface","asset","likelihood","impact","score","mitigation","residual_risk","owner"}
def main(path):
    m=json.load(open(path))
    errs=[]
    if set(m.get("asset_classes",[]))!=ASSET_CLASSES: errs.append("asset classes incomplete")
    if set(s.lower() for s in m.get("surfaces",[]))!=SURFACES: errs.append("surface map incomplete")
    rows=m.get("register",[])
    if len(rows)<5: errs.append("register needs at least 5 rows")
    for r in rows:
        missing=ROW_FIELDS-set(r)
        if missing: errs.append(f"{r.get('id','?')} missing {sorted(missing)}")
        if r.get("score")!=r.get("likelihood",0)*r.get("impact",0): errs.append(f"{r.get('id')} score != likelihood x impact")
        if str(r.get("residual_risk","")).strip().lower() in ("","none","zero","0"): errs.append(f"{r.get('id')} residual risk not honestly stated")
    reqs=m.get("requirements",[])
    if len(reqs)<3: errs.append("need at least 3 requirements")
    for q in reqs:
        missing=REQ_FIELDS-set(q)
        if missing: errs.append(f"{q.get('id','?')} missing {sorted(missing)}")
        if not str(q.get("acceptance","")).lower().startswith("secure enough, for now, against"): errs.append(f"{q.get('id')} acceptance not in course form")
    if len(m.get("phase_pairings",[]))!=5: errs.append("phase-pairing table needs exactly 5 rows")
    if errs:
        print("CAPSTONE CHECK FAILED:"); [print(" -",e) for e in errs]; return 1
    print(f"CAPSTONE CHECK PASSED: {len(rows)} register rows, {len(reqs)} requirements, 6 asset classes, 6 surfaces, 5 phase pairings")
    print("Ranked scores:", ", ".join(f"{r['id']}={r['score']}" for r in sorted(rows,key=lambda x:-x['score'])))
    return 0
if __name__=="__main__": sys.exit(main(sys.argv[1]))
