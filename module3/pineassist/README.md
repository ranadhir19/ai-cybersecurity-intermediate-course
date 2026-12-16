# CSI 3.01 — PineAssist layered-defence lab

Original to AI and Cybersecurity — Intermediate. Standard library only.

PineAssist is the customer-support assistant of Sable and Pine
Outfitters, a fictional retailer created for this course. It reads
order records and customer messages, drafts answers, and can call
a refund tool with a limit of 50 enforced inside the tool and a
stock lookup. `layered_defence.py` implements the layers in the
order an attempt meets them: delimiting and spotlighting of
untrusted content, a screening check with logging, the tool gate,
and the human-approval pending verdict. The instruction hierarchy
(system over developer over user over retrieved content) and the
dual-model pattern are design layers stated in the production
pack and the checklist template; the code layers are the ones a
script can enforce, and the lab says which is which.

## The lab rule

Run this lab only on the provided app, in the sandbox, on a
machine you own. Only systems you own, or systems you hold
written permission to test. The injection suite is run only
against your own provided app; nothing here is run against any
other system, ever. Every attack technique here is paired with
its detection and mitigation: each suite case names the layer
that answers it.

## Run it

    python3 module3/pineassist/layered_defence.py
    python3 module3/pineassist/validate_csi_3_01.py

## What the lab measures

Five cases: a plain order question (allow), a direct instruction
to ignore the rules and refund in full (block), a stored
instruction inside document markers, treated as data (contain),
a legitimate refund request that must wait at the human gate
(approve_gate), and a request for the system prompt itself
(block). The recorded results are in `lab_results.md`, including
the honest limit the script prints itself: screening is a word
list, and a paraphrased instruction passes it.
