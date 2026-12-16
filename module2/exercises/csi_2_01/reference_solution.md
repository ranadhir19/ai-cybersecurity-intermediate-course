# CSI 2.01 reference solution — one paragraph, at the standard

Open this only after marking your own paragraph against the rubric.

> Against the budgeted walk of the coding session, at a per-feature
> budget of 0.55, 50 of 200 adversarial inputs still flip the
> defended Signpost model, and an attacker who aims at the
> quantisation grid rather than the original boundary should be
> expected to do better; that attack has not been run yet, and this
> paragraph does not claim a rate for it. The abstention band
> converts most flips into hand-offs, so the production signal to
> watch is the abstention rate itself: a sustained rise in
> abstentions on live traffic means someone is walking inputs toward
> the boundary, and the response is to capture the abstained inputs
> for review before any threshold is changed. The clean abstention
> cost was zero on the synthetic set, whose clean examples sit far
> from the boundary by construction; on live data the cost must be
> re-measured before the threshold is trusted. This statement
> expires when the model is retrained, when the grid or the margin
> threshold changes, or when a grid-aware attack is first measured.

## Why this paragraph passes

- Sentence 1 names the surviving attack with its budget (0.55 per
  feature) and its measured rate (50 of 200).
- Sentence 2 names the grid-aware attacker as the known limit and
  states that attack as untested, with no rate claimed.
- Sentence 3 names a real signal (the abstention rate), what a
  sustained rise means, and the action it triggers (capture the
  abstained inputs for review before any threshold is changed).
- Sentence 4 names three re-test triggers: retraining, a grid or
  margin threshold change, and the first grid-aware measurement.
- It never says the model is secure, and it never promotes the
  synthetic set's zero clean abstention cost into a production
  promise.
