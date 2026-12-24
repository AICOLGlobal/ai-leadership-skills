# Worked example

This example is fictional. Tavero Industrial Services, its people, its figures and its documents do not exist. It shows one complete artefact built on [the template](../assets/template.md).

---

# OKR set and operating cadence: Tavero Industrial Services, Q1 2027

Status: Draft for approval.

## Conventions

| Item | Value | Source |
|---|---|---|
| Level | Company | Request from the Chief Executive Officer, 18 December 2026 |
| Period | 1 January to 31 March 2027 | Context file |
| Grading scale | 0.0 to 1.0 per key result, averaged per objective | Context file |
| Committed means | The owner expects to meet it in full; other teams may plan on it | Context file |
| Aspirational means | A stretch; an end grade of 0.6 to 0.7 counts as a good result | Context file, which adopts the convention Google re:Work describes |
| Limit on objectives and key results | Three objectives, three key results each | Context file |

## Objectives and key results

### Objective 1: Customers get the fault fixed on the first visit (committed)

Serves: "Win on first-time fix", Strategy 2027–2029, section 2.

| Key result | From | To | Baseline date and source | Owner (role) | Guardrail |
|---|---|---|---|---|---|
| 1.1 First-time fix rate | 71% | 76% | Q4 2026 to 18 December, field service system weekly report | Chief Operating Officer | Average job duration stays at or under 96 minutes (now 92) |
| 1.2 Jobs where the technician arrives without the needed part | 18% | 11% | October to 18 December 2026, parts log | Chief Operating Officer | Van stock value stays within the limit the Chief Financial Officer sets by 15 January |
| 1.3 Post-visit satisfaction, out of 5 | 4.1 | 4.3 | Q4 2026 to 18 December, post-visit survey | Chief Commercial Officer | Survey response rate at least 25% (now 22%) |

If every key result is met, is the objective achieved? Yes. 1.1 is the result itself, 1.2 is its largest known cause, 1.3 checks that customers notice.
Dependencies without a matching commitment: 1.2 needs Procurement to change reorder levels. Procurement has no key result for it. Listed for the approver.

### Objective 2: Become the first choice for multi-site contracts in Germany (aspirational)

Serves: "Grow multi-site contracts in Germany", Strategy 2027–2029, section 3.

| Key result | From | To | Baseline date and source | Owner (role) | Guardrail |
|---|---|---|---|---|---|
| 2.1 Signed contracts covering three or more sites in Germany | 6 | 10 | 18 December 2026, contract register | Chief Commercial Officer | Gross margin on each new contract at or above the floor in the pricing policy |
| 2.2 Annual contract value of German multi-site proposals submitted and open | €2.4m | €4.0m | 18 December 2026, CRM | Head of Sales DE | Only proposals with a named customer decision date count |
| 2.3 Win rate on German multi-site bids | 25% (3 of 12 decided in the second half of 2026) | 35% | Second half of 2026, CRM | Head of Sales DE | At least 12 bids decided in the quarter |

If every key result is met, is the objective achieved? Partly. The set measures winning, and "first choice" also means being invited to bid. No figure for invitations was provided; the Chief Commercial Officer chose to leave it out this quarter.
Dependencies without a matching commitment: 2.1 assumes the German sites can staff new contracts. Covered by the committed results under Objective 1 only in part. Listed for the approver.

### Objective 3: Planners schedule every job in one system (committed)

Serves: "Make scheduling digital", Strategy 2027–2029, section 4.

| Key result | From | To | Baseline date and source | Owner (role) | Guardrail |
|---|---|---|---|---|---|
| 3.1 Share of jobs scheduled in the planning system | 54% | 90% | Q4 2026 to 18 December, planning system | Chief Technology Officer | None needed: the measure is the system's own job count against the field service system's |
| 3.2 Jobs rescheduled on the day | 21% | 14% | Q4 2026 to 18 December, field service system | Chief Operating Officer | Customer-requested changes are counted separately |
| 3.3 Sites live, where live means at least 85% of the site's jobs scheduled in the system for four consecutive weeks | 5 of 8 | 8 of 8 | 18 December 2026, planning system | Chief Technology Officer | None needed: the acceptance test is the guardrail |

If every key result is met, is the objective achieved? Yes.
Dependencies without a matching commitment: none. Regional planners report to Operations, and 3.2 is owned there.

## Rubric scores

Tests: 1 outcome, 2 measure, 3 baseline and target, 4 calibration, 5 ownership, 6 guardrail. Each 0 to 2.

| Key result as submitted | 1 | 2 | 3 | 4 | 5 | 6 | Verdict | Rewrite or question |
|---|---|---|---|---|---|---|---|---|
| "First-time fix rate 72%" | 2 | 1 | 1 | 0 | 2 | 0 | Rewrite | Became 1.1. Source, baseline and a duration guardrail added; target raised by the owner after the calibration note below |
| "Train all technicians on the new parts checklist" | 0 | 1 | 0 | 1 | 2 | 1 | Rewrite | Became 1.2: the result the training is for. The training stays in the plan as an action |
| "Improve customer satisfaction" | 2 | 0 | 0 | 1 | 0 | 1 | Rewrite | Became 1.3, with a response-rate floor so the score cannot rise on fewer answers |
| "Run 6 sales workshops with German prospects" | 0 | 2 | 1 | 1 | 2 | 1 | Rewrite | Became 2.1 |
| "Hire 4 account managers in Germany" | 0 | 2 | 1 | 1 | 2 | 1 | Rewrite | An input. Moved to the plan as an action; 2.2 measures what the hires are for |
| "Win rate on German multi-site bids 35%" | 2 | 1 | 1 | 1 | 2 | 0 | Rewrite | Became 2.3, with baseline and a minimum number of decided bids |
| "Roll out the planning system to all sites" | 0 | 1 | 1 | 1 | 2 | 1 | Rewrite | Became 3.3: a milestone kept because "live" now has acceptance evidence |
| "90% of jobs scheduled in the planning system" | 2 | 2 | 1 | 2 | 2 | 2 | Rewrite | Became 3.1 with its baseline |
| "Reduce same-day schedule changes" | 2 | 1 | 0 | 1 | 2 | 1 | Rewrite | Became 3.2 |

After rewriting, all nine key results are Accept. Scores below 2 that remain visible: 3.3 scores 1 on test 1 (an adoption milestone); 1.2 and 3.2 score 1 on test 4 (see below).

Calibration notes:

- 1.1: first-time fix was 69%, 70%, 70% and 71% in the four quarters of 2026. That trend reaches about 72% in Q1 without new work, so the submitted target sat at trend. The Chief Operating Officer set 76% and states they expect to meet it.
- 1.2: measured only since October 2026. Cannot tell: one quarter of history.
- 1.3: satisfaction was 4.0, 4.1, 4.1 and 4.1 in 2026. The target of 4.3 is beyond trend.
- 2.1: 4, 5 and 6 contracts at the end of Q2, Q3 and Q4 2026. Trend gives 7; the target is 10. The owner puts the chance of reaching 10 at "about even", which fits an aspirational objective here.
- 2.2 and 2.3: beyond the second-half 2026 figures. Owner's confidence: "about even".
- 3.1: 38%, 45% and 54% in Q2, Q3 and Q4 2026. Trend gives about 62%; the target is 90%, which depends on 3.3.
- 3.2: no history before Q4 2026 was provided. Cannot tell.
- 3.3: one site went live in each of the last three quarters. Three in one quarter is beyond trend; the owner expects to meet it and names the Duisburg site as the risk.

Exceptions kept by the approver: none.

## Health metrics

Watched, not part of the OKR set.

| Metric | Current value | Level that triggers attention | Owner (role) |
|---|---|---|---|
| Lost-time incidents | 1 in Q4 2026 | Any | Head of Health, Safety and Quality |
| Technician attrition per quarter | 3.1% | Above 4%, set by the Chief People Officer | Chief People Officer |
| Days sales outstanding | 47 | Above 52, set by the Chief Financial Officer | Chief Financial Officer |

## Recurring decisions

| Decision | Decider (role) | Made in |
|---|---|---|
| What do we change this week to keep each result on track? | The key result's owner | Weekly results check |
| Do we move people, money, scope or a target within the quarter? | Chief Executive Officer | Monthly plan review |
| What grade does each result get, and what do we commit next quarter? | Chief Executive Officer | Quarterly grading and quarterly setting |

## Meetings

### Weekly results check

| Field | Content |
|---|---|
| Decision | What do we change this week to keep each result on track? |
| Owner | Chief Operating Officer chairs |
| Attendees | Chief Executive Officer, Chief Operating Officer, Chief Commercial Officer, Chief Financial Officer, Chief People Officer, Chief Technology Officer, Head of Planning and Analysis (7) |
| Inputs (producer, due) | Results sheet: value, confidence and one line per key result (each owner, Friday 15:00). Compiled sheet with the exceptions marked (Head of Planning and Analysis, Friday 17:00) |
| Outputs (destination) | Actions with owner and date (action list, read first the next week). Items that need people, money or a target change (agenda of the monthly plan review) |
| Length and timing | 30 minutes, Monday 09:00 |
| Not here | Reading out results that are on path. Solving a problem that needs more than five minutes: the owner takes it away with the people needed |

### Monthly plan review

| Field | Content |
|---|---|
| Decision | Do we move people, money, scope or a target within the quarter? |
| Owner | Chief Executive Officer chairs and decides |
| Attendees | The weekly group and the General Counsel (8) |
| Inputs (producer, due) | Trend per key result and health metrics (Head of Planning and Analysis, three working days before). Change requests, each one page: what, why, cost, what it displaces (requesting owner, three working days before) |
| Outputs (destination) | Decisions (decision log). Changed targets with the original kept (change log, read at quarterly grading). Choices needing more analysis (a decision memo, with decider and deadline) |
| Length and timing | 90 minutes, first Thursday of the month |
| Not here | Weekly exceptions. Next quarter's objectives |

### Quarterly grading

| Field | Content |
|---|---|
| Decision | What grade does each result get, and what did we learn? |
| Owner | Chief Executive Officer |
| Attendees | As monthly (8) |
| Inputs (producer, due) | Proposed grade and a half-page of evidence per key result (each owner, five working days before). Change log (Head of Planning and Analysis, five working days before) |
| Outputs (destination) | Final grades and lessons (input to the quarterly business review and to quarterly setting) |
| Length and timing | 2 hours, last week of the quarter |
| Not here | Setting next quarter's targets. Any discussion of individual performance |

### Quarterly setting

| Field | Content |
|---|---|
| Decision | What do we commit for next quarter? |
| Owner | Chief Executive Officer |
| Attendees | As monthly (8) |
| Inputs (producer, due) | Draft set scored against the rubric (Head of Planning and Analysis with the owners, three working days before). Grades and lessons from quarterly grading |
| Outputs (destination) | The approved set, published to all managers within two working days (Chief Executive Officer) |
| Length and timing | 4 hours, at least two working days after grading |
| Not here | Re-grading the quarter that has ended |

## Cadence table

| Key result | Read weekly by | Escalation trigger (set by owner) | Escalates to |
|---|---|---|---|
| 1.1 First-time fix rate | Chief Operating Officer | Two consecutive weeks below 72% | Monthly plan review |
| 1.2 Arrivals without the needed part | Chief Operating Officer | No fall below 16% by the end of January | Monthly plan review |
| 1.3 Post-visit satisfaction | Chief Commercial Officer | Response rate under 22% in any two weeks | Monthly plan review |
| 2.1 Signed multi-site contracts | Chief Commercial Officer | Fewer than 8 by the end of February | Monthly plan review |
| 2.2 Open proposal value | Head of Sales DE, through the Chief Commercial Officer | Under €3.0m at the end of January | Monthly plan review |
| 2.3 Win rate | Head of Sales DE, through the Chief Commercial Officer | Fewer than 6 bids decided by mid-February | Monthly plan review |
| 3.1 Jobs scheduled in the system | Chief Technology Officer | Any live site under 85% for two weeks | Monthly plan review |
| 3.2 Same-day reschedules | Chief Operating Officer | Above 21% in any two consecutive weeks | Monthly plan review |
| 3.3 Sites live | Chief Technology Officer | Any site's go-live date moved by more than two weeks | Monthly plan review |

Target changes: only in the monthly plan review, logged with date, original, new value, reason and decider.

## Calendar reconciliation

| Current meeting | Length x attendees x occurrences per period | Person-hours | Replaced, kept or ended |
|---|---|---|---|
| Weekly management call | 1 h x 8 x 13 | 104 | Replaced by the weekly results check |
| Monthly management meeting | 3 h x 8 x 3 | 72 | Replaced by the monthly plan review |
| Quarterly planning day | 8 h x 8 x 1 | 64 | Replaced by quarterly grading and quarterly setting |

Person-hours per quarter before: 240. After: 129.5 (weekly 0.5 h x 7 x 13 = 45.5; monthly 1.5 h x 8 x 3 = 36; quarterly 6 h x 8 = 48).

The General Counsel leaves the weekly meeting. Site and regional meetings were not supplied and are not covered.

## Sources and assumptions

- Baselines: field service system weekly report, parts log, post-visit survey, CRM, contract register and planning system, as exported by the Head of Planning and Analysis on 18 December 2026. Q4 figures run to 18 December, not to quarter end.
- Strategy lines: Strategy 2027–2029, sections 2 to 4.
- Conventions, period and limits: context file.
- Triggers, the 85% definition of "live", the attrition and days-sales-outstanding levels: stated by the named owners in the interview. None is a benchmark.
- Not provided: history for 1.2 before October 2026 and for 3.2 before Q4 2026; the number of invitations to bid in Germany; the van stock limit for 1.2 (due 15 January); site and regional meeting calendars.
- Assumed, accepted by the user with "go with your recommendations": the General Counsel attends monthly and quarterly only.

## Approval

Approver: Chief Executive Officer, Tavero Industrial Services. Approving: the nine key results and their targets, the two dependencies listed without a matching commitment, and the four meetings replacing the current three.
