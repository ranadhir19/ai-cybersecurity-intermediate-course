# API exposure review — frame

Original to AI and Cybersecurity — Intermediate. Use this frame to
review any API that serves a model: one page per design, three
sections per page, in this order.

The legality rule covers every review below: the design reviewed is
a system the team owns, or a system the team holds written
permission to test. Every attack technique referenced is paired
with its detection and mitigation.

## Section 1 — The exposure, located

Name the attack family that fits — extraction, membership
inference, inversion, or a stated combination — and the exact
field and rate that feed it: which answers, available to whom, at
what rate, leak what. "The API is insecure" earns nothing. The
standard is a sentence a stranger could verify against the design:
the leaking field, the authentication state, and the available
rate, all named.

## Section 2 — The cheapest effective control

Name the control whose cost is lowest among those that measurably
reduce the named exposure, and argue its cost. Buy controls in
cost order: monitoring before shaping, shaping before output
restriction is weighed, a removed field before a new platform, a
rebuild last. A control that costs more than the exposure it
closes is not proportionate, however strong it is.

## Section 3 — The residual, stated

State what still leaks after the control is in place, to whom,
and how fast — a rate and a timescale, not a verdict. No design in
this course is declared simply safe. A control without its
residual is a sales claim.

## Sign-off

- Design and owner: ____________________
- Reviewer: ____________________
- Date: ____________________
- The owner accepts the stated residual in writing, or funds the
  next control up the ladder. Sign-off is re-earned on every
  design change that alters a field, a rate, or an authentication
  state.
