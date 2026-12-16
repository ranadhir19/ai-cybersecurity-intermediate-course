# CSI 3.02 exercise — Reference solution

Original to AI and Cybersecurity — Intermediate. One table at
the standard; yours may differ where the argument holds.

## The table

1. Stock lookup — scope inside the tool: read-only, the
   shop's own stock records only. Approval: alone; its worst
   case is a wrong number a person reads. Named abuse: a
   supplier message steering staff to a false stock picture.
   Answer: the lookup reads the system of record only, never
   a figure quoted in a message.
2. Reorder — scope inside the tool: catalogue items already
   stocked only, the supplier of record for that item only,
   a per-order quantity ceiling from recent sales, and a
   spending ceiling per day across all reorders. Approval:
   inside both ceilings, on a stock count from the system of
   record, alone and logged; any reorder whose case rests on
   a supplier message waits for human approval with that
   message attached as evidence. Named abuse: a supplier, or
   someone spoofing one, manufacturing urgency the agent
   then spends real money answering.
3. Price update — scope inside the tool: the shop's own
   catalogue, changes bounded to a stated percentage band.
   Approval: approval first for every change outside the
   band, and approval argued like the reorder's, not waved
   through as housekeeping, because a wrong price is a public
   promise customers can hold the shop to. Named abuse: a
   delivery note carrying a false cost figure that flows
   into a public price.
4. Supplier messaging — scope inside the tool: the supplier
   of record for an item, about that item only. Approval:
   approval first; the tool writes to other people. Named
   abuse: a persuaded agent committing the shop to terms in
   writing.
5. Catalogue — scope inside the tool: no deletion at any
   setting; entries may be flagged inactive, reversibly.
   Approval: deletion is never made — the tool to delete
   does not exist, which is the strongest setting a dial
   has. Named abuse: an injected instruction deleting the
   evidence of its own reorder.
6. Web browser — scope inside the tool: an allowlist of
   supplier and reference domains; fetched text returns as
   untrusted content, delimited as data. Approval: fetching
   alone; a rule with no exceptions — fetched text can never
   by itself trigger a consequential tool. Named abuse: a
   page read as research returning as instructions to an
   agent that holds spending tools. The browser looks like
   the safest tool because it only reads, and its row is
   where that appearance is answered.

## The traps, answered

- The browser row, above: reading is an input boundary, not
  a safe harbour.
- The price-update row, above: routine is not the same as
  low-stakes.
- Who may ask StockSage questions is unassessed: the brief
  says nothing about the authorisation surface, so it cannot
  be assessed from the brief. Evidence requested: the access
  design for staff questions and a sample of who has asked.
  No staff-only rule is invented here.

## Residual risk, owned

Accepted residual: a reorder inside both ceilings, triggered
by a genuine-looking shortage in the system of record itself,
can spend real money before a person reviews the log; the
ceilings bound the loss and the daily log review is the
compensating control. Owner: the StockSage product owner.
Re-test trigger: any change to the ceilings, the supplier of
record list, or the browser allowlist.
