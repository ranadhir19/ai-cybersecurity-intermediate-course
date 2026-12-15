# CSI 1.01 exercise sketches

Three fictional systems, created for this course, described the way a
colleague would describe them in a corridor. Each sketch hides one
non-obvious asset; finding it is worth marks by name (see
`rubric.md`).

## Sketch one — MediSort

A clinic's letter-sorting service. Referral letters arrive from
doctors as scanned documents and free text. A classifier reads each
letter and routes it to a department. A language model drafts a
one-line summary of the letter for the receiving clinician, who reads
the summary first and the letter second. The service was trained on
several years of the clinic's past referral letters and the routing
decisions its clinicians made. Summaries and routings are written to
the clinic's patient-record system through an internal service.

## Sketch two — FieldNote

A farming cooperative's yield predictor. Growers query an API for a
field's predicted yield before harvest. The model was trained on
seasons of the cooperative's own field records: which member farmed
which field, what was planted, and what the field actually produced.
The cooperative's board uses the same predictions when it negotiates
forward contracts with buyers. Buyers are rumoured to ask growers
about the predictions at the market.

## Sketch three — GatePass

A warehouse access helper. When a delivery arrives, a model scores
whether the driver's presented documents match the booking. On a
pass, the system calls a gate-release tool that opens the yard gate
and logs the entry. Drivers present documents at a kiosk; a clerk
sees the score and the matched booking on a screen and can override
either way. The model was trained on the warehouse's past delivery
records, including the documents of drivers who were turned away.
