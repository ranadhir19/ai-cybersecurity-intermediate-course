# CSI 3.04 Reference Solution — Human-in-the-Loop Rules (worked)

Closure category, worked in full. May close alone: alerts with zero
ensemble votes and low confidence, only in the categories the corpus
actually covered, sampled by a human every shift at a stated rate,
with any sampled disagreement suspending auto-close for that category
until re-measured. The rule is traced to the 62 auto-close candidates
with 0 true incidents among them — and to the warning attached to
that zero: the corpus is synthetic, its ground truth is known because
the lab generated it, and a flattering zero on synthetic data argues
for a narrow, sampled, reversible rule, never a broad permanent one.
The sampling and suspension condition is therefore part of the rule
itself, written in advance, not a review habit.

May only recommend: anything a detector disagreed on (69 routed
disagreements are where the errors live), anything the summariser
drafted a summary for, and every agent proposal in a consequential
class. The summary rule is traced to the slip: 40 summaries, 6
unsupported claims, verification caught 5 and 1 slipped — a measured
leak of 1 in 40 signed summaries, so signing is against the evidence
panel, never against the prose, and no summary is exempt.

May never close: any alert touching an irreversible action; any
incident whose summary contains a claim verification flagged; and
any alert carrying text that attempted to instruct the agent — an
attempted injection is itself an incident, and closing it
automatically would file the attack as noise.

Agent-specific rules. Its inputs are untrusted inputs, including the
alert that summoned it: an investigation whose evidence includes an
instruction-like payload is escalated as a possible attack on the
pipeline itself (3 of 12 lab alerts carried one, all 3 blocked). Its
tools stay at a read-and-propose ceiling: the 2 gated calls in the
lab are the ceiling, not the floor, and adding a tool means
re-running the agent threat model, not editing a configuration line.
Its proposals stay proposals in the consequential classes — traced
to the human's 2 overrides in 12 investigations, a rate that says
the gate is load-bearing. Its audit trail (59 entries in the lab) is
reviewed on the same audit review cadence as the auto-close sample,
because entries nobody reads are a log, not a control. Its summaries
carry no fluency exemption: the agent writes the most convincing
prose in the pipeline, which is a reason for more verification,
not less.

Unassessed: alert categories absent from the synthetic corpus, and
any deployment whose live error rates have not yet been measured,
are marked unassessed; the lab's rates do not transfer by assertion.

Residual risk: on live data the auto-close zero and the 1-in-40 slip
rate will both move, and the rules must be re-measured before they
are widened. Owner: the SOC lead for the Northfield pipeline.
