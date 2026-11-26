# Page templates

Every page opens with an italic status line: what the page is, its state ("Draft for review", "Proposal for client confirmation"), the date, and the tickets or checklist items it serves, each with a short title. A table-of-contents macro follows.

Pick the type that matches what the page asks of its reader.

## Spec or proposal page

The reader confirms or amends decisions before work starts. Worked example: the Phase 1 build spec (combined alarms and dashboard views).

1. **Why this matters.** The problem today in two or three sentences, with one measured number, then a Today and After table.
2. **Decisions requested.** Table: #, decision, EGW proposal, an empty response column for the reader.
3. **One section per decision.** Lead with the proposal, then the reason, then what happens if the reader chooses otherwise. Use a comparison table when two or more options or items share the same attributes.
4. **Who is affected or acts,** where the work changes notifications, access or ownership.
5. **Not covered by this page.** Build detail, later phases, sibling tickets, data limits.
6. **How the facts on this page were checked.** Table: fact, status (verified, assumed, proposal), how.

## Findings or research page

The reader learns what was found and what is recommended next.

1. **Summary.** The answer first: what was found and the recommendation, in a short paragraph.
2. **Context.** The question asked and why, with the scope of what was examined.
3. **Findings.** One subsection per finding: what is true, the evidence (named resource, number, source), and why it matters.
4. **Options and EGW leaning,** where a choice follows from the findings.
5. **Next steps,** each with an owner organisation and a ticket where one exists. Unapproved work shows "requires approval" and its ticket, with no hours or size.
6. **How the facts on this page were checked.**

## Status page

The reader sees where each piece of work stands.

1. **Where we are** (GPS intro): one paragraph on overall position, what moved since last time, and anything that needs the reader.
2. **Pillars, then parent items, then child items.** Each item has a status in plain words ("in review", "merged", "verified on stage"), its ticket with a short title, and the next step.
3. **Needs input,** only for decisions that block work. Heads-ups and logistics go under next steps.
4. **How the facts on this page were checked,** where statuses were read from live systems.
