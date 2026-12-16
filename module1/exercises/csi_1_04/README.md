# CSI 1.04 Exercise — Five Abuse Cases for InvoiceLens

**The legality rule.** InvoiceLens is a fictional system provided for
this exercise. The technique is for systems you own, or systems you
hold written permission to test. Every hands-on exercise in this
course runs on free, intentionally vulnerable machines you own or on
provided sandboxed systems. Nothing here is instruction for attacking
third parties.

## The brief — InvoiceLens

InvoiceLens is the supplier-invoice processing system of the
fictional Northfield Freight Cooperative.

Suppliers email or upload invoices to the cooperative. An extraction
model reads each invoice and fills the ledger fields: supplier,
amount, bank details, due date. A classifier flags duplicates and
amounts that break the pattern of that supplier's history. A language
model drafts the payment summary a finance officer reviews and
approves. On approval, the system calls the cooperative's accounting
service — with one cooperative-wide credential — and schedules the
payment.

Its training examples are the cooperative's own past invoices,
labelled paid or queried by the officers who handled them.

Everything the brief does not say is part of the exercise. The brief
does not say who can read the payment summaries, and it does not say
how long extracted invoices are kept. Mark what you cannot assess as
unassessed, with the evidence you would request — inventing answers
fails the honesty test this course grades hardest.

## Your task

Write **five abuse cases** for InvoiceLens. Each abuse case is the
dark twin of one of the brief's use cases: same actor shape, same
system, opposite intent. For each one, record:

1. the honest use case it twins;
2. the adversary, with budget and motive;
3. the surface it crosses;
4. the asset it reaches for;
5. the requirement that answers it, in the full seven-field form
   (ID, register row, adversary, requirement, mechanism, test,
   acceptance criterion in the course form: "Secure enough, for now,
   against …").

Use `exercise_template.md` in this folder. Mark your five against
`rubric.md` before you open `reference_solution.md`, and compare the
acceptance criteria first — that is where two honest packs disagree
most usefully, because thresholds are decisions, not facts.
