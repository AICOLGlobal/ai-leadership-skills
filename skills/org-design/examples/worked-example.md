# Worked example

This example is fictional. Tavero Industrial Services, its people, its figures and its documents do not exist. The figures were produced by running `scripts/spans_layers.py` on a made-up export of 380 rows, which is not included. It shows one complete artefact built on [the template](../assets/template.md).

---

# Organisation design paper: Tavero Industrial Services, Operations

Status: Proposal for decision.
Everything about the future structure in this paper is a proposal until the consultation gate is closed.
Circulation: Chief Executive Officer, Chief Operating Officer, Chief People Officer, General Counsel, external employment counsel.

## The problem

A multi-site customer's request to change service hours takes a median of 11 working days to decide (14 requests, July to December 2026, customer request log), because it passes through up to five management positions between the site and the Chief Operating Officer, and the strategy for 2027 to 2029 depends on winning multi-site contracts.

## Data

| Item | Value |
|---|---|
| Export file and date | `tavero-positions-2026-12-01.csv`, HR system, 1 December 2026 |
| Columns used | position_id, manager_id, department, country, employment_type, job_title |
| Columns present and not used | grade, fte |
| What an id stands for | A position. HR removed names before sharing |
| Treatment: vacancies, contractors, assistants, dotted lines | Vacancy kept in (1). Contractors left out (3). The executive assistant kept in. No dotted lines in the export |
| Minimum group size for reporting | 10, set by the Chief People Officer |
| Rows read / left out / positions analysed | 380 / 3 / 377 |
| Headcount expected by the user, and difference | 376 employees and 1 vacancy. No difference |
| Data issues and how each was resolved | None: no duplicate ids, one blank manager id (the Chief Executive Officer), no missing managers, no loops |

Definitions: span counts direct reports and is reported for positions that have at least one; the top is layer 1.

## Current structure in figures

| Layer | Positions | With direct reports | Without |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 7 | 6 | 1 |
| 3 | 22 | 20 | 2 |
| 4 | 66 | 11 | 55 |
| 5 | 51 | 3 | 48 |
| 6 | 8 | 8 | 0 |
| 7 | 12 | 12 | 0 |
| 8 | 62 | 17 | 45 |
| 9 | 148 | 0 | 148 |
| Total | 377 | 78 | 299 |

| Unit | Positions | With direct reports | Median span | Maximum span | Deepest layer | Single-report positions |
|---|---|---|---|---|---|---|
| Operations | 246 | 46 | 6 | 13 | 9 | 5 |
| Commercial | 57 | 10 | 6 | 9 | 5 | 1 |
| Finance | 27 | 7 | 3 | 6 | 5 | 0 |
| Technology | 25 | 7 | 3 | 6 | 5 | 1 |
| People | 17 | 6 | 2.5 | 5 | 4 | 1 |
| Executive and Legal | 5 | not shown: below the minimum group size | | | | |

By country: Netherlands 168 positions, Germany 111, Poland 98.

Span distribution: minimum 1, median 4, mean 4.8, maximum 13, across the 78 positions with direct reports. Single-report positions: 8.
Thresholds applied: none supplied. Units are compared with each other.

## Findings

| Finding, with figures | Question it raises |
|---|---|
| Operations has 9 layers; no other unit has more than 5. Layers 6 and 7 hold 20 positions and every one of them has direct reports | Which decisions are taken at each of the four layers between the Chief Operating Officer and a site, and which only pass through? |
| Between the Chief Operating Officer and the site managers sit three positions in a line: deputy chief operating officer (span 3), regional director (span 2 in each country) and regional operations manager (spans 3, 3 and 2) | What does a regional director decide that the regional operations manager below does not? |
| At five of the eight sites the site manager position has one direct report, the deputy site manager, who in turn has 2 to 5 team leads. These are the five single-report positions in Operations | Is the deputy a second manager for a large site, or a layer? |
| Team lead positions at Duisburg and Mannheim have 12 or 13 direct reports; at the other six sites they have 6 to 8 | Is the difference intended (shift pattern, type of contract), or inherited? |
| The three single-report positions outside Operations lead specialist teams of two | None for this paper. Noted for the unit heads |

## Design criteria

Weights set by the Chief Operating Officer on 8 December 2026, before the options were drawn.

| Criterion | Weight | Why it matters for the problem |
|---|---|---|
| Speed of decision on customer requests | 35 | The problem itself |
| One position clearly accountable for each site's results | 25 | Requests stall where two positions each think the other decides |
| Management capacity at sites for safety and coaching | 20 | Sites run shifts; a faster structure must not thin supervision |
| Cost and disruption of the move | 10 | Q1 2027 carries the planning-system rollout |
| A path for site managers to grow | 10 | Regional roles are filled from site managers today |

## Options

### Current structure with adjustments: delegate by rule

- Structure: no position changes. A written delegation lets regional directors decide multi-site customer changes.
- Makes easier: nothing moves; no consultation on structure is expected to be needed, subject to the adviser.
- Makes harder: the request still travels through the regional operations manager to reach the regional director, and three positions still stand between a site and the Chief Operating Officer.
- Figures: 9 layers, 377 positions, unchanged.
- Needs to change elsewhere: the delegation of authority.

### Option A: regions report to the Chief Operating Officer, sites report to regions

- Structure: regional directors report to the Chief Operating Officer. Site managers report to regional directors. The deputy chief operating officer position and the three regional operations manager positions are proposed to end. Regional planners stay with the regional directors.
- Makes easier: a site's request reaches a decider in one step, and the Chief Operating Officer in two.
- Makes harder: regional directors take on site managers directly. The monthly operations review, run today from the deputy position, needs an owner.
- Figures: Operations 7 layers (from 9). Chief Operating Officer span 4 (from 2). Regional director spans 4, 4 and 3 (from 2). Operations positions 242 (from 246); company 373 (from 377). Single-report positions unchanged at 8.
- Needs to change elsewhere: the delegation of authority; regional directors' objectives to include site results; the succession route from site manager to regional director, which loses a step.

### Option B: Option A, and team leads report to site managers

- Structure: as Option A. In addition the five deputy site manager positions are proposed to end and team leads report to site managers.
- Makes easier: one accountable position per site with no second line.
- Makes harder: the five largest sites lose the position that covers the second shift and the safety walks. At Duisburg, team leads with 12 or 13 direct reports would have no deputy above them.
- Figures: Operations 6 layers. Site manager spans 2 to 5. Operations positions 237; company 368. Single-report positions 3, none in Operations.
- Needs to change elsewhere: shift cover and safety duties at the five sites would need redesign first; the finding on team lead spans in Germany would need an answer first.

### Comparison

Scores 1 to 5.

| Criterion | Weight | Current with adjustments | Option A | Option B |
|---|---|---|---|---|
| Speed of decision on customer requests | 35 | 2 | 4 | 4 |
| One accountable position per site | 25 | 2 | 4 | 5 |
| Management capacity at sites | 20 | 4 | 4 | 2 |
| Cost and disruption of the move | 10 | 5 | 3 | 2 |
| A path for site managers | 10 | 3 | 3 | 2 |
| Weighted total | 100 | 2.80 | 3.80 | 3.45 |

Reasoning for the scores that differ most: the delay sits above the site, so ending the deputy site manager positions adds no speed (4 for both options); Option B scores 2 on site capacity because of shift cover and the German team lead spans.

Recommended option: A, because it removes the two layers that requests pass through without thinning supervision at sites. What the scores do not settle: whether regional directors can carry four direct reports each alongside customer work. The Chief Operating Officer should test that with the three regional directors during consultation.

## Decision rights

R recommend, A agree, P perform, I input, D decide (RAPID®, Bain & Company). Proposed for Option A.

| Decision | D | R | A (reason) | I | P |
|---|---|---|---|---|---|
| Change to service hours or scope for a single-site customer, within contract terms | Site manager | Team lead | None | Account manager | Team lead |
| The same for a multi-site customer within one country | Regional director | Site manager of the largest site concerned | None | Account manager, regional planner | Site managers |
| Price change or contract variation | Chief Commercial Officer | Head of sales for the country | Chief Financial Officer (margin floor in the pricing policy) | Regional director | Account manager |
| Moving technicians between sites for more than one week | Regional director | Regional planner | None recorded. Whether representatives have a say is a question for the adviser | Site managers | Site managers |
| Restarting work after a safety stop | Site manager | Team lead | Head of Health, Safety and Quality (safety duty) | None | Team lead |
| Hiring within approved headcount | Site manager | Team lead | HR manager for the country (employment terms) | None | Recruiter |
| Adding a position beyond approved headcount | Chief Operating Officer | Regional director | Chief Financial Officer (budget) | Chief People Officer | HR manager for the country |
| Site spending above the site limit in the delegation of authority | Chief Operating Officer | Site manager | Chief Financial Officer (budget) | Regional director | Head of procurement |

## Consultation gate

| Country or entity | Employees affected | Representation body | Agreement touching restructuring | Before the decision is final? | What may be said before completion | Led by |
|---|---|---|---|---|---|---|
| Netherlands, Tavero Industrial Services B.V. | 2 positions proposed to end, 5 changed | Works council (context file) | Unknown | To be confirmed | To be confirmed | Chief Operating Officer with the HR manager NL |
| Germany, Tavero Deutschland GmbH | 1 proposed to end, 4 changed | Works councils at Duisburg and Mannheim; none recorded at Leipzig (context file) | Unknown | To be confirmed | To be confirmed | Regional director DE with the HR manager DE |
| Poland, Tavero Polska sp. z o.o. | 1 proposed to end, 3 changed | None recorded (context file). Whether one is required for this purpose: unknown | Unknown | To be confirmed | To be confirmed | Regional director PL with the HR manager PL |

Sequence status: to be confirmed by the employment adviser. The General Counsel has asked external employment counsel in the three countries to answer the open cells by 15 January 2027.

## Transition plan

### Position mapping

Option A.

| Unit | Unchanged | Changed | New | Proposed to end | Before | After |
|---|---|---|---|---|---|---|
| Operations | 230 | 12 | 0 | 4 | 246 | 242 |
| All other units | 131 | 0 | 0 | 0 | 131 | 131 |
| Total | 361 | 12 | 0 | 4 | 377 | 373 |

Changed positions: Chief Operating Officer, three regional directors and eight site managers (reporting line or span).
Matching people to positions: owned by the Chief People Officer; method set with the adviser.

### Phases

| Phase | What happens | Owner | Date |
|---|---|---|---|
| Consultation | Sequence confirmed by counsel, then information and consultation as counsel sets out | Chief Operating Officer | Counsel's answer due 15 January 2027. Start and end: date not provided |
| Decision | Chief Executive Officer decides after consultation closes | Chief Executive Officer | Date not provided; follows consultation |
| Announcement | Handed to change-communication | Chief People Officer | After the decision |
| Move | Reporting lines change | Chief Operating Officer | 1 April 2027 is the planning assumption, and moves if consultation runs longer |
| Review | Measures read against baseline | Chief Operating Officer | 1 October 2027 |

### Readiness list for the move date

- Reporting lines for 12 positions changed in the HR system.
- Delegation of authority reissued with the decision rights above.
- Approval routes in the purchasing and field service systems updated for regional directors.
- Monthly operations review: owner named.
- Customer escalation contacts reissued to multi-site customers by account managers.

### Risks

| Risk | Owner | Response |
|---|---|---|
| Knowledge of open customer escalations sits in the regional operations manager positions | Regional directors | Written handover of every open escalation before the move |
| Regional directors' spans double while they take on customer decisions | Chief Operating Officer | Review the load after one quarter; the regional planner takes scheduling decisions in full |
| Decisions have no owner between announcement and move | Chief Operating Officer | Current rights stay in force until the move date; said so in the announcement |
| Team lead spans in Germany stay at 12 or 13 | Regional director DE | Separate question, answered before any further change at sites |

### Measures

| Measure | Baseline and source | Target | Review date |
|---|---|---|---|
| Working days from a multi-site customer's change request to the decision, median | 11 (14 requests, July to December 2026, customer request log) | 4, set by the Chief Operating Officer | 1 October 2027 |
| Customer change requests decided at site or region | 3 of 14 (same log) | At least 8 in 10, set by the Chief Operating Officer | 1 October 2027 |
| Lost-time incidents per quarter | 1 in Q4 2026 (safety log) | No rise | 1 October 2027 |

## Sources and assumptions

- Figures: `scripts/spans_layers.py` run on `tavero-positions-2026-12-01.csv`, by department and by country, contractors left out. Option figures: the same script on copies of the export with the proposed positions removed and reporting lines moved.
- Problem evidence and measure baselines: customer request log and safety log, supplied by the Chief Operating Officer's office.
- Representation bodies and legal entities: context file. Nothing in this paper states what any country's law requires.
- Weights, the minimum group size and the targets: set by the named roles. None is a benchmark.
- Not provided: pay data, so no saving is stated; any agreement with a works council that touches restructuring; consultation dates.
- Not looked at: grade and fte columns.
- Assumed, accepted by the user: vacancies kept in; the executive assistant counted in the Chief Executive Officer's span.

## Approval

Approver: Chief Operating Officer. Approving: Option A and the decision-rights matrix, as a proposal for consultation.
Approver: Chief People Officer. Approving: the transition plan and the position mapping.
To confirm: external employment counsel for the Netherlands, Germany and Poland. Confirming: the consultation sequence.
