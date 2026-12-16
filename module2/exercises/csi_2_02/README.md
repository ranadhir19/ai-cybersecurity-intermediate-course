# CSI 2.02 exercise — the data-acceptance checklist

A support organisation is about to buy a labelled ticket dataset
from a vendor and scrape a second one from public sources, both
feeding the next training run of a triage model like TriageTag.
Write the data-acceptance checklist that team signs: the gates
every batch must pass before it may be trained on, in order, with
the rejection criteria stated before the data arrives.

The checklist is graded on whether a stranger could run it on a
real delivery and reach the same accept, quarantine, or reject
decision you would.

## The lab rule

The legality rule covers the exercise as it covers every lab in
this course: only systems you own, or systems you hold written
permission to test. The data in the scenario is data the team is
buying or is licensed to scrape, and the checklist governs systems
and data the team owns or is authorised to use. Every attack
technique in this course is paired with its detection and
mitigation.

## Steps

1. Run `module2/poisoning/poisoning_lab.py` and record the
   screening pipeline's catch and its misses.
2. Fill in `exercise_template.md`, following the frame in
   `module2/templates/data_acceptance_checklist.md`.
3. Mark your checklist against `rubric.md` before you open
   `reference_solution.md`, and compare the rejection criteria
   first.
