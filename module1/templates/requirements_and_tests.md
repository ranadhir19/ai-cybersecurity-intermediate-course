# Requirement-and-Test Template — CSI 1.04

Original to the AI and Cybersecurity — Intermediate course. Use this
template to convert a ranked risk register into requirements an
engineer can build, tests a team can run, and acceptance criteria a
named human can sign.

**The legality rule.** This method is taught for systems you own, or
systems you hold written permission to test and defend. Every
hands-on exercise in this course runs on free, intentionally
vulnerable machines you own or on provided sandboxed systems. Nothing
here is instruction for attacking third parties.

## Section 1 — The system and its register

Name the system, its owner organisation, and the register this pack
converts. Carry the register rows over without paraphrase — a pack
built on a paraphrase drifts from the model it claims to convert.
Record each row's ID, threat sentence, likelihood, impact and score.

## Section 2 — The requirements

One seven-field block per register row, in register order, so the
pack's order is the register's argument about priority. A requirement
carries all seven fields or it is not a requirement yet — it is a
wish with a number on it:

1. **ID** — so people can argue about it by name (for example REQ-1).
2. **Register row** — the row it closes, with its score.
3. **Adversary** — a named adversary with a budget and a motive,
   never "hackers". Written before the requirement, because a
   requirement composed before its adversary is composed against
   nobody.
4. **Requirement** — the observable behaviour of the system, in a
   sentence a test can check.
5. **Mechanism** — the named machinery that delivers the behaviour.
   A requirement without a mechanism is a wish.
6. **Test** — written at the same sitting as the requirement, not
   bolted on in the week before release. The test must survive the
   read: could a stranger test this?
7. **Acceptance criterion** — in the course form: "Secure enough,
   for now, against [the named adversary]: [the measured threshold
   the test must reach]."

### Requirement block (copy per row)

- **ID:** REQ-n
- **Register row:** Rn — threat sentence (likelihood × impact = score)
- **Adversary:** name, budget, motive
- **Requirement:** observable behaviour
- **Mechanism:** named machinery
- **Test:** the test, its suite, and what it counts
- **Acceptance:** Secure enough, for now, against … : threshold

## Section 3 — The abuse-case index

Every abuse case written for the system, each pointing at the
requirement that answers it. An abuse case is the dark twin of a use
case: same actor shape, same system, opposite intent. Each entry
names its adversary, the surface it crosses, and the asset it reaches
for. An abuse case pointing at no requirement is listed as an **open
hole**, in the open, where a reviewer will trip over it.

| Abuse case | Adversary | Surface crossed | Asset reached for | Answered by |
|---|---|---|---|---|
| AC-1 | | | | REQ-n or OPEN HOLE |

## Section 4 — The sign-off block

Per requirement: the named human who signs, the threshold measured,
the adversary accepted against, and the date after which the claim
must be re-earned. "Secure enough" is a decision, not a measurement —
the measurement is the threshold underneath it. "For now" is honest,
because adversaries adapt and suites age.

| Requirement | Signed by (named human) | Threshold measured | Adversary | Re-earn date |
|---|---|---|---|---|
| REQ-1 | | | | |
