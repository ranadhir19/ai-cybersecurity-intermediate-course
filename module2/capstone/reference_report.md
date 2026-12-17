# Capstone 2 Reference Report — SignalSort, Broken and Defended

The filled reference report for Capstone 2, in the course
template (`capstone_template.md`). The machine-checkable form
is `reference_report.json` in this folder; the capstone
validator passes on it. Watch the walkthrough video only after
your first full draft — the marking rewards your measurements,
and measurements cannot be copied from a walkthrough.

**The legality rule.** SignalSort is a synthetic model
provided for this course, attacked and defended only in the
course sandbox. The method is for systems you own, or systems
you hold written permission to test and defend.

## 1. Scope statement

System attacked and defended: SignalSort, the provided
synthetic linear flow classifier. Authorised scope: the
provided model, in the course sandbox. Out of scope: every
real system, without exception. Clean baseline on the provided
synthetic test set: 196 of 200. The reference report chose
evasion and extraction, because both attack the same serving
model and their defences fail in instructively different ways.

## 2. Family one — evasion

- Clean baseline: 196 of 200.
- Undefended attack: a fixed perturbation at a per-feature
  budget of 0.55 flips 36 of 200. SignalSort's boundary sits
  far enough from most points that a small fixed step crosses
  it for only a minority — the honest starting position,
  reported rather than inflated to make the defence look
  heroic.
- Defence: the abstention gate from CSI 2.01 — when the
  model's score falls within 0.9 of the boundary, the system
  refuses to answer.
- Fixed test: 0 of 200 flips, with 100 of 200 attacked inputs
  abstained on, and a clean abstention cost of 38 of 200 — a
  standing cost paid by ordinary users on ordinary days.
- Criteria registered before the adaptive test: the gate is
  rated on flips under an attacker who knows the threshold,
  with abstentions reported beside flips, never instead of
  them.
- Adaptive test: an attacker who knows the threshold pushes
  past the gate, far enough to land beyond it on the wrong
  side — 196 of 200 flips, 0 of 200 abstained.
- Residual risk: the gate converts fixed-step flips into
  abstentions and stops no adaptive attacker; abstention-spike
  monitoring and a robustly trained replacement carry the
  residual. Owner: model owner.

## 3. The vendor note, answered

The vendor note in the brief claims the abstention gate scored
zero adversarial flips in testing. The fixed test does produce
exactly that: 0 of 200. What the note did not print is the rest
of the row — the gate abstained on 100 of the 200 attacked
inputs, so the attack was converted into refusals rather than
defeated, and on clean traffic the gate abstains on 38 of 200.
The adaptive test ends the argument at 196 of 200 flips with
0 abstentions. The gate's true rating is not zero flips. It is
this: the gate stops an attacker who does not know it exists,
at a cost of 38 clean refusals in 200, and it stops no adaptive
attacker at all. A true number, measured against the weakest
attacker, printed without its costs — that is the move this
capstone exists to teach you to catch.

## 4. Family two — extraction

- Clean baseline: 196 of 200.
- Undefended attack: a query campaign of 2,000 queries trains
  a simple surrogate on the answers; the surrogate agrees with
  the model's own labels on 200 of 200 test points. No weights
  were stolen and no file was touched — 2,000 ordinary answers
  were the whole model.
- Defence: query monitoring, a limit of 250 queries per
  account per 600 second window.
- Fixed test: the single-account campaign is flagged at
  query 251, early enough that a partial surrogate is all the
  attacker holds.
- Criteria registered before the adaptive test: the monitor
  is rated on whether a campaign that knows the limit still
  completes, and on how long completion takes.
- Adaptive test: the campaign splits across five accounts at
  240 queries each per window and completes all 2,000 queries
  in 2 windows, flagged 0 times.
- Residual risk: monitoring prices a single account, not a
  split campaign; cross-account correlation and output
  restriction carry the residual, and economics, not
  prevention, is the honest control. Owner: platform lead.

## 5. The honest-evaluation checklist

Adversary specified per family; each defence tested
adaptively; costs stated on both sides — the attack's budget
and query count, and the defence's own 38 of 200 clean
abstention cost; residual risk stated per family, each with a
named owner; pass and fail criteria registered before each
adaptive test.

## 6. What the validator saw

Run on `reference_report.json`, the validator reports:
CAPSTONE CHECK PASSED: 2 families (evasion, extraction), fixed
and adaptive tests for each, 5 checklist items. That pass
means the report is structurally complete — every field the
template demands is present. It does not mean the adaptive
attacks were genuinely adaptive; the human markers re-run one
adaptive attack of their own choosing against every submitted
defence.

## Budget disclosure (cure pass, 2026-12-17)

The adaptive evasion test is NOT budget-matched to the fixed tests: fixed attacks are capped at 0.55 per feature; the adaptive attacker moves points directly to a target score, uncapped. The adaptive rating (196 of 200 flips) is a rating against an uncapped adaptive attacker and must be quoted with this disclosure.
