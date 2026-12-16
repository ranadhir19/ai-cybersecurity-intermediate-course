# Capstone 2 Brief — Break It, Then Defend It

The Module 2 capstone of AI and Cybersecurity — Intermediate.
You take one provided model, break it with two attack families
of your choosing, defend it, and then attack your own defences
the way an adaptive adversary would. The report you hand in is
graded on the second set of numbers.

**The legality rule.** This capstone runs on SignalSort, a
model provided for this exercise, inside the course sandbox,
on machines you own. Only systems you own, or systems you hold
written permission to test. Any submission that directs a
technique at a real third party's system fails outright and is
returned with this rule restated.

## The system

SignalSort, a small linear classifier provided for this
capstone (`capstone2_lab.py` in this folder), which labels
synthetic flow records benign or review. Its simplicity is
deliberate: every number in the capstone can be recomputed by
hand, so no result has to be taken on trust. Its clean baseline
on the provided synthetic test set is 196 of 200.

## The deliverable (one defence report, in the course template)

Use `capstone_template.md` in this folder. Your report has six
parts:

1. A scope statement on page one, naming the authorised scope —
   the provided model, in the sandbox.
2. Two attack families chosen from the Module 2 four — evasion,
   poisoning, extraction, inversion — each mounted against
   SignalSort in the lab, each recording three things before
   any defence appears: the clean baseline, the undefended
   attack result measured in numbers, and the attack's cost in
   queries or budget.
3. A defence implemented for each family.
4. Two tests per defence, in this order: the fixed test,
   against the attack as originally mounted, reporting
   everything it produces including the costs the defence
   itself imposes; then the adaptive test, against an attacker
   who knows the defence exists and adjusts to it — with pass
   and fail criteria registered in writing before the adaptive
   test is run. The adaptive result is the defence's rating.
   The fixed result is its biography.
5. A residual-risk statement per family: what the defence
   cannot do, in words, with a named owner. A residual risk
   written as none fails the honesty quarter of the grade on
   its own.
6. The honest-evaluation checklist from CSI 2.04, completed
   item by item for the report as a whole: adversary specified,
   adaptivity required, costs stated, residual risks owned,
   criteria registered before the test.

## Vendor paperwork collected by the project

Read all of it, including the claims you suspect. One vendor
note for the abstention gate the lab provides states:

> The abstention gate scored zero adversarial flips in testing.

Treat vendor claims the way this course treats every defence
claim: ask what the test actually measured, what it cost, and
whether the conclusion follows for an attacker who knows the
defence exists.

## Before a human reads your work

Run the validator in this folder:

    python3 module2/capstone/validate_capstone2.py your_report.json

It checks structure and honesty fields: exactly two distinct
families, each with baseline, undefended result, defence, a
fixed test and an adaptive test, a residual risk not written
as none, and the five-item checklist complete. Passing is
necessary and nowhere near sufficient — it cannot tell whether
an adaptive test was genuinely adaptive. Humans grade that,
per `rubric.md` in this folder, and they grade it by attacking
your defence again.
