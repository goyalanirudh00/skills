# Ticket template

## Sections, in order

1. **Why this matters.** Three to five sentences: the problem today, its consequence, what this ticket does, the result.
2. **Today and after.** A three-column table (Situation, Today, After this ticket) with two or three rows. Keep only rows where something changes.
3. **Business outcomes.** Two or three outcome statements answering the questions picked from [`questions.md`](questions.md), each opening with a bold statement ("**The client learns which service has stopped within about 10 minutes.**") followed by the evidence. Then one **Not covered:** line naming what the ticket does not deliver, so limits stay visible without reading as promises. Outcomes, not "requirements": that word reads as a commitment the client can hold the team to.
4. **What's included.** Deliverables, each opening with a bold label of two to four words.
5. **Caveats.** Opens with one line linking the checklist or document that item codes refer to. Each caveat opens with a bold label. Only caveats with business effect.
6. **Acceptance criteria.** Opens with one plain sentence, "**Done when** …", saying what success looks like to the approver. Then checkboxes, present tense, one checkable outcome each. Checks after release open with "After the stage release".
7. **Post-merge steps.** Who decides, who approves, what is checked, how to revert. Worded identically across a set except for the ticket's own check. A ticket with no code change says so in one line.

## Worked example

From a set of four monitoring tickets for a web application. Organisation and system names are generic.

> **Summary:** Capacity alarms: notify when any service runs fewer copies than intended (Phase 1)
>
> ### Why this matters
>
> The application runs as the website and four supporting services, each kept at a set number of running copies. Only the website has an alarm for losing copies today. When a supporting service stops, the application mostly keeps running but quietly does less: exports and emails wait, and some results come back incomplete, often without an error on screen. Existing alarms catch this only indirectly, if at all. This ticket gives every service its own alarm, so the client and the delivery team hear about it first and know which service to look at.
>
> ### Today and after
>
> | Situation | Today | After this ticket |
> |---|---|---|
> | A background job runner stops | Notified only once more than 100 jobs are waiting | Notified directly, naming the service |
> | A routine release restarts services | No notification | Still none, as the alarm waits longer than a release takes |
>
> ### Business outcomes
>
> - **The client learns that a service has stopped, and which one, within about 10 minutes,** rather than from a user report. A stage release took at most about 6 minutes, so a 10-minute wait keeps routine releases quiet.
> - **The effect on users is known in advance** (verified from the code): exports, reports and emails wait in the queue and complete when the service returns; jobs still waiting after four days are deleted.
>
> **Not covered:** how many people were affected. The alarm shows that a service stopped, not who was using it.
>
> ### What's included
>
> - **Five capacity alarms,** one per service, comparing running copies with intended copies so they stay correct when a service is scaled.
> - **Existing channels:** notifications go to the same Slack and email channels as today.
>
> ### Caveats
>
> Item codes refer to the access checklist (linked).
>
> - **Stage data only.** Thresholds start from stage and are reviewed after the production release, since production monitoring access is not yet granted.
>
> ### Acceptance criteria
>
> **Done when** every service has an alarm that stays quiet through a normal stage release.
>
> - [ ] Five alarms are defined, one per service, with no existing alarm changed.
> - [ ] After the stage release, every alarm shows real readings and stays quiet through a normal release.
>
> ### Post-merge steps
>
> 1. The client decides how this ships, and a named client reviewer approves the pull request.
> 2. The client approves the stage release, and the delivery team checks the alarms on stage.
> 3. If needed, reverting the change removes only this ticket's alarms.

Moved to the pull request for this ticket: the template convention for recording threshold evidence, the exclusion of synthetic traffic, and the point that service names are only known after deployment.
