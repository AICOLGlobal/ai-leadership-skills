# AI agent rollout plan: [agent name], [organisation]

Plan date [date]. Business owner [name, role]. Status: draft for approval.
[If the context file is missing: **Provisional: organisation context missing**]
[If register entries are missing: **Condition: risk register entries must exist before gate A**]

## 1. Summary and decisions requested

[Three or four sentences: what the agent does, the stages and dates, the one or two thresholds that decide scale, and what is asked of the approver.]

| Decision | Who | By |
|---|---|---|
| [Approve the plan and the thresholds] | [name, role] | [date] |

## 2. Scope

**The agent does:** [task, for whom, in which segment].
**The agent never:** [list].
**The agent hands to a person when:** [conditions].

| Out-of-scope request it will meet | What happens |
|---|---|
| [request] | [handed over / declined with wording / logged] |

## 3. Risks carried from the register

| Register ID | Risk in one line | Current rating | Owner | Where this plan treats it |
|---|---|---|---|---|
| [R-00] | [line] | [rating] | [name, role] | [section] |

Legal classification status: [from the register: status, legal owner, due date]. [If open: the condition written into gate [x].]

## 4. Metrics and thresholds

Agreed on [date, earlier than the first stage] by [names, roles]. Changes after this date are logged in section 12.

| Kind | Metric | Baseline (period, source) | How measured, sample | Gate thresholds by stage | Stop at once if | Measured by |
|---|---|---|---|---|---|---|
| Outcome | [metric] | [value] | [method, n] | [A: ; B: ; C: , each the user's number or "to be set by (business owner)"] | [the user's number, "to be set by (business owner)" or "n/a"] | [name, role; not the builder] |
| Quality | | | | | | |
| Safety | | | | | | |
| Oversight load | | | | | | |
| Cost | | | | | | |

## 5. Stages

| Stage | Dates | Segment and volume | Agent does | People do | Exit gate |
|---|---|---|---|---|---|
| 0. Baseline | | | Nothing | | |
| 1. Shadow | | | | | A |
| 2. Supervised | | | | | B |
| 3. Limited autonomy | | | | | C |
| 4. Production | | | | | [gate per widening] |

[Any stage skipped: reason and who approved.]

## 6. Human oversight

| Stage | Reviewers | When they review | What they see | What they may do | Minutes per review | Hours needed per week | Hours available |
|---|---|---|---|---|---|---|---|
| [stage] | [roles, number] | [before / after on sample / on exception] | [case, proposed action, evidence] | [approve, edit, reject, stop] | [user's figure] | [cases × minutes ÷ 60] | [user's figure] |

Reviewer reality test: [planted errors per week, who plants them, detection threshold; median review time alert; approval rate tracked].
Reviewer preparation: [training, date; authority to stop stated in writing].

## 7. Permissions

Agent identity: [name of the service identity; created on; owner]. Log: [what is recorded; retention].

| Tool or system | Data scope | Shadow | Supervised | Limited autonomy | Production | Reason | System owner | Expiry |
|---|---|---|---|---|---|---|---|---|
| [system] | [scope] | [None/Read/Propose/Write/Irreversible] | | | | [why] | [name, role] | [date, on or before the next gate] |

Never granted: [systems and actions].

## 8. Incident path

| Severity | Examples for this agent | Response | Who is told, how fast |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Stop: [who can stop, at least two people; method; time it takes]. Tested on [date, before the supervised stage] by [names].
Notification decisions: [name, role].
Record: [where incidents are logged; how they reach the risk register].

## 9. Rollback

- **Off means:** [permissions removed, queues returned, what recipients are told].
- **Fallback:** [manual process, staffing, guaranteed until date].
- **State correction:** [how the agent's actions are listed and corrected].
- **Drill:** [date before limited autonomy; time taken, once run].

## 10. Gates

| Gate | Date | Criteria | Also required | Decider | Outcomes available |
|---|---|---|---|---|---|
| A | [date] | [metric thresholds] | [permission review; register review; stop tested; legal classification recorded, if open] | [name, role] | Pass, repeat, stop |
| B | | | | | Pass, repeat, go back, stop |
| C | | | | | |

## 11. Kill criteria

| Metric | Threshold | Date | Decider | If met |
|---|---|---|---|---|
| [metric] | [number] | [date] | [name, role] | [permissions removed by; fallback kept; budget; register updated] |

## 12. Change log

| Date | Change | Requested by | Reason |
|---|---|---|---|

## Sources and assumptions

- Material used: [documents with dates].
- Baselines not yet measured: [list with the date they will be].
- Not provided: [list].
- Assumptions accepted under "go with your recommendations": [list].

**Approval:** [business owner, role] approves the plan. [Decider, role] decides gate [x]. Legal classification is recorded by [legal owner, role]. Nothing goes live on this document alone.
