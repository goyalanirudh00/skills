# Pull request template

## Sections, in order

**Core** sections always appear. **Conditional** sections appear in full when they apply; otherwise they are one line: "**Alternatives:** none, set on TICKET-1 (capacity alarms)."

Keep it **tight**: one line per item, a sentence only where a reason is needed. Detail that a reviewer would only look up lives in the code, runbook or ticket, linked.

1. **Summary** (core). Two or three sentences: what changes, for whom, the ticket cited with its title, and what does not change when the title could suggest more.
2. **Acceptance criteria** (core). A checklist, one item per ticket criterion, shortened but faithful: `- [x] <criterion>: <how met> (verified, how)`. Tick only what is verified before merge. Unticked items end with their status: **after apply**, **after release**, **assumed** or **needs decision**. When the chosen approach changes how a criterion is met, say so in one line above the list.
3. **Alternatives considered** (conditional: when more than one approach was viable). One line per option, the chosen one marked with its reason. Link where the decision was made (ticket comment or chat message), with who approved it and when.
4. **Code changes** (core). One bullet per file or group, opening with a bold label of two to four words.
5. **Second-order changes** (conditional: when the scan found anything). One bullet per thing touched beyond the main files, with what was done; follow-ups with a reason. When nothing: "**Second-order changes:** none; scanned docs, CI lists and inventories for the changed names."
6. **Verification** (core). A table: Claim, Status, How checked. Then the tests run and their result, in one line.
7. **Post-merge steps** (core). A checklist in the order they happen, one action per item, each naming who does it: `- [ ] <who>: <step>`. When merging is the whole change: "- [ ] None: the next release deploys it."
8. **Risks and rollback** (conditional: when anything could go wrong after merge). One bullet per risk with its guard, then one line on how to undo.

## Worked example

An access change in a cloud account. Names are generic.

> ### Summary
>
> Adds a permission set so the delivery team can fire a test notification from a **stage** alarm (stage, the pre-production copy). Option A on TICKET-7 (non-production access). The read-only set from TICKET-5 is unchanged.
>
> ### Acceptance criteria
>
> - [x] Production alarms out of reach: grant limited to `app-stage*`; no production alarm matches (verified 19 Nov, live list)
> - [ ] The team can send a test notification on stage: this set (after apply)
>
> ### Alternatives considered
>
> - **A, separate set** (chosen): the read-only set stays read-only.
> - **B, add to the read-only set:** fewer sets, but it would hold a write action.
>
> Decided on TICKET-7.
>
> ### Code changes
>
> - **Policy file:** `cloudwatch:SetAlarmState` on `alarm:app-stage*`.
> - **Runbook section:** create, assign, checks, undo.
>
> ### Second-order changes
>
> - **Access inventory:** row added.
>
> ### Verification
>
> | Claim | Status | How checked |
> |---|---|---|
> | No production alarm starts with `app-stage` | verified | live alarm list, 19 Nov |
> | Made-up names return "not found" if allowed, "access denied" if not | assumed | acceptance checks |
>
> Policy JSON parsed; no automated tests cover permission sets.
>
> ### Post-merge steps
>
> - [ ] Administrator: create and assign the set (runbook commands)
> - [ ] Delivery team: run the acceptance checks and report on TICKET-7
>
> ### Risks and rollback
>
> - **False alerts to the hosting partner:** some stage alarms notify them; the runbook limits tests to this work's alarms.
>
> Undo: delete the assignment, then the set.
