# Capstone 1 Threat Model — Template

Copy this file, rename the copy for your submission, and fill
every section. Export the register, requirements and pairing
counts to JSON in the shape of `reference_model.json` so the
validator can check completeness and arithmetic.

**The legality rule.** Only systems you own, or systems you
hold written permission to test. This template is for the
provided fictional system, LoanLens, in the course sandbox.

## 1. Scope statement (page one, always)

- System modelled:
- Authorised scope (provided fictional system, sandbox):
- What is out of scope:
- Date and author:

## 2. Asset inventory (all six classes)

| Class | Assets | What theft or breakage costs |
|---|---|---|
| data | | |
| pipeline | | |
| artefact | | |
| API | | |
| prompts | | |
| tools | | |

If a class is genuinely empty for part of the system, say so
and say why.

## 3. Surface map (all six surfaces)

| Surface | Evidence held | Assessed or unassessed | Evidence to request |
|---|---|---|---|
| training data | | | |
| pipeline code | | | |
| model artefact | | | |
| serving API | | | |
| prompt channel | | | |
| tool integrations | | | |

## 4. Risk register (at least five rows)

Each row: ID, adversary, surface, asset, likelihood (1 to 5),
impact (1 to 5), score (likelihood times impact), mitigation
placed on the path, residual risk in words (never none), and a
named owner. Argue the ranking in a paragraph under the table:
why this order, in words, not only in numbers.

## 5. Requirements (at least three, seven fields each)

Each requirement: ID, register row, adversary, requirement as
observable behaviour, mechanism, test written at the same
sitting, and acceptance criterion opening with the course form:
Secure enough, for now, against ...

## 6. Phase-pairing table (exactly five rows)

| Phase | Defensive counterpart for this system |
|---|---|
| recon | exposure reduction |
| scanning | detection and hardening |
| exploitation | patching, segmentation and least privilege |
| access | monitoring, credential hygiene and incident response |
| reporting | the defender's report |

Fill the right-hand column with what each counterpart concretely
is for the system you modelled — the headings alone are not the
answer.
