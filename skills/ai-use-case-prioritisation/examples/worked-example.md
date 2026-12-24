# Worked example: AI use case portfolio

> **Fictional.** Marlund Freight Group, its people, its figures and its suppliers are invented for this example. Every number below is the fictional company's own figure, supplied in its intake material. None is a benchmark, and none should be reused.

# AI use case portfolio: Marlund Freight Group, 2027

Prepared 24 November 2026 for Katrine Lindqvist, Chief Operating Officer (portfolio owner). Status: draft for approval.

Marlund is a contract logistics and freight forwarding company based in Aarhus with 2,350 employees and sites in Denmark, Germany, the Netherlands and Poland. Its 2027 to 2029 company strategy names three objectives: O1, raise on-time-in-full delivery from 93.1% to 96%; O2, cut cost to serve by 8% by the end of 2029; O3, grow contract logistics revenue from €148m to €190m.

## 1. Decisions requested

Six use cases were assessed against scales locked on 3 November. Two are recommended for funding, one for a pilot, one for preparation and two to be stopped. The request is €930,000 of one-off cost and 1,280 Data and AI team days, against an envelope of €985,000 and 1,500 days. The decision that most needs the owner's judgement is UC-05: it is stopped under the locked scale and would reach the pilot threshold under the weights its sponsor asked for on 19 November (see the change log).

| Decision | Use cases | One-off cost | Data and AI team days |
|---|---|---|---|
| Fund | UC-06, UC-01 | €450,000 | 700 |
| Pilot | UC-02 | €410,000 (pilot €180,000, scale-up €230,000 released at the gate) | 520 (260 + 260) |
| Prepare | UC-03 | €70,000 | 60 |
| Refer | none | n/a | n/a |
| Stop | UC-05, UC-04 | n/a | n/a |

## 2. Portfolio table

| Rank | ID | Use case | Sponsor | Net yearly benefit (grade) | Value | Feasibility | Tier | Decision | Rule applied |
|---|---|---|---|---|---|---|---|---|---|
| 1 | UC-06 | Carrier invoice audit | Lucas Brandt, Head of Procurement | €527,760 (E) | 4.3 | 3.75 | 3 | Fund | Both thresholds met, benefit graded E |
| 2 | UC-02 | Shipment status agent | Jonas Friis, Head of Customer Service | €420,260 (A) | 4.3 | 3.25 | 2 | Pilot | Value met; the resolution rate behind the benefit is an assumption |
| 3 | UC-01 | Customs document extraction | Petra Nowak, Head of Customs | €375,200 (E) | 3.8 | 3.75 | 2 | Fund | Both thresholds met, benefit graded E |
| 4 | UC-03 | Warehouse slotting optimisation | Sofie Maes, Warehouse Operations Director | €868,800 (E) | 3.9 | 2.75 | 3 | Prepare | Value met; feasibility blocked by item master data |
| 5 | UC-05 | Sales proposal drafting | Daniel Aubert, Chief Commercial Officer | €78,560 (A) | 2.9 | 4.25 | 3 | Stop | Value below 3.5 |
| 6 | UC-04 | CV screening for seasonal hiring | Emil Hartmann, HR Director | €55,000 (E) | 2.4 | 3.0 | 1 | Stop | Value below 3.5 and tier 1 |

Ties (scores within 0.3): UC-06 and UC-02 are tied on value and separated by feasibility. UC-03 and UC-01 are tied on value (3.9 and 3.8); UC-01 ranks higher on feasibility.

Start order: dependency overrides rank. UC-06 builds from July 2027, after its rate cards are digitised, so that the team's 750 days per half year are not exceeded: UC-01, the UC-02 pilot and the UC-03 fix take 700 days in the first half; UC-06 and the UC-02 scale-up take 580 in the second.

Sensitivity: with net benefit at 40% and time to value at 30%, the value scores become UC-06 4.3, UC-02 4.3, UC-01 3.9, UC-03 3.7, UC-05 3.2, UC-04 2.6. No decision changes.

## 3. Kill criteria

| ID | Metric and how measured | Threshold | Decision date | Decider | Unspent money goes to |
|---|---|---|---|---|---|
| UC-06 | Extra overbilling recovered, counted as carrier credit notes received in the six months from go-live (1 January to 30 June 2028), from the finance ledger | Stop below €120,000. Arithmetic: the net benefit leaves band 3 below €150,000 a year; (€150,000 + €90,000 run cost) ÷ 2 = €120,000 for a half year | 15 July 2028 | Tomasz Wierzba, Chief Financial Officer | Portfolio reserve |
| UC-01 | Minutes of keying and checking per declaration, from a two-week time study run by the finance controller in September 2027 | Stop above 4.4 minutes. Arithmetic: band 3 needs a counted benefit of €246,000 (€150,000 + €96,000); ÷ €38 = 6,474 hours; × 60 ÷ 186,000 declarations = 2.1 minutes saved; 6.5 − 2.1 = 4.4 | 30 September 2027 | Katrine Lindqvist, COO | Portfolio reserve |
| UC-01 | Share of declarations amended after filing, from the customs system | Stop if above the 1.8% measured for October to December 2026 | 30 September 2027 | Katrine Lindqvist, COO | Portfolio reserve |
| UC-02 | Share of in-scope enquiries closed without a person writing the reply, from the ticket system, pilot segment only | Stop below 40%. The net benefit leaves band 3 below 28.8% ((€150,000 + €148,000) ÷ €1,033,200); the COO set 40% to leave a margin for harder customer segments. At 40% the net benefit is €265,280 | 30 June 2027 | Katrine Lindqvist, COO | Scale-up budget of €230,000 is not released |
| UC-02 | Wrong-status replies in the reviewed sample | Stop above 1.0% | 30 June 2027 | Katrine Lindqvist, COO | As above |
| UC-03 | Share of active stock-keeping units with measured dimensions in the item master | Do not re-score below 95% | 30 September 2027 | Sofie Maes proposes; Katrine Lindqvist decides | The €70,000 covers measurement only |

## 4. Capacity check

| | Requested | Envelope | Remaining |
|---|---|---|---|
| One-off cost | €930,000 | €985,000 for use cases, within the €2.4m AI change budget for 2027 | €55,000 |
| Data and AI team days | 1,280 | 1,500 | 220 |

Nothing was cut to fit. UC-02's scale-up is counted as committed because it would fall in the second half of 2027.

## 5. Tier 1 and tier 2 conditions

| ID | Tier | Trigger | Condition before work starts | Owner | Due |
|---|---|---|---|---|---|
| UC-02 | 2 | Replies reach customers without a person approving each one (from the limited-autonomy stage); acts in the mailbox and the ticket system | Risk register entries; a rollout plan before any live reply | Jonas Friis | 31 January 2027 |
| UC-01 | 2 | Sits inside a regulated process (customs declarations) | Risk register entries before go-live | Petra Nowak | 28 February 2027 |
| UC-04 | 1 | Output would be used in recommendations about individual applicants | Stopped. If resubmitted: legal classification needed first, and works council consultation | Marta Engel, General Counsel | Only if resubmitted |

## Appendix A. Scale lock

Set on 3 November 2026 by Katrine Lindqvist (COO) and Tomasz Wierzba (CFO), before scoring on 17 November 2026.

**Value**

| Dimension | Weight | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Net yearly benefit | 50% | Under €50,000 | €50,000 to under €150,000 | €150,000 to under €400,000 | €400,000 to under €1m | €1m or more |
| Strategic fit | 30% | Serves none of O1 to O3 | | Supports one indirectly | | Moves the measure of one directly |
| Time to first measured value | 20% | Over 12 months | Over 9 to 12 | Over 6 to 9 | Over 3 to 6 | 3 months or less |

**Feasibility**: four dimensions at 25% each, default anchors from the method.

**Thresholds**: fund at value ≥ 3.5 and feasibility ≥ 3.0.

**Change log**

| Date | Change requested | By | Reason given | Effect | Outcome |
|---|---|---|---|---|---|
| 19 November 2026 | Raise time to value to 40%, net benefit to 30% | Daniel Aubert, CCO | "Speed matters more in a first year" | UC-06 4.3, UC-02 4.3, UC-01 4.0, UC-03 3.5, UC-05 3.5, UC-04 2.8. UC-05 would reach the threshold and, with an A-graded benefit, become a pilot | Declined by the COO and CFO on 21 November: the lock weights booked benefit highest on purpose. Both rankings are kept here. UC-05 may be bought from the sales budget outside the portfolio and would still be listed in the AI system inventory |

## Appendix B. Intake forms

### UC-06 Carrier invoice audit

| Field | Entry |
|---|---|
| Sponsor and business owner | Lucas Brandt, Head of Procurement |
| Problem | Carrier invoices are checked against agreed rates on a 12% sample; the rest are paid unchecked |
| What the AI system would do | Read every carrier invoice and rate card, list suspected overbilling for the freight audit team, who decide which claims to raise |
| Strategic objective served | O2 |
| Baseline | 2026 sample audit: overbilling of 0.9% of sampled invoice value; carrier spend €78m (finance ledger, January to October 2026, annualised by finance) |
| Counted yearly benefit | €617,760 (E). Basis: 0.9% × €78m = €702,000, less €84,240 already recovered through the sample (12% of €702,000). Booked as cash recovered; agreed by Tomasz Wierzba |
| Claimed, not counted | None |
| One-off cost | €240,000 (Data and AI team estimate, 12 November 2026) |
| Yearly run cost | €90,000: software and usage €62,000 (supplier quote of 6 November 2026), audit team review time €28,000 |
| Net yearly benefit | €617,760 − €90,000 = €527,760 |
| Time to first measured value | 6 months from the start of the build |
| Data and AI team days | 320 |
| Data | Invoices in the finance system; rate cards for 40% of carriers exist only as PDF |
| Dependencies | Rate card digitisation, due 30 June 2027 |
| Risk tier and trigger | 3: internal, a person decides every claim |
| Legal classification | Not needed at this tier |

Scores: net benefit 4 (€527,760); fit 5 (cash recovery lowers cost to serve directly); time 4 (6 months). Value = 0.5×4 + 0.3×5 + 0.2×4 = **4.3**. Data 3 (rate cards partly PDF, fix owned by procurement); process 4; people 3 (team capacity contested with UC-01); adoption 5 (audit team asked for it). Feasibility = 15 ÷ 4 = **3.75**.

### UC-02 Shipment status agent

| Field | Entry |
|---|---|
| Sponsor and business owner | Jonas Friis, Head of Customer Service |
| Problem | Customer service spends most of its time answering "where is my shipment" emails |
| What the AI system would do | An AI agent reads status enquiries, looks up the shipment in the transport management system and replies to the customer |
| Strategic objective served | O2 |
| Baseline | 410,000 status enquiries a year; 4.2 minutes average handling time (ticket system, November 2025 to October 2026) |
| Counted yearly benefit | €568,260 (A). Basis: 410,000 × 4.2 minutes = 28,700 hours; 55% closed without a person = 15,785 hours; × €36 loaded hourly cost. Volume and handling time are measured; the 55% is the supplier's claim, so the figure is graded A. Booked as nine customer service vacancies not filled in 2027; agreed by Tomasz Wierzba on condition the pilot confirms the rate |
| Claimed, not counted | Higher customer satisfaction; no baseline survey exists |
| One-off cost | €410,000: pilot €180,000, scale-up €230,000 |
| Yearly run cost | €148,000: software and usage €104,000 (supplier quote of 10 November 2026), reviewer time €44,000 |
| Net yearly benefit | €568,260 − €148,000 = €420,260 |
| Time to first measured value | 5 months |
| Data and AI team days | 520 |
| Data | Shipment events in the transport management system, available through its interface |
| Dependencies | Agent identity and logging on the platform; contact lists per customer account |
| Risk tier and trigger | 2: replies reach customers; acts in the mailbox and ticket system |
| Legal classification | Not needed at this tier. General Counsel asked to confirm the customer notice wording |

Scores: net benefit 4; fit 5; time 4. Value = **4.3**. Data 4; process 3 (reply process documented, sending interface untested); people 3; adoption 3 (team consulted, concerns about job security open). Feasibility = 13 ÷ 4 = **3.25**.

### UC-01 Customs document extraction

| Field | Entry |
|---|---|
| Sponsor and business owner | Petra Nowak, Head of Customs |
| Problem | Eleven clerks key data from commercial invoices and packing lists into declarations by hand |
| What the AI system would do | Extract the declaration fields from the documents; a clerk checks and files |
| Strategic objective served | O2 |
| Baseline | 186,000 declarations a year; 6.5 minutes keying and checking per declaration (time study, September 2026) |
| Counted yearly benefit | €471,200 (E). Basis: owner's estimate of 2.5 minutes after the change, from a three-day trial on 400 declarations; 4 minutes × 186,000 = 12,400 hours × €38. Booked as four clerk hires planned for 2027 not made; agreed by Tomasz Wierzba |
| Claimed, not counted | Fewer customs penalties; no figure given |
| One-off cost | €210,000 |
| Yearly run cost | €96,000 (supplier quote of 4 November 2026, including support) |
| Net yearly benefit | €471,200 − €96,000 = €375,200 |
| Time to first measured value | 4 months |
| Data and AI team days | 380 |
| Data | Scanned and emailed documents; 2026 declarations available as checked examples |
| Dependencies | None |
| Risk tier and trigger | 2: regulated process |
| Legal classification | Not needed at this tier |

Scores: net benefit 3; fit 5; time 4. Value = 1.5 + 1.5 + 0.8 = **3.8**. Data 4; process 4; people 3; adoption 4. Feasibility = **3.75**.

### UC-03 Warehouse slotting optimisation

| Field | Entry |
|---|---|
| Sponsor and business owner | Sofie Maes, Warehouse Operations Director |
| Problem | Pickers walk further than they need to because fast-moving items are not stored near dispatch |
| What the AI system would do | Recommend storage locations weekly; site planners approve moves |
| Strategic objective served | O2 |
| Baseline | Travel is 38% of pick time (Kolding time study, 2025); pick labour cost at three sites €9.2m a year (finance) |
| Counted yearly benefit | €1,048,800 (E). Basis: €9.2m × 38% × 30% travel reduction; the 30% is the owner's estimate from a manual re-slot of Kolding zone C in 2025 that cut measured travel in that zone by 33%. Booked as lower agency labour budget; agreed by Tomasz Wierzba |
| Claimed, not counted | None |
| One-off cost | €70,000 for item measurement now; build cost not yet estimated |
| Yearly run cost | €180,000 (owner's estimate) |
| Net yearly benefit | €1,048,800 − €180,000 = €868,800 |
| Time to first measured value | 10 months |
| Data and AI team days | 60 now; 450 for the build |
| Data | Dimensions missing for 31% of active items in the item master (data quality report, October 2026) |
| Dependencies | Item master fix |
| Risk tier and trigger | 3 |
| Legal classification | Not needed at this tier |

Scores: net benefit 4; fit 5; time 2. Value = 2.0 + 1.5 + 0.4 = **3.9**. Data 2; process 3; people 2 (no capacity before the fourth quarter); adoption 4. Feasibility = 11 ÷ 4 = **2.75**.

### UC-05 Sales proposal drafting

| Field | Entry |
|---|---|
| Sponsor and business owner | Daniel Aubert, Chief Commercial Officer |
| Problem | Proposals take long to write and reuse little |
| What the AI system would do | Draft proposals from past proposals and the rate tool; the account manager edits and sends |
| Strategic objective served | O3, indirectly |
| Baseline | 1,900 proposals a year (CRM). Time per proposal "about 3.1 hours" is the sponsor's figure; not measured |
| Counted yearly benefit | €118,560 (A). Basis: 1.2 hours saved × 1,900 = 2,280 hours × €52. Booked as time redeployed to named key accounts; agreed by Daniel Aubert |
| Claimed, not counted | €2.1m revenue from a higher win rate. No baseline win rate by proposal type, no evidence for the uplift, and no budget owner will book it |
| One-off cost | €55,000 |
| Yearly run cost | €40,000 |
| Net yearly benefit | €118,560 − €40,000 = €78,560 |
| Time to first measured value | 2 months |
| Data and AI team days | 90 |
| Data | Past proposals on the shared drive |
| Dependencies | None |
| Risk tier and trigger | 3 |
| Legal classification | Not needed at this tier |

Scores: net benefit 2; fit 3; time 5. Value = 1.0 + 0.9 + 1.0 = **2.9**. Data 4; process 4; people 4; adoption 5. Feasibility = **4.25**.

### UC-04 CV screening for seasonal hiring

| Field | Entry |
|---|---|
| Sponsor and business owner | Emil Hartmann, HR Director |
| Problem | Recruiters screen several thousand applications before each peak season |
| What the AI system would do | Rank applications for recruiters |
| Strategic objective served | O3, weakly |
| Baseline | 2,500 recruiter hours per year on screening (HR estimate from two seasons) |
| Counted yearly benefit | €85,000 (E). Basis: 2,500 hours × €34. Booked as lower temporary recruiter spend; agreed by Emil Hartmann |
| Claimed, not counted | None |
| One-off cost | Not provided |
| Yearly run cost | €30,000 (supplier list price given by the sponsor) |
| Net yearly benefit | €85,000 − €30,000 = €55,000 |
| Time to first measured value | 4 months |
| Data and AI team days | Not provided |
| Data | Applications in the recruiting system |
| Dependencies | Works council consultation not started |
| Risk tier and trigger | 1: recommendations about individuals |
| Legal classification | Needed if resubmitted; owner Marta Engel, General Counsel |

Scores: net benefit 2; fit 2; time 4. Value = 1.0 + 0.6 + 0.8 = **2.4**. Data 3; process 4; people 3; adoption 2 (works council not consulted). Feasibility = **3.0**.

## Sources and assumptions

- Figures: intake submissions from the six sponsors (10 to 14 November 2026); finance ledger extract (January to October 2026); ticket system report (November 2025 to October 2026); customs time study (September 2026); Kolding time study (2025); item master data quality report (October 2026); supplier quotes dated in the forms.
- Not provided: one-off cost and team days for UC-04; build cost for UC-03.
- Assumptions: the 55% resolution rate for UC-02 and the 1.2 hours saved for UC-05 are unmeasured and graded A.
- Not verified by the agent: the supplier quotes and the finance annualisation of carrier spend were taken as given.

**Approval:** Katrine Lindqvist, Chief Operating Officer, approves the decisions in section 1, the kill criteria in section 3 and the conditions in section 5.
