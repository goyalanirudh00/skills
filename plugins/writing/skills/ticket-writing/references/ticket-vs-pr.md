# Ticket or pull request

The ticket holds **what and why**, plus anything the client must decide or do. The pull request holds **how**, plus the evidence.

| Section | In the ticket | In the pull request |
|---|---|---|
| Why, outcome, questions | All of it | A one-line link back to the ticket |
| What's included | Deliverables in plain words, enough for the lead to judge scope | Resources, metric names, thresholds, windows, file layout |
| Acceptance criteria | Outcomes the approver signs off ("the notification arrives in Slack and email") | Technical gates (lint, template checks, stack outputs) and proof per criterion |
| Caveats | Those with business effect: missing access, pending client decisions, data limits | Implementation limits, service quotas, fallbacks |
| Out of scope | Yes, briefly | Not needed |
| Post-merge steps | Who approves, who releases, what is checked after | Exact runbook, commands, revert procedure, evidence links |

A line belongs in the pull request when only an engineer would act on it, or when it describes how rather than what. The `pr-writing` skill writes the pull request side.
