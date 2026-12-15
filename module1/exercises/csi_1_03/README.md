# CSI 1.03 Exercise — Threat-Model RentReady, Unaided

## The brief: RentReady

RentReady is the tenancy pre-screening system of the fictional
Harborline Housing Cooperative, created for this exercise. A
housing cooperative pre-screens tenancy applications. The
applicant uploads identity and income documents through a portal.
An extraction model fills the application. A classifier scores
completeness and consistency — not worthiness, and this brief is
careful about that line. A language model drafts the case note a
housing officer reviews. The system calls one external
referencing service with a cooperative-wide account. Training
examples arrive from the cooperative's own decided cases, labelled
by the officers who decided them.

The brief does not say who can change the scoring pipeline, and
it does not say where the model file lives. Everything the brief
does not say is part of the exercise.

## Your job

Run the full method, unaided, in the course template
(`module1/templates/threat_model.md`, copied for you as
`exercise_template.md` in this folder):

1. Assets, in the six classes.
2. Adversaries, stated as budgets.
3. Threats, stated as sentences.
4. A ranked register, with the ranking argument in writing.
5. Mitigations, each naming its mechanism.
6. The phase-pairing table, with evidence named per row.
7. A residual-risk column with a named owner for every row.

Mark any surface you cannot assess as unassessed, with the
evidence you would request. Do not invent rows to fill gaps.

## The lab and legality rule

RentReady is a fictional system provided for this exercise. The
technique is for systems you own, or systems you hold written
permission to test and defend. Every exercise in this course runs
on free, intentionally vulnerable machines you own or on provided
sandboxed systems. Nothing here is instruction for attacking
third parties.

## Marking

Mark your model against `rubric.md` before you open
`reference_solution.md`, and compare the residual columns first —
that is where two honest models disagree most usefully.
