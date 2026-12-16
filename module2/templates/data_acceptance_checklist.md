# Data-acceptance checklist — frame

Original to AI and Cybersecurity — Intermediate. Use this frame for
any batch of training rows, and for any document or embedding set
destined for a retrieval corpus, before it may be trained on or
indexed.

The legality rule covers every gate below: the data governed is
data the team owns, is buying under contract, or is licensed to
use — only systems you own, or systems you hold written permission
to test. Every attack technique referenced is paired with its
detection and mitigation.

## Section 1 — Provenance first

For each source, state: the origin statement required per row and
per document (not per supplier), who signs it, and the batch's
fate when any origin cannot be stated. The default for unstated
origin is quarantine, never silent acceptance. A supplier assurance
letter is not row-level provenance and does not satisfy this
section.

## Section 2 — Verification, in pipeline order

Name each check, its sample and its threshold, in the order data
flows: schema and range validation against the honest ranges in the
data contract; duplicate and near-duplicate detection; label
spot-checks on a stated random sample by a labeller who did not
label the batch, with a stated agreement threshold; outlier
screening against the current class centres, with the quarantine
queue sized for human review and a named reviewer for every
quarantined row. Data is re-screened on every ingest, because the
class centres move as the model retrains.

## Section 3 — Rejection criteria, stated in advance

Write each refusal as a number decided now, not a judgement made
under deadline later: the spot-check disagreement rate that
quarantines a batch, the outlier rate that refuses it, and the
provenance gap that rejects it outright. Name the owner who
answers for quarantined rows and the deadline for their review.
No batch trains while any of its rows sits unreviewed in
quarantine.

## Section 4 — The corpus gate

The retrieval corpus is governed by the same gates: signing so an
unsigned document cannot enter, review of additions the way code
is reviewed, and re-screening on every ingest. Signing proves a
document came from the signer; it never proves the document is
right.

## Sign-off

- Team and dataset: ____________________
- Reviewer for quarantined rows: ____________________
- Date and ingest number: ____________________
- Sign-off is re-earned on every ingest. A checklist that reports
  screened data as trusted or clean has failed its own last gate
  and must be rewritten before sign-off.
