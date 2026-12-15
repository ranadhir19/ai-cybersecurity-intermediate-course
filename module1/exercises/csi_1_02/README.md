# CSI 1.02 exercise — Map LoanLens, unknowns included

## The legality rule

LoanLens is a fictional system provided for this exercise. The
technique is for systems you own, or systems you hold written
permission to test. Every hands-on exercise in this course runs on
free, intentionally vulnerable machines you own or on provided
sandboxed systems.

## The brief: LoanLens

LoanLens is the small-business loan pre-screening system of Cobalt
Credit Union, a fictional lender created for this course.

- Brokers upload an applicant's documents through a portal.
- An extraction model reads the documents and fills the
  application fields.
- A classifier scores eligibility.
- A language model drafts the case summary a loan officer reviews
  and signs.
- Two tools act: a document store, and an external credit-lookup
  service the system queries with an organisation-wide key — one
  key, every branch, no per-case scope.
- Training data arrives quarterly from a partner bureau, as a
  file, accepted on arrival. There is no provenance step.

That is the whole brief — deliberately. Everything the brief does
not say is the exercise's second half.

## Your job

Complete the surface map for LoanLens in `surface_map_template.md`:
all six surfaces (training data, pipeline code, model artefact,
serving API, prompt channel, tool integrations), the attack each
invites, and the first defence for each. Then mark every surface
you cannot yet assess from this brief, and write what evidence you
would need.

Mark your map against `rubric.md` before you open
`reference_solution.md`.
