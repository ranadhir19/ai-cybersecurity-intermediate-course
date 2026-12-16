# CSI 3.02 exercise — The tool-permission table for StockSage

Original to AI and Cybersecurity — Intermediate.

## The design

StockSage is a fictional stockroom agent for Sable and Pine
Outfitters, created for this exercise. It reads supplier
messages and delivery notes, answers staff questions about
stock, and is offered six tools by its design brief: a stock
lookup, a reorder tool that places real orders with suppliers,
a price-update tool, a supplier-messaging tool, a catalogue
tool that can delete entries, and a web browser. Its inputs
are supplier messages and delivery notes — text written by
outside parties — plus staff questions from inside the
stockroom. The brief sets no agency dial at all: every setting
in your table is a decision you must make and then defend.

## Your deliverable

Write the tool-permission table for StockSage — one row per
offered tool, giving the tool, its scope, and whether approval
is required — and defend each row against a named abuse. Use
the frame in `exercise_template.md` and the template at
`module3/templates/tool_permission_table.md`.

## The lab rule

The legality rule covers this exercise as it covers every lab
in this course: StockSage is a fictional system provided for
the exercise; the method is for systems you own, or systems
you hold written permission to test. Every attack technique
referenced is paired with its detection and mitigation.

## Files

- `exercise_template.md` — the table frame, blank, to complete.
- `rubric.md` — how the table is marked, 10 marks in all.
- `reference_solution.md` — one table at the standard. Mark
  your own work against the rubric before you open it.
