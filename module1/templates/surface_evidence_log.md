# Surface evidence log — template (CSI 1.02)

One row per confession, keyed to the surface-to-attack map. A
confession you cannot reproduce is an anecdote; every row carries
the request or scan that produced it.

The legality rule: only systems you own, or systems you hold
written permission to test. This log is for the course's provided
demo system or a system you are authorised to defend.

| Surface | What it confessed | Producing request or scan | Defender's fix |
|---|---|---|---|
| training data |  |  |  |
| pipeline code |  |  |  |
| model artefact |  |  |  |
| serving API |  |  |  |
| prompt channel |  |  |  |
| tool integrations |  |  |  |

Notes for the learner:

- Read every line twice: once as an adversary's evidence, once as
  a defender's to-do list.
- Mark a surface "no confession found" only after all three passes
  (reachable, fingerprint, error elicitation) have run against it.
- A surface you could not assess is marked unassessed, with the
  evidence you would request — never guessed.
