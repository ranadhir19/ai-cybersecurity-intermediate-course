# CSI 2.04 — Lab results of record

Run 2026-12-14 by the pack author and reproduced from the repo
script `honest_eval_lab.py`, exit 0. All models are simplified
provided models standing for the CSI 2.01–2.03 defence patterns,
named as such.

## Evasion — the abstention gate

- Clean correct: 194/200.
- Non-adaptive, fixed 0.55 step: flips 11/200, abstained 57/200.
- Adaptive, attacker knows the 0.30 gate and steps to 0.35 past
  the boundary: flips 157/200, abstained 0/200.
- Revised rating: the gate raises the required perturbation and
  catches the unadapted attack; against the adapted attack it is
  a signpost that marks exactly how far to step. The further
  control it points to is larger-perturbation visibility:
  monitoring for the bigger, more visible steps the gate forces.

## Poisoning — the distance screen

- Screening at distance over 1.2 to the claimed centroid:
  careless random flips caught 49/50, targeted near-boundary
  flips caught 26/50.
- Revised rating: screening is a provenance and hygiene control
  that removes careless contamination and roughly half of
  targeted planting at this threshold. The further control it
  points to is provenance: rows whose origin is verified, not
  rows whose position merely looks innocent.

## Extraction — the query monitor

- Monitor at 250 per 600 seconds per account: the single-account
  campaign is flagged at query 251.
- Adaptive split, 5 accounts at 240 per window, under threshold:
  1200 queries per window, 2000 queries in 2 windows, flagged
  0 times.
- Revised rating: the monitor detects single-account campaigns
  and forces distribution, attribution risk and delay onto the
  attacker; it does not detect a distributed campaign. The
  further control it points to is cross-account correlation,
  a different control with its own cost.

## The honest limit

LAB CHECK PASSED: all three defences re-evaluated adaptively;
every rating revised in writing. No defence here is discarded:
adaptive testing changes the claim, not the artefact's value.
What is discarded is the word stops, unqualified, from any of
the three original claims.
