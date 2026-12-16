# CSI 2.02 reference solution — one checklist, at the standard

Open this only after marking your own checklist against the rubric.

## Section 1 — Provenance first

Every row of the vendor delivery carries a source marking naming
the labelling batch and its labeller pool, signed by the vendor's
data steward; every scraped row carries its source address, its
licence basis and its scrape date, recorded at collection. Any
row or document whose origin cannot be stated is quarantined by
default — never silently accepted, and never trained on while
unreviewed. The vendor's assurance letter about its process is
filed as context and counts for nothing at this gate: assurance
about a supplier is not provenance for a row.

## Section 2 — Verification, in pipeline order

Every delivered batch is screened before training, in this order:
schema and range validation against the ranges in Appendix A of
the data contract; duplicate and near-duplicate detection across
the batch and against the current training set; label spot-check
of 200 randomly sampled rows by a labeller who did not label the
batch, with disagreement above 4 percent quarantining the batch
for full review; outlier screening against current class centres,
with every quarantined row reviewed by a named reviewer within
five working days and the review outcome logged per row. Accepted
data is re-screened on every ingest, because the class centres
move as the model retrains.

## Section 3 — Rejection criteria, stated in advance

A batch is refused outright when: any row's provenance is forged
or its source marking is missing on more than 1 percent of rows;
the spot-check disagreement rate exceeds 8 percent; or the outlier
rate exceeds 10 percent of the batch. The data steward named in
Section 1 owns every quarantined row until its review is logged.

## Section 4 — The corpus gate

Documents and embeddings enter the retrieval corpus only through
the same gates: unsigned documents do not enter, additions are
reviewed the way code is reviewed, and the corpus is re-screened
on every ingest. Signing proves a document came from the signer;
review remains the control of last resort, because a wrong
document from the right signer passes every provenance check in
the lab.

## Why this checklist passes

- Provenance is per row and per document, with quarantine as the
  stated default — not supplier assurance.
- Verification names its checks in order, its sample (200 rows)
  and its thresholds (4 percent spot-check disagreement).
- Rejection criteria are numbers decided in advance (1, 8 and 10
  percent), with a named owner for quarantined rows.
- The retrieval corpus is governed by the same gates, signing and
  review included, and the checklist never calls screened data
  trusted or clean.
