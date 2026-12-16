#!/usr/bin/env python3
"""CSI 1.04 requirement-and-test pack checker (course artefact, stdlib only).

Each requirement row must carry: an ID, a linked risk, a named
adversary, a requirement statement, a mechanism (not a wish), a test
written at birth, and an acceptance criterion phrased as 'Secure
enough, for now, against ...'. Rows missing any field are refused,
not ranked.

Usage:
    python3 check_requirements.py [requirements.json]

With no argument it reads requirements.json beside this script.
Exits 0 when the pack passes, 1 when a row is refused, 2 when the
pack file cannot be read.
"""
import json
import sys
from pathlib import Path

REQUIRED = ("id", "risk", "adversary", "requirement", "mechanism",
            "test", "acceptance")
FORM = "Secure enough, for now, against"


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).with_name(
        "requirements.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"REFUSED: cannot read pack file {path}: {exc}")
        return 2
    rows = data.get("requirements", [])
    failures = []
    if not rows:
        failures.append("pack: no requirements found")
    for row in rows:
        for field in REQUIRED:
            if not str(row.get(field, "")).strip():
                failures.append(f"{row.get('id', '?')}: missing {field}")
        acceptance = str(row.get("acceptance", ""))
        if acceptance and not acceptance.startswith(FORM):
            failures.append(
                f"{row.get('id', '?')}: acceptance criterion not in "
                "the course form")
    if failures:
        print("REFUSED:")
        for failure in failures:
            print(" -", failure)
        return 1
    print(f"PACK CHECK PASSED: {len(rows)} requirements, each with "
          "risk, adversary, mechanism, test and acceptance criterion")
    for row in rows:
        print(f" - {row['id']} closes {row['risk']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
