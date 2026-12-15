#!/usr/bin/env python3
"""Rank a threat-model register, refusing incomplete rows.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only.

    python3 module1/capstone/rank_register.py [register.json]

The register is JSON: an object with a "rows" list. Each row needs
an id, a threat sentence, likelihood and impact from 1 to 5, a
mitigation naming its mechanism, a residual risk statement, and a
named residual owner. The script multiplies likelihood by impact,
sorts highest first, and refuses (exit 2) any row that is missing
a mitigation, a residual statement or an owner, because a row
without those three cannot honestly be ranked.

Lab rule: run this only on course-provided fictional registers or
registers for systems you own or hold written permission to test.
"""

import json
import sys
from pathlib import Path

REQUIRED = ("id", "threat", "likelihood", "impact",
            "mitigation", "residual", "owner")


def load_rows(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    rows = data["rows"] if isinstance(data, dict) else data
    if not isinstance(rows, list) or not rows:
        raise ValueError("register has no rows")
    return rows


def validate(rows):
    problems = []
    for row in rows:
        rid = row.get("id", "?")
        for field in REQUIRED:
            value = row.get(field)
            if value is None or (isinstance(value, str)
                                  and not value.strip()):
                problems.append("%s: missing %s" % (rid, field))
        for field in ("likelihood", "impact"):
            value = row.get(field)
            if not isinstance(value, int) or not 1 <= value <= 5:
                problems.append(
                    "%s: %s must be an integer from 1 to 5"
                    % (rid, field))
    return problems


def main(argv):
    path = argv[1] if len(argv) > 1 else str(
        Path(__file__).resolve().parent / "register.json")
    try:
        rows = load_rows(path)
    except Exception as exc:
        print("REFUSED: cannot read register: %s" % exc)
        return 2
    problems = validate(rows)
    if problems:
        for problem in problems:
            print("REFUSED: incomplete row - " + problem)
        print("REFUSED: %d problem(s); fix the register, "
              "do not rank around them." % len(problems))
        return 2
    ranked = sorted(
        rows,
        key=lambda r: (-(r["likelihood"] * r["impact"]),
                       r["id"]))
    print("Ranked register (likelihood x impact):")
    for row in ranked:
        print("%s: %d x %d = %d - %s [owner: %s]" % (
            row["id"], row["likelihood"], row["impact"],
            row["likelihood"] * row["impact"],
            row["threat"], row["owner"]))
    assert all(row["mitigation"].strip()
               and row["residual"].strip()
               and row["owner"].strip() for row in ranked), \
        "completeness assertion failed"
    print("Completeness check passed: every row has a mitigation, "
          "a residual statement and a named owner.")
    print("Ranked %d risks." % len(ranked))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
