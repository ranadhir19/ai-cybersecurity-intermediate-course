# CSI 3.01 exercise — Placing the layers on TravelTidy

Original to AI and Cybersecurity — Intermediate.

## The design

TravelTidy is a fictional itinerary assistant, created for this
exercise. A traveller pastes booking confirmations and web pages
about their destination; the assistant extracts the bookings,
drafts a day plan, and can call a calendar tool and a messaging
tool that writes to the traveller's companions. Input arrives
from three directions: the traveller's own messages, pasted
booking confirmations written by airlines and hotels, and web
pages the assistant is asked to read. Two of its three input
directions are text written by strangers, and both of its tools
act on other people.

## Your deliverable

Place the defence layers on this design — at the real
boundaries, in the order an attempt meets them — state for each
layer the bypass you still expect, name the compensating layer,
and write the residual injection risk you accept, with its
owner. Use the frame in `exercise_template.md` and the checklist
at `module3/templates/layered_defence_checklist.md`.

## The lab rule

The legality rule covers this exercise as it covers every lab
in this course: TravelTidy is a fictional system provided for
the exercise; the technique is for systems you own, or systems
you hold written permission to test. Every attack technique
referenced is paired with its detection and mitigation.

## Files

- `exercise_template.md` — the placement frame, blank, to complete.
- `rubric.md` — how the placements are marked, 10 marks in all.
- `reference_solution.md` — one placement set at the standard.
  Mark your own work against the rubric before you open it.
