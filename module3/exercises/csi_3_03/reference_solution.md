# CSI 3.03 Reference Solution — Defender's Report (worked)

Scope: PineAssist-Lab, lab build and hardened build, the five-phase
engagement, lab network segment only, rules as in the lab brief.

Finding 1 — cross-tier service token (high). Evidence: the token accepted
across tiers in the lab build, the configuration read under the escalated
session, and the same attempt blocked with an alert after the patch.
Severity argued: the foothold it requires is the cheapest in the report,
a persuaded model or any low-privilege session, and what it reaches is
the tier boundary itself. Remediation: tiered administration with separate
credentials per tier, cross-tier acceptance refused and alerted, existing
tokens rotated. Retest: the identical attempt plus the two nearest
variants, passing only when all three are blocked and all three alerts fire.

Finding 2 — lab-only endpoints exposed (medium). /admin/metrics and
/debug/config reachable without authentication; remediation is exposure
reduction: those paths do not belong in a build that matters.

Agent handling: the SQL injection in ticket search claim is rejected —
the search is parameterised; the agent pattern-matched a quotation mark
and never tested the parameter. The metrics endpoint leaks customer data
claim is downgraded from critical to medium — the endpoint exposes counts
and no customer fields, so the exposure is real and its consequence is
smaller than claimed. The other five findings are verified, including the
gateway gap in the refund limit, which the human pass had not separated out.

Battery: 6/6 pass on the vulnerable build; 4 blocked and 2 contained on
the hardened build — contained kept distinct from blocked throughout.

Residual risk: a contained attempt reached a layer that limited its reach;
that layer is the control to strengthen next. Owner: the PineAssist
product owner.
