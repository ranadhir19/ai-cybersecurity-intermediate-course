# CSI 2.03 exercise — three API designs, three exposures

Three API designs, each serving a model to somebody, each
described in one paragraph below. For each design, write two
things: the extraction and inversion exposure, located precisely —
which answers, available to whom, at what rate, leak what — and
the cheapest control that actually reduces that exposure, with
the residual risk stated after the control is in place.

Your work is graded on whether the exposure you name is the
exposure the design actually has — not the scariest one, and not
the vaguest one.

## The three designs

- **QuoteLight.** A public pricing model behind an unauthenticated
  endpoint that returns a label and a confidence to four decimal
  places, with no rate limit and no query logging beyond a server
  counter nobody reads.
- **ClinicSort.** An authenticated clinical-triage API, keys per
  customer, confidence rounded to one decimal place, a generous
  allowance of ten thousand queries a day per key, full logs
  retained for billing.
- **VendorScore.** A label-only scoring API, authenticated, one
  hundred queries a day per key, logs retained and reviewed
  weekly.

## The lab rule

The legality rule covers the exercise as it covers every lab in
this course: only systems you own, or systems you hold written
permission to test. The designs are fictional systems provided for
analysis, and the analysis method is one you apply to systems you
own or are authorised to assess. Every attack technique in this
course is paired with its detection and mitigation.

## Steps

1. Run `module2/extraction_inversion/extraction_inversion_lab.py`
   and record the campaign economics, the monitor firing, and the
   membership leak with and without confidence.
2. Fill in `exercise_template.md`, following the frame in
   `module2/templates/api_exposure_review.md` — one page per
   design.
3. Mark your three pages against `rubric.md` before you open
   `reference_solution.md`, and compare the residuals first.
