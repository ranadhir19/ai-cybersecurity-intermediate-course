#!/usr/bin/env python3
"""CSI 1.01 Coding Session: inventory the demo system into an asset register.

Original to the AI and Cybersecurity - Intermediate course.
Standard library only.

Reads demo_system.json (a description of the course's provided demo
returns-triage service) and writes asset_register.md: one row per
described entry, in the six-column register format this course uses,
sorted by asset class in course order (data, pipeline, artefact, API,
prompts, tools). Any of the six classes with no rows produces an
explicit EMPTY CLASS warning line: a missing prompts row or a missing
tools row in an ML system is almost always the description lying by
omission, and the warning is the prompt for the human pass.

Lab scope: this script works only on the provided demo description in
this folder, on a machine you own. The legality rule for every lab in
this course: only systems you own, or systems you hold written
permission to test.

Usage:
    python3 inventory_assets.py [description.json] [output.md]
Defaults: demo_system.json and asset_register.md in this folder.
"""

import json
import sys
from pathlib import Path

CLASS_ORDER = ["data", "pipeline", "artefact", "API", "prompts", "tools"]

SECTION_TO_CLASS = {
    "endpoints": "API",
    "stores": "data",
    "keys": "tools",
    "artefacts": "artefact",
    "prompts": "prompts",
    "tools": "tools",
}

REQUIRED_FIELDS = [
    "name",
    "location",
    "cost_if_compromised",
    "likeliest_adversary",
    "verified_how",
]


def collect_rows(description):
    rows = []
    for section, entries in description.items():
        if not isinstance(entries, list):
            continue
        for entry in entries:
            for field in REQUIRED_FIELDS:
                if field not in entry:
                    raise ValueError(
                        "entry in section %r is missing field %r" % (section, field)
                    )
            asset_class = entry.get("class", SECTION_TO_CLASS.get(section))
            if asset_class not in CLASS_ORDER:
                raise ValueError(
                    "entry %r has unknown asset class %r" % (entry["name"], asset_class)
                )
            rows.append(
                {
                    "asset": entry["name"],
                    "class": asset_class,
                    "location": entry["location"],
                    "cost": entry["cost_if_compromised"],
                    "adversary": entry["likeliest_adversary"],
                    "verified": entry["verified_how"],
                }
            )
    rows.sort(key=lambda r: (CLASS_ORDER.index(r["class"]), r["asset"].lower()))
    return rows


def render(rows):
    lines = [
        "# Asset register - demo returns-triage service (draft)",
        "",
        "Drafted by inventory_assets.py from demo_system.json. A register is",
        "not finished when it is complete; it is finished when every row would",
        "survive a sceptical engineer's questions. See reference_register.md",
        "for this register after the human pass taught in the Coding Session.",
        "",
        "| Asset | Class | Location | What compromise costs | Likeliest adversary | Verified how |",
        "|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            "| {asset} | {cls} | {loc} | {cost} | {adv} | {ver} |".format(
                asset=r["asset"],
                cls=r["class"],
                loc=r["location"],
                cost=r["cost"],
                adv=r["adversary"],
                ver=r["verified"],
            )
        )
    present = {r["class"] for r in rows}
    for asset_class in CLASS_ORDER:
        if asset_class not in present:
            lines.append("")
            lines.append(
                "EMPTY CLASS WARNING: no rows for class '%s'. Either the system "
                "genuinely lacks that asset, or the description is lying by "
                "omission." % asset_class
            )
    lines.append("")
    return "\n".join(lines)


def main(argv):
    here = Path(__file__).resolve().parent
    source = Path(argv[1]) if len(argv) > 1 else here / "demo_system.json"
    target = Path(argv[2]) if len(argv) > 2 else here / "asset_register.md"
    description = json.loads(source.read_text(encoding="utf-8"))
    rows = collect_rows(description)
    target.write_text(render(rows), encoding="utf-8")
    print("Wrote %s: %d register rows" % (target, len(rows)))
    present = {r["class"] for r in rows}
    for asset_class in CLASS_ORDER:
        if asset_class not in present:
            print("EMPTY CLASS WARNING: %s" % asset_class)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
