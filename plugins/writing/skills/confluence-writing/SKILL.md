---
name: confluence-writing
description: Use when writing or reworking a Confluence page for a technical lead (spec, proposal, findings, research or status page) on any technical topic, including publishing it as a draft and updating it in place.
---

# Confluence writing

A Confluence page sits between a ticket and a pull request. Its main reader is the **technical lead**, who knows the stack, reviews the page and answers its decisions. The page gives enough detail to check every claim, but not to carry out the change: that belongs in the pull request, a runbook or the repository. A client may read it later, so it stays calm and readable.

Write in the shared [house style](../../references/house-style.md), plus the page rules below.

## Detail level

The test for each line: if it helps the lead **check** a claim, keep it. If it helps someone **carry out** the change, move it out.

| Keep: the lead can look it up and check it | Move out: someone would run or apply it |
| --- | --- |
| Names of real things: IAM roles, workflows, services, stacks, database parameters, metrics, feature flags | Code, YAML, policy JSON, SQL or query text |
| Exact numbers with their source: thresholds, limits, durations, cadences, versions, counts ("286 alarms, 14 Oct inventory") | CLI commands and step-by-step procedures |
| Where things live: file paths, stack names, account, region, environment, branch | Full diffs or long configuration listings |
| How something works, in one or two sentences ("the deploy role assumes the cross-account role, which needs MFA") | |
| Tickets, pull requests and checklist items, each with a short title | |

One short expression is fine where it reads more clearly than prose, such as a rule `A AND (B OR C)` or a one-line filter.

Give each technical name a plain description the first time it appears, then use the name: "Slow pages (`WebResponseTimeTooSlow`)". The lead searches by the name; the description is a reminder.

## Page rules

- **Options with a leaning.** On a decision the client has not made, give the options and an "EGW leaning" with its reason. The decision stays the client's.
- **Technical names stay in the body,** next to their plain description, rather than in a separate technical-notes section.
- **Length follows the content,** not a word target. Aim for a page the lead can review in one sitting, and move detail behind an expand rather than cutting what the lead needs to check.
- **The page owns its decisions.** When a ticket builds what the page defines, the page holds the full definition and the ticket points to it by short reference.

## Steps

### 1. Gather

Read the scope source (SOW, ticket, plan), the sibling tickets and pages, and the code, configuration or live state the page describes. Read from `origin/main` and from what is deployed, not from templates that may not be live.

Done when you can state in one sentence each: what the page decides or reports, who answers it, and what changes once it is answered.

### 2. Settle terms

Reuse the terms the related tickets and pages already use, one term per concept. Apply `skimmable-bulk-text` to every table and to the headings.

Done when the terms and each cross-reference's short title are written down.

### 3. Draft

Pick the page type from [`references/template.md`](references/template.md) and write in its section order. Draft locally in markdown first, so the content can be reviewed before it reaches Confluence.

Done when every section of the template is present.

### 4. Verify every claim

List each claim about current behaviour, configuration, frequency or cost, and check it against the code on main, the deployed state, metrics or history. Record the source on the page in a fact-check table: verified, assumed, or proposal, and how. Correct the text where a check disagrees. An item found only in a file that is not deployed does not count as existing.

Done when every claim has a status and a source.

### 5. Publish as a draft

Follow [`references/confluence-mechanics.md`](references/confluence-mechanics.md): convert with the script, create the page as an unpublished draft, then re-read it to confirm the macro and table widths landed.

Done when the draft exists and the re-read matches the local file.

### 6. Review and update

Client-facing pages go to the lead reviewer before the client sees them. After publishing, register the page in the documentation index and link it from its ticket. Update the page in place on later rounds rather than creating a new one.

Done when the user has the draft link and knows what remains (review, publish, index, ticket link).
