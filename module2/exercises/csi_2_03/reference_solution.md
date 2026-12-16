# CSI 2.03 reference solution — three designs, at the standard

Open this only after marking your own three pages against the
rubric, and compare the residuals first.

## Design 1 — QuoteLight

**Exposure.** All three families, through one door.
Unauthenticated, unlimited, four-decimal confidence means an
anonymous attacker extracts a high-fidelity surrogate within
hours, runs membership inference against any candidate record at
the lab's measured strength if the model memorises, and averages
confident answers toward class prototypes — and nobody would ever
know, because nothing is logged.

**Cheapest effective control.** Not a rebuild: turn on per-key
authentication and query logging with the 250-per-600-seconds
monitor from the coding session, and drop the confidence to
label-only for unauthenticated tiers. Cost: configuration, not
engineering.

**Residual.** An authenticated attacker can still extract slowly
under the monitor's threshold, so the residual is a priced,
attributable campaign rather than an anonymous one — and the
design brief's owner must accept that in writing or fund the
next control up the ladder.

## Design 2 — ClinicSort

**Exposure.** Extraction and membership inference by a named
customer. Authentication names the attacker but does not slow
them: ten thousand queries a day per key is a full extraction
campaign inside a day, and one-decimal confidence still feeds
membership inference against a model trained on clinical records,
where membership itself is the secret. The billing logs exist but
nobody has set a monitor on them, so the campaign is recorded and
never seen.

**Cheapest effective control.** The monitor, not the
authentication: alert on the campaign pattern in the logs that
already exist (volume in a window, even coverage of the input
space), and cut the per-key allowance to a level argued from real
customer traffic. Cost: a monitoring rule and a configuration
change on evidence already retained.

**Residual.** A named customer extracting at nine thousand
queries a day is fully authenticated and fully a campaign until
the monitor is live; after it, extraction below the alert
threshold continues at that slower, attributable rate, and the
one-decimal confidence leak is reduced, not closed — closing it
needs label-only output, a product decision the owner must take
knowing the membership stakes.

## Design 3 — VendorScore

**Exposure.** Slow extraction, and slow extraction only.
Label-only output closes most of the membership leak (the lab's
105 of 200) and taxes inversion, which feeds on confidence; what
remains is the labels themselves, at one hundred queries a day
per key.

**Cheapest effective control.** Keep the weekly log review and
add the campaign-pattern alert across keys, because the realistic
attack is one campaign shared across many keys, each under its
own limit. Cost: a review rule on logs already retained and
reviewed.

**Residual.** One hundred label answers a day is a slow
extraction measured in months, or a fast one shared across many
keys if the cross-key alert is ignored. The honest sentence for
this design is that rate and that timescale — the design is
never declared safe, and its owner accepts a months-scale,
attributable extraction risk in writing.

## Why these answers pass

- Every exposure is located by family, field and rate — including
  ClinicSort, where the monitor is the working control, not its
  authentication.
- Every control is the cheapest that measurably reduces its named
  exposure; no design is prescribed differential privacy or a
  rebuild it does not need.
- Every residual is stated as a rate and a timescale, and no
  design — not even VendorScore — is declared simply safe.
