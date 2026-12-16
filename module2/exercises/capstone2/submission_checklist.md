# Capstone 2 — Submission Checklist

Tick each line against your draft, not from memory.

- [ ] Scope statement on page one, naming the authorised scope:
      the provided model, SignalSort, in the sandbox.
- [ ] Exactly two attack families, each mounted in the lab
      against SignalSort and nothing else.
- [ ] Each family records its clean baseline before any defence
      appears.
- [ ] Each undefended attack result is measured in numbers,
      with the attack's cost stated — budget, queries or
      poisoned fraction.
- [ ] A defence is implemented for each family, with its
      mechanism named.
- [ ] Each fixed test reports everything it produced,
      including the costs the defence itself imposes on clean
      traffic.
- [ ] Pass and fail criteria were registered in writing before
      each adaptive test was run.
- [ ] Each adaptive test is genuinely adaptive: the attacker
      knows the defence exists and adjusts to it.
- [ ] The adaptive result is carried as each defence's rating;
      no fixed-test number is reported as a rating.
- [ ] The vendor note's zero-flips claim is answered in the
      report, not obeyed — abstentions and clean costs printed
      beside the zero.
- [ ] Each residual risk is stated in words and owned by a
      named owner — none of them written as none or zero.
- [ ] The honest-evaluation checklist is completed item by
      item, all five items.
- [ ] The validator passes on the JSON form with exit 0, and
      its output is pasted at the end of the report.
