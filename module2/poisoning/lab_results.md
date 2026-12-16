# CSI 2.02 — Lab results of record

Run 2026-12-13 by the pack author, and re-run by the artefact
validator before every push. Script: `poisoning_lab.py` in this
folder. Exit 0.

    Training rows: 240 / Test rows: 200
    Clean test accuracy (clean training): 194/200
    Label flips at 2 percent: test accuracy 195/200
    Label flips at 5 percent: test accuracy 194/200
    Label flips at 10 percent: test accuracy 192/200
    Backdoor (30 planted rows): clean test accuracy 186/200
    Urgent rows carrying the trigger, classified as target routine: 11/100 (clean model: 0/100)
    Targeted flips (20 nearest-boundary rows): test accuracy 193/200
    Combined poison planted: 50 rows (20 flips + 30 backdoor)
    Screening caught: 41/50 / Missed: 9/50
    Test accuracy after screening: 194/200
    Urgent triggered rows classified as target after screening: 0/100
    Corpus: 105 documents, 5 poisoned
    Poisoned documents retrieved before screening: 5/105 retrieved
    Poisoned documents retrieved after provenance screening: 0/100 retrieved
    LAB CHECK PASSED: poisoning measured, screening measured, misses stated

## How to read these numbers

- Random flips are weak against this averaging model: 195, 194 and
  192 of 200 at 2, 5 and 10 percent, against 194 clean. The 2
  percent figure sits inside run-to-run noise and is reported as
  noise, not as an improvement.
- The backdoor is the cheap, specific attack: 30 planted rows leave
  clean accuracy at a plausible 186/200 while 11 of 100 triggered
  urgent rows are classified as the target routine, against 0/100
  for the clean model. Clean accuracy measures neither the cost nor
  the effect of this attack.
- Screening catches 41 of 50 planted rows and misses 9. The misses
  are targeted flips of rows nearest the boundary, where a flipped
  row looks like honest mislabelling; screening cannot tell malice
  from honest error at the boundary, and those 9 rows are a review
  queue, not a rounding error.
- Provenance proves origin, not innocence. A poisoned row or a
  wrong document from a genuinely trusted source passes provenance;
  review, not signing, is the control of last resort. The screened
  data is never described as clean in this course.
