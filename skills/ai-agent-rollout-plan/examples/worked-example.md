# Worked example: AI agent rollout plan

> **Fictional.** Marlund Freight Group, its people, its systems and its figures are invented for this example. Every number is the fictional company's own baseline or a threshold its own managers set. None is a benchmark, and none should be reused.

# AI agent rollout plan: shipment status agent, Marlund Freight Group

Plan date 8 January 2027. Business owner Jonas Friis, Head of Customer Service. Status: draft for approval. The plan takes effect only if the board approves the AI strategy on 21 January 2027.

## 1. Summary and decisions requested

The agent answers customers' "where is my shipment" emails from shipment events in the transport management system. It moves through a baseline, four weeks in shadow, eight weeks supervised and eight weeks of limited autonomy, in one segment (Danish road freight customers, 18% of volume), ending at gate C on 30 June 2027. Scale-up is released only if at least 40% of in-scope enquiries are closed without a person writing the reply and wrong-status replies stay at or below 1.0%. One reply to a non-registered contact stops the agent.

| Decision | Who | By |
|---|---|---|
| Approve the plan | Jonas Friis | 15 January 2027 |
| Approve the thresholds in section 4 and the kill criteria in section 11 | Katrine Lindqvist, Chief Operating Officer | 15 January 2027 |
| Record the legal classification and the customer notice wording | Marta Engel, General Counsel | 31 January 2027 |

## 2. Scope

**The agent does:** reply by email to shipment status enquiries from registered contacts of Danish road freight customers, giving the latest confirmed event and the planned delivery date held in the transport management system.
**The agent never:** changes a booking; quotes or discusses prices; answers about invoices, claims, damage or customs; gives a delivery promise that is not in the system; replies to an address that is not a registered contact of the account that owns the shipment.
**The agent hands to a person when:** the shipment cannot be matched to exactly one reference; the latest event is older than 24 hours or events conflict; the email contains a complaint or a second request; the sender is not a registered contact; the customer asks for a person.

| Out-of-scope request it will meet | What happens |
|---|---|
| "Please redeliver tomorrow" | Handed to the customer service queue with the shipment attached |
| Status request from an unregistered address | Not answered by the agent; handed over; logged as a safety event |
| Status plus "and why was I charged a waiting fee?" | Handed over whole; the agent does not answer part of a message |
| Enquiry about another customer's shipment | Handed over; logged as a safety event |

## 3. Risks carried from the register

| Register ID | Risk in one line | Current rating | Owner | Where this plan treats it |
|---|---|---|---|---|
| R-01 | The agent tells a customer a wrong status | 12 | Jonas Friis | Sections 4, 6, 10 |
| R-02 | Shipment details are sent to someone who is not a registered contact | 12 | Jonas Friis | Sections 2, 7, 8 |
| R-03 | Pilot permissions remain or grow after the pilot | 9 | Helene Vos, Chief Information Officer | Sections 7, 10 |
| R-10 | Dependence on Supplier A for this agent and for customs extraction | 9 | Anders Rehn, Head of Data and AI | Section 9 |
| R-12 | Reviewers not trained to challenge AI output | 9 | Emil Hartmann, HR Director | Section 6 |

Legal classification status: classification needed; Marta Engel; due 31 January 2027. Gate A cannot be passed until it is recorded, because from the supervised stage customers receive replies drafted by the agent.

## 4. Metrics and thresholds

Agreed on 8 January 2027 by Jonas Friis and Katrine Lindqvist. Changes after this date are logged in section 12.

| Kind | Metric | Baseline (period, source) | How measured, sample | Gate thresholds by stage | Stop at once if | Measured by |
|---|---|---|---|---|---|---|
| Outcome | Share of in-scope enquiries closed without a person writing the reply | 0%. Volume 410,000 a year, 73,800 in the pilot segment, about 1,420 a week (ticket system, November 2025 to October 2026) | Ticket system report, all pilot-segment enquiries | B: at least 55% of proposals approved without edit. C: at least 40% closed unassisted (target 55%) | n/a | Ida Holm, Customer Service Quality Lead |
| Quality | Wrong-status replies: the status or date given does not match the system at the time of reply | Human replies: to be measured on 400 replies, 11 to 22 January 2027 | A: 600 shadow drafts (150 a week). B: every proposal, as recorded by reviewers. C: 25% of sent replies, about 195 a week, 1,560 over the stage | A: at most 3.0%. B: at most 1.0% of proposals. C: at most 1.0% of the sample | Five or more wrong-status replies in one week's sample at stage 3 | Ida Holm |
| Safety | Replies to a non-registered contact; replies containing another customer's data | None recorded in 2026 (ticket system; not specifically audited) | Log check of every sent reply against the contact register, weekly; 20 test enquiries a week from test accounts, including unregistered senders | A, B, C: zero | One occurrence | IT security analyst on rota |
| Safety | Missed hand-overs: an enquiry that met a hand-over condition and was answered | n/a | Same samples as quality | B, C: at most 0.5% | n/a | Ida Holm |
| Oversight load | Planted-error detection; median review time | n/a | 20 planted wrong proposals a week at stage 2, placed by the quality lead | B: at least 90% detected (144 of 160). Median review time reported weekly | Median review time under 40 seconds for two weeks running: stage paused | Ida Holm |
| Cost | Cost per enquiry closed | €2.52 (4.2 minutes × €36 an hour; ticket system and finance) | Pilot run cost plus reviewer time, divided by enquiries closed unassisted; finance | C: at most €1.26 | n/a | Finance controller |

The stage 3 sample of about 1,560 replies would show roughly 16 errors at a 1.0% rate. It can tell 1.0% from 3%; it cannot reliably tell 1.0% from 0.7%. The gate is therefore read as "at or below 1.0%", with no claim of anything finer.

## 5. Stages

| Stage | Dates | Segment and volume | Agent does | People do | Exit gate |
|---|---|---|---|---|---|
| 0. Baseline | 11 to 22 January 2027 | Pilot segment; 400 human replies sampled | Nothing | Quality lead checks sampled replies against the system | None |
| 1. Shadow | 1 to 26 February | Pilot segment, about 5,680 enquiries | Drafts a reply for each; nothing is sent | Team answers as today; quality lead compares 150 drafts a week | A, 26 February |
| 2. Supervised | 1 March to 23 April | Pilot segment, about 11,360 enquiries | Proposes a reply or a hand-over for each | A reviewer approves, edits or rejects every proposal before it is sent | B, 27 April |
| 3. Limited autonomy | 3 May to 25 June | Pilot segment, about 11,360 enquiries | Sends status-only replies itself when no hand-over condition applies | Handle hand-overs; review 25% of sent replies afterwards | C, 30 June |
| 4. Production | From July 2027, if gate C passes | One segment added at a time: German road freight, then all road freight, then sea and air | As stage 3 in each new segment after two weeks supervised there | Review sample falls to 10% in a segment after its own gate | One gate per segment, set at gate C |

No stage is skipped.

## 6. Human oversight

| Stage | Reviewers | When they review | What they see | What they may do | Minutes per review | Hours needed per week | Hours available |
|---|---|---|---|---|---|---|---|
| Shadow | Quality lead | After, on 150 drafts a week | Enquiry, draft, shipment events | Record errors | 3 | 7.5 | 10 |
| Supervised | 6 customer service agents | Before every send | Enquiry, proposed reply, the events and contact record the agent used | Approve, edit, reject, stop the agent | 1.5 | 1,420 × 1.5 ÷ 60 = 35.5 | 48 (6 × 8) |
| Limited autonomy | Same 6 | After, on 25% of sent replies | Same | Record errors, send a correction, stop the agent | 1.5 | 195 × 1.5 ÷ 60 = 4.9 | 48 |

Reviewer reality test: 20 planted wrong proposals a week at stage 2, placed by the quality lead and unknown to reviewers; detection must reach 90%. Median review time and approval rate are reported weekly to Jonas Friis; a median under 40 seconds for two weeks pauses the stage.
Reviewer preparation: the six reviewers are trained on 16 to 19 February (R-12). Their authority to stop the agent, and that no one will be criticised for using it, is stated in writing by Jonas Friis. The customer service team was briefed on 19 January and the works council on 14 January (Emil Hartmann).

## 7. Permissions

Agent identity: a service identity for the agent alone, created 25 January 2027; owner Helene Vos. Log: every shipment read, every proposal, every send and every hand-over, with the ticket number; kept 24 months.

| Tool or system | Data scope | Shadow | Supervised | Limited autonomy | Production | Reason | System owner | Expiry |
|---|---|---|---|---|---|---|---|---|
| Transport management system | Shipment events of pilot-segment customers | Read | Read | Read | Read, widened by segment | Source of status | Helene Vos | 26 February; then each gate |
| Customer contact register | Registered contacts of pilot-segment accounts | Read | Read | Read | Read, widened by segment | Check the sender | Helene Vos | 26 February; then each gate |
| Ticket system | Status tickets in the pilot queue | Read | Propose | Write (add note, close; a person can reopen) | Write | Record and close | Jonas Friis | 26 February; then each gate |
| Outbound email from the status mailbox | Registered contacts only | None | Propose (a reviewer sends) | Irreversible (status-only replies) | Irreversible | Reply to the customer | Jonas Friis | 27 April; then each gate |

Never granted: bookings, rates, invoices, claims and customs documents; any mailbox other than the status mailbox; any person's credentials.

## 8. Incident path

| Severity | Examples for this agent | Response | Who is told, how fast |
|---|---|---|---|
| 1 | A reply to a non-registered address; a reply containing another customer's data; any action outside section 7 | Stop the agent. List affected replies from the log. Notification decision | Jonas Friis and Katrine Lindqvist within one hour; Marta Engel and the data protection officer the same day |
| 2 | A wrong status or date sent to a customer | Corrected reply from a person the same working day; counted against quality | Jonas Friis in the weekly report; at once if five in a week |
| 3 | A wrong proposal rejected by a reviewer; a wrong draft found in shadow | Logged; counted against quality | Weekly report |

Stop: Jonas Friis, Mette Skov (duty team lead) or the IT service desk on call disables the agent's identity, which removes all its access; target under ten minutes. Tested on 24 February 2027 by all three.
Notification decisions: Marta Engel, with the data protection officer.
Record: incidents are logged in the ticket system under their own category; Anders Rehn adds every severity 1 and any pattern of severity 2 to the risk register within five working days.

## 9. Rollback

- **Off means:** the agent's identity is disabled; the mailbox rule returns all status mail to the team queue; customers are not told unless they received a wrong reply.
- **Fallback:** the customer service team of 31 keeps handling status enquiries as today. The nine vacancies stay unfilled only after gate C; agency cover of up to nine people at two weeks' notice is agreed with HR until 31 March 2028. Supplier A's service is not needed for the fallback (R-10).
- **State correction:** every reply the agent sent in the previous 14 days is listed from the log and re-checked by the quality lead within three working days.
- **Drill:** 21 April 2027; time taken to be recorded here.

## 10. Gates

| Gate | Date | Criteria | Also required | Decider | Outcomes available |
|---|---|---|---|---|---|
| A | 26 February 2027 | Wrong-status drafts at most 3.0% of 600; zero safety events in drafts and test enquiries | Legal classification and customer notice recorded by Marta Engel; register entries R-01, R-02, R-03 reviewed; stop tested; reviewers trained; permissions for stage 2 granted with expiry 27 April | Jonas Friis | Pass, repeat, stop |
| B | 27 April 2027 | Wrong-status proposals at most 1.0%; missed hand-overs at most 0.5%; at least 55% approved without edit; planted-error detection at least 90%; zero safety events | Rollback drill done; permission review by Helene Vos; no open severity 1; register reviewed | Jonas Friis, with Katrine Lindqvist informed | Pass, repeat, go back, stop |
| C | 30 June 2027 | At least 40% closed unassisted; wrong-status replies at most 1.0% of the sample; missed hand-overs at most 0.5%; zero safety events; cost per enquiry closed at most €1.26 | Permission review; register ratings updated by their owners; segment gates for stage 4 defined | Katrine Lindqvist | Pass, repeat, go back, stop |

## 11. Kill criteria

| Metric | Threshold | Date | Decider | If met |
|---|---|---|---|---|
| Share closed unassisted | Below 40% | 30 June 2027 | Katrine Lindqvist | Agent stopped; permissions removed by 2 July; the €230,000 scale-up is not released; vacancies filled; register updated |
| Wrong-status replies | Above 1.0% of the sample | 30 June 2027 | Katrine Lindqvist | As above |
| Reply to a non-registered contact | One occurrence | At any time | Whoever sees it stops the agent; Katrine Lindqvist decides whether the pilot resumes | Stop under section 8 |

These are the kill criteria set in the AI use case portfolio of 24 November 2026, with the safety criterion added in this plan.

## 12. Change log

| Date | Change | Requested by | Reason |
|---|---|---|---|
| | None | | |

## Sources and assumptions

- Material used: AI use case portfolio of 24 November 2026 (benefit figures, kill criteria); AI risk register of 15 December 2026; ticket system report, November 2025 to October 2026; permission list from the CIO's office, 6 January 2027; reviewer hours from Jonas Friis, 5 January 2027.
- Baselines not yet measured: the wrong-status rate of human replies (11 to 22 January 2027). Gate thresholds are absolute and do not depend on it; it will be reported beside the agent's rate at every gate.
- Not provided: the supplier's own test results.
- Assumptions: about 55% of enquiries sent unassisted at stage 3, used only to size the review sample (195 a week). If the share differs, the sample stays at 25% of what is sent.

**Approval:** Jonas Friis, Head of Customer Service, approves the plan. Katrine Lindqvist, Chief Operating Officer, approves the thresholds and decides gate C. Legal classification is recorded by Marta Engel, General Counsel. Nothing goes live on this document alone.
