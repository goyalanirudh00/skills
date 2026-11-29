---
name: ticket-writing
description: "Use when writing or reworking work tickets (Jira or similar) that a business approver and an engineering lead both read: business-first ticket text, technical detail kept for the pull request, and consistent wording across a set of related tickets."
---

# Ticket writing

A ticket has two readers. The **approver** decides whether the work is worth doing and judges it by outcomes: who notices, how soon we know, what it costs to miss. The **engineering lead** judges scope and risk. The ticket leads with the approver's view and keeps enough for the lead to judge scope. How the work is built, and the evidence that it works, go in the pull request.

Write in the shared [house style](../../references/house-style.md) and the ticket rules in [`references/style.md`](references/style.md). Use the section order in [`references/template.md`](references/template.md), which also has a worked example.

## Steps

### 1. Gather

Read the scope source (the plan, statement of work, draft or existing ticket), the sibling tickets in the same epic or phase, and the code or config the work touches.

Done when you can state, in one sentence each: the business outcome, what goes wrong today without it, and what the approver must decide or do.

### 2. Fix the set

When there is more than one ticket, or the ticket has siblings, settle these before drafting and write them down:

- **One term per concept** (for example: "alarm" is the check, "notification" is the message, "release" not "deploy"). Reuse the terms the sibling tickets already use.
- **Short references** for each ticket, used every time it is cited: `TICKET-1 (build spec)`.
- **Questions per ticket**, picked from [`references/questions.md`](references/questions.md) by relevance: the two or three the approver would most likely ask about that ticket. Ask the user what the approver has asked before; those questions rank first.
- **Standard answers** for any question picked in more than one ticket, written once and reused word for word.
- **Summaries** in the form `<Deliverable>: <verb> <object> (<phase>)`, so the first two words tell the tickets apart on a board.

Apply the `skimmable-bulk-text` skill to the set. For three or more tickets, draft each in its own subagent from one shared brief (scope, facts, terms, style), then align the results here.

Done when the term table, short references, each ticket's questions and the standard answers exist in writing.

### 3. Draft

Write each ticket in the template's section order. Explain each technical term in plain words in the sentence where it first appears. Lead "Why this matters" with the problem today, then the result after the ticket. When the title could suggest more than the ticket delivers (for example "fewer notifications" when existing alarms stay), say what does not change in the title or first paragraph.

Done when every section is present in every ticket, in the same order.

### 4. Split ticket and pull request

Move each line to where its reader is, using [`references/ticket-vs-pr.md`](references/ticket-vs-pr.md). Until the pull request exists, keep the moved lines in a final ticket section, "Technical notes (move to the pull request once it is open)", so the engineering lead still has them.

Done when each line in the ticket is either something the approver reads, decides or signs off, or something the lead needs to judge scope.

### 5. Verify every claim

List every claim about current behaviour, user effect, frequency or cost. For each one:

- **Check it** against the code, the deployed or templated config, metrics or history, and record how (file and line, query, date). Correct the text where the check disagrees.
- **Forecasts** (the work "will shorten incidents") cannot be checked yet. Word them as the expected outcome and say how it will be measured.

Delegate wide code traces to a subagent. Read-only access only; ask the user for any credential step.

Done when every claim is verified, corrected, or worded as an expected outcome, and a verification table records the source for each.

### 6. Review and post

Present the drafts with: the term table, what moved to the pull request, the verification table, and open checks labelled verified, partly verified or needs validation.

Client-facing tickets go to the lead reviewer before the client sees them. Changing the summary of an already approved ticket needs the approver's sign-off. Edit the tracker only on the user's explicit go-ahead, then re-read each ticket to confirm the edit landed.

Done when the user has the drafts, or the tickets are posted and re-read.
