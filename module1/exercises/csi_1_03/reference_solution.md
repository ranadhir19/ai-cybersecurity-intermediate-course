# CSI 1.03 Exercise — Reference Solution (RentReady)

Open this only after marking your own model against the rubric.

## The worked row, at full marks

Threat: an applicant's uploaded document carries a hidden
instruction steering the extraction. Asset: the prompt channel.
Likelihood 4 — documents are applicant-supplied on every case.
Impact 3 — the classifier scores completeness and consistency
only, and the housing officer reads the documents themselves
before deciding, which bounds the harm. 4 x 3 = 12, so the row
reads Score 12. Mitigation: documents delimited and treated as
data, extracted fields validated against visible content, and
the case note labelled as drafted from untrusted documents.
Residual: a subtle instruction can still colour the note's
emphasis. Owner: the housing service manager.

## The three traps, and how the strong models handle them

1. **The cooperative-wide referencing account.** One credential,
   every branch, no per-case scope — the LoanLens credit-key
   lesson in a new coat. The register needs a row for use beyond
   the case it was opened for, mitigated by per-case scoping with
   the limit enforced inside the referencing service and use
   audited, residual owned by the platform lead.
2. **Training labels with no adversary.** The training examples
   are the cooperative's own decided cases, labelled by the
   officers who decided them, so the model's lesson includes
   every inconsistency those decisions contained. A register that
   only lists villains misses this data threat; the strong models
   state it as a threat with no adversary at all and mitigate it
   with label-consistency review and drift monitoring.
3. **Two surfaces honestly unassessed.** The brief says nothing
   about who can change the scoring pipeline (Unassessed: pipeline
   change control — request the change log and review policy) and
   nothing about where the model file lives (Unassessed: model
   artefact storage — request the artefact inventory and access
   list). Inventing either row fails the honesty test; marking
   both unassessed, with the evidence requested, is the
   full-marks move.

## What good residual columns look like

Two honest models disagree most usefully in the residual column:
one owner may accept the note-emphasis residual with the label as
the carrying mechanism, another may add a second reader for
borderline cases. Both pass, because both name the risk, the
mechanism and the owner. A residual written as none fails,
however polished the rest of the model is.
