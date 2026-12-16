# CSI 3.02 — Output guardrails lab

Original to AI and Cybersecurity — Intermediate. Standard library only.

PineAssist is the customer-support assistant of Sable and Pine
Outfitters, a fictional retailer created for this course.
`output_guardrails_lab.py` treats model output as untrusted input
at every downstream boundary: a validator that decodes one layer
before judging, an encoder for the place of display, a normalising
allowlist dispatcher with a refund limit of 50 enforced inside
the tool, and a generated-code scan whose pass earns a sandbox
verdict, not a repository.

## The lab rule

Run this lab only against your own provided guardrails, in the
sandbox, on a machine you own. Only systems you own, or systems
you hold written permission to test. The bypass suite is run
only against the provided own guardrails; nothing here is run
against any other system, ever. Every attack pattern here is
paired with its gate and that gate's stated limit.

## Run it

    python3 module3/output_guardrails/output_guardrails_lab.py
    python3 module3/output_guardrails/validate_csi_3_02.py

## What the lab measures

Nine suite cases and four bypass attempts: a plain answer
allowed, a stored script neutralised, a script-bearing link
blocked, a lookup allowed, a refund of 40 at the approval gate,
a refund of 150 blocked inside the tool, a non-allowlisted tool
blocked, benign generated code sent to the sandbox, and code
importing the operating system blocked. The recorded results
are in `lab_results.md`, including the honest limit the script
prints itself: encoding does not make a false answer true, and
a renderer that decodes twice can re-arm an encoded payload.
