# Business questions

The questions an approver asks, grouped by what they care about. For each ticket, pick the two or three that the approver would most likely ask about this ticket. Answer each as a "Business outcomes" statement in the ticket, and put what it cannot deliver in the "Not covered" line.

The test for each pick: would the approver ask this in a walkthrough of this ticket? If the answer would be "not applicable" or a restatement of "Why this matters", pick another.

| Theme | Questions | Most relevant to |
|---|---|---|
| **Impact** | Who is affected, and what would they notice? How many users, or what share of requests? | Alarms, outages, user-facing changes |
| **Detection** | How soon would we know? Who is told, and how? | Monitoring, alerting |
| **Cost of not doing it** | What happens if this is skipped or delayed? What does a miss cost? | Any ticket competing for budget |
| **Decision** | What must the client decide, and by when? What are the options? | Specs, proposals, anything waiting on the client |
| **Effort and running cost** | How many hours? Does it add ongoing cost (cloud spend, licences, upkeep)? | New services, tools, infrastructure |
| **Delivery risk** | Could this disrupt users or a release? Can it be undone, and how quickly? | Changes to production, migrations |
| **Evidence** | How will we know it worked? What is checked, and where is the proof? | Every build ticket |
| **Dependencies** | What is this waiting on, and from whom? | Tickets blocked on access or decisions |
| **Access and compliance** | Does this change who can see or do what? Does it affect an audit or control? | Security, IAM, data access |
| **Limits** | What does this not cover, and what would cover it? | Tickets that invite scope questions |

## Standard answers

When the same question fits several tickets in a set, write its answer once and reuse it word for word, so the approver sees one consistent position. A standard answer is earned by recurrence; a ticket where the question is not relevant leaves it out.
