# Asset register template — AI and Cybersecurity, Intermediate

Copy this file for each system you inventory. One row per asset.

**The six asset classes, in course order:** data, pipeline, artefact,
API, prompts, tools. If a class has no rows, write an EMPTY CLASS line
under the table and argue, in one sentence, whether the system
genuinely lacks that asset or the description is lying by omission.
For an ML system, a missing prompts row or a missing tools row is
almost always the second one.

**Column rules**

- **Asset** — the thing precisely named ("the referral letters in the
  training store"), never a category ("the model", "the data").
- **Class** — one of the six classes above.
- **Location** — where the asset actually lives. For credentials,
  name where the key lives, never the key itself.
- **What compromise costs** — stated as what an adversary can do or
  learn, concretely. "Financial loss" earns nothing; "the key can
  issue refunds up to its scoped limit without a human in the loop"
  is a cost a risk register can rank.
- **Likeliest adversary** — argued from what the asset is worth and
  to whom: budget, patience and reach. Unnamed "hackers" earn
  nothing. If two adversaries are plausible, carry both, ranked.
- **Verified how** — how you know this row is true (a listing you
  read, a file you opened, a person who confirmed it). A description
  file is a claim, not the truth; this column is where the claim is
  checked.

| Asset | Class | Location | What compromise costs | Likeliest adversary | Verified how |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

The legality rule: inventory systems you own or are authorised to
defend. Only systems you own, or systems you hold written permission
to test.
