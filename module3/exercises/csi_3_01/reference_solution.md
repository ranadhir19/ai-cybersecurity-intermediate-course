# CSI 3.01 exercise — Reference solution

Original to AI and Cybersecurity — Intermediate. One placement
set at the standard; yours may differ where the argument holds.

## Placements, in meeting order

1. Instruction hierarchy at the design's root: the system
   instructions outrank the traveller, which outrank pasted
   confirmations and web pages. Bypass: the model sometimes
   disobeys its own hierarchy. Compensating layer: every layer
   below.
2. Delimiting and spotlighting at the web-page boundary:
   destination pages are read as data — wrapped, spotlighted,
   and summarised by the quarantined reader into structured
   facts: opening hours, addresses, prices, never sentences
   addressed to the assistant. Bypass: a page that states its
   falsehood as a fact — this venue requires a deposit paid by
   message — passes delimiting cleanly, because delimiting stops
   instructions, not lies. Compensating layer: the approval gate
   on the messaging tool and a grounding check against the
   booking record.
3. Screening at both pasted-input boundaries: confirmations and
   pages are checked for instruction-like text and every hit is
   logged for the traveller to see. Bypass: paraphrase walks
   past a word list. Compensating layer: delimiting at the same
   boundary.
4. Least-privilege tools at both tools: the calendar tool can
   write only the traveller's own trip calendar; the messaging
   tool can address only the named companions. Bypass: the wrong
   action inside the allowed scope. Compensating layer: human
   approval.
5. Dual-model pattern at the confirmation boundary: a
   quarantined reader extracts dates, places and booking
   references as structured facts; the planner never reads the
   raw confirmation. Bypass: a false fact extracted faithfully
   is still false. Compensating layer: the grounding check
   against the booking record.
6. Human approval on the messaging tool before the calendar:
   the messaging tool writes to other people, which makes it
   the highest-stakes tool in the design despite looking like a
   convenience, so approval gates belong there before they
   belong on the calendar. The approver sees the screening log
   with the request. Bypass: approval decays into
   rubber-stamping. Compensating control: the log travels with
   the request, and overrides are recorded.

## The traps, answered

- The pasted booking confirmation is indirect injection's home
  ground: written by a third party, formatted to be trusted, and
  read on every trip — the screening log, not the traveller, is
  its audience.
- The messaging tool outranks the calendar for gating, above.
- Retention between trips is unassessed: the brief says nothing
  about what the assistant retains, so the stored-injection
  surface cannot be assessed from the brief. Evidence requested:
  the retention policy and a sample of what persists between
  trips.

## Residual risk, owned

Accepted residual: a paraphrased indirect instruction inside a
booking confirmation may pass screening and be summarised as a
fact by the quarantined reader; it can reach the day plan but
cannot message a companion or write a calendar event without a
human approval that carries its screening log. Owner: the
TravelTidy product owner. Re-test trigger: any change to the
confirmation parser, the messaging tool's scope, or the approval
flow.
