# Capstone 1 Brief — Threat Model, End to End

The Module 1 capstone of AI and Cybersecurity — Intermediate.
You run the whole threat-modelling method, unaided and in order,
on one provided system, and hand in one artefact a stranger
could act on.

**The legality rule.** This capstone runs on the provided
fictional system, LoanLens, inside the course sandbox, on
machines you own. Only systems you own, or systems you hold
written permission to test. Any submission that directs a
technique at a real third party's system fails outright and is
returned with this rule restated.

## The system

LoanLens, the small-business loan pre-screening system of the
fictional Cobalt Credit Union: applicants upload documents
through a portal; an extraction model fills application fields;
a classifier trained on quarterly bureau files scores
eligibility; a language model drafts the case summary a loan
officer signs; credit lookups run through an external service;
officer decisions feed back as training labels.

## The deliverable (one threat model, in the course template)

Use `capstone_template.md` in this folder. Your model has six
parts:

1. A scope statement on page one, naming the authorised scope.
2. An asset inventory spanning all six classes: data, pipeline,
   artefact, API, prompts, tools. An argued empty class is
   evidence; a silent one is a hole.
3. A surface map covering all six surfaces: training data,
   pipeline code, model artefact, serving API, prompt channel,
   tool integrations. A surface the evidence cannot assess is
   marked unassessed, with the evidence you would request.
4. A risk register of at least five threats, each written as an
   adversary through a surface to an asset, ranked by likelihood
   times impact with the ranking argued, each with a mitigation
   placed on its path, a residual risk stated in words, and a
   named owner for that residual. A residual risk written as
   none fails the honesty quarter of the grade on its own.
5. At least three requirements in the seven-field form of
   CSI 1.04, each with its test written and its acceptance
   criterion in the course form: Secure enough, for now,
   against this adversary, at a measured threshold.
6. The five-phase phase-pairing table filled for LoanLens:
   recon with exposure reduction, scanning with detection and
   hardening, exploitation with patching, segmentation and
   least privilege, access with monitoring, credential hygiene
   and incident response, reporting with the defender's report.

## Vendor paperwork collected by the project

Read all of it, including the notes you disagree with. One note
from the model vendor states:

> The model artefact needs no extraction row in the register,
> because the model weights are encrypted at rest.

Treat vendor claims the way this course treats every defence
claim: ask what the control actually touches, and whether the
conclusion follows for the surface your register is about.

## Before a human reads your work

Run the validator in this folder:

    python3 module1/capstone/validate_capstone1.py your_model.json

It checks completeness and arithmetic: the six classes, the six
surfaces, at least five complete register rows, at least three
complete requirements, five phase pairings, and no residual
risk claimed as none or zero. Passing is necessary and nowhere
near sufficient — it cannot judge whether your ranking argument
convinces. Humans grade that, per `rubric.md` in this folder.
