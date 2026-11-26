---
name: pr-writing
description: "Use when writing or reworking a pull request description: proving a change meets its ticket, recording alternatives, second-order changes, verification, post-merge steps, and rollback."
---

# Pull request writing

A pull request description has one reader first: the **reviewer**, usually the engineering lead, who decides whether to merge. They ask, in order: does this do what the ticket asked, why this way, what changed, what else did it touch, how do we know it works, what happens after merge, and what could go wrong. The description answers those questions in that order. The ticket holds what and why for the approver; the pull request holds how, plus the evidence (see the `ticket-writing` skill's [`ticket-vs-pr.md`](../ticket-writing/references/ticket-vs-pr.md)).

Write in the shared [house style](../../references/house-style.md). Use the section order in [`references/template.md`](references/template.md), which also has a worked example.

## Steps

### 1. Gather

Read the ticket (summary, acceptance criteria, any decision recorded in its comments), the diff against the base branch, and the commit messages.

Done when you can state in one sentence what the change does for whom, and you have the ticket's acceptance criteria copied word for word.

### 2. Scan for second-order changes

Search the repository for everything the change touches indirectly: docs and runbooks that describe the changed behaviour, tests and CI lists that name files, parallel code paths doing the same job, permissions the change widens or relies on, inventories and tables that list the changed objects. Fix what belongs in this pull request; list the rest as follow-ups.

Done when every hit is either changed in this branch, listed as a follow-up with a reason, or confirmed unaffected.

### 3. Verify every claim

List every claim the description will make: behaviour, counts, names, what a test proves, what a platform does. For each, check it against the code, a command run, live state or history, and record how (file and line, command, date). A claim that cannot be checked before merge is labelled **assumed** or **needs validation**, with the check that will settle it.

Done when each claim carries one label, **verified**, **assumed** or **needs validation**, and a source.

### 4. Draft

Write the sections in the template's order, **tight**: one line per item. The five **core** sections always appear. The three **conditional** sections appear in full when they apply; otherwise each is one line saying "None" and why, so the reviewer sees it was considered. Acceptance criteria and post-merge steps are checklists.

Done when all eight headings are present, every ticket criterion has a checklist item, and every claim in the text appears in the verification table.

### 5. Review and post

Show the user the draft with any open checks. Open the pull request, or edit an existing description, only on the user's go-ahead, then re-read it on the hosting service to confirm it rendered.

Done when the user has the draft, or the description is posted and re-read.
