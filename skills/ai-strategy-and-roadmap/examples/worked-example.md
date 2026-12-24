# Worked example: AI strategy and roadmap

> **Fictional.** Marlund Freight Group, its people, its figures and its suppliers are invented for this example. Every number below is the fictional company's own figure from its own documents. None is a benchmark, and none should be reused.

# Marlund Freight Group AI strategy, 2027 to 2029

Prepared 8 December 2026 for Katrine Lindqvist, Chief Operating Officer (executive sponsor). Status: draft for approval by the executive team on 16 December 2026 and the board on 21 January 2027.

## Ambition

By the end of 2029, AI handles the routine part of Marlund's three highest-volume document and enquiry flows, and Marlund can show any customer how its AI systems are controlled.

| Measure | Serves objective | Baseline | Target | By |
|---|---|---|---|---|
| Net yearly benefit from AI, measured by finance | O2: cut cost to serve by 8% (€7.68m of €96.0m) | €0 (December 2026) | €3.0m run rate | 31 December 2029 |
| Live AI systems in customer-facing or regulated work that have a named risk owner, register entries and a tested stop | O1: on-time-in-full to 96%; O3: contract logistics revenue to €190m | 0 of 2 | All | 30 June 2027, then held |
| Data fit for automated use: active items with measured dimensions; carriers with digital rate cards | O2 | 69%; 60% | 95%; 100% | 30 September 2027; 30 June 2027 |

## Choices

**We will concentrate on:**
- Document-heavy back-office flows (customs declarations, carrier invoices). Volumes and baselines are measured and a person checks every output.
- Routine customer enquiries, starting with shipment status: 410,000 a year, the largest measured volume in customer service.
- Warehouse planning, but only once item data is fixed.

**We will not, in this period:**
- Use AI in decisions about individual employees or applicants. HR proposed CV screening and Fleet uses a driver-scoring feature; the value is low, the works council has not been consulted, and legal classification is open.
- Use AI in pricing or quoting before the November 2028 review. The Chief Commercial Officer proposed it; there is no baseline win rate to measure against.
- Train or fine-tune our own models. The Data and AI team proposed its own arrival-time model; nine people are better spent configuring bought components and evaluating output.

## Roadmap

| Phase | Dates | Delivers | Depends on | Gate: evidence, decider, what is released |
|---|---|---|---|---|
| 1. Foundations and first proof | January to June 2027 | Customs extraction live (May); status agent pilot; AI system inventory and risk register; agent identity and logging; item measurement; rate cards digitised | Board approval, 21 January | G1, 30 June: status agent kill criteria met, inventory complete. COO decides. Releases status agent scale-up and invoice audit build |
| 2. Scale what is proven | July to December 2027 | Status agent in all segments; invoice audit built; slotting re-scored; second intake | G1; rate cards | G2, 15 December: measured benefit against graded figures. Portfolio board proposes, CFO decides. Releases the 2028 budget |
| 3. Warehouse and second wave | 2028 | Invoice audit live (January); slotting, if re-scored above threshold; use cases from the second intake | G2; item data at 95% | G3, December 2028: run rate against the €3.0m path |
| 4. Operate at scale | 2029 | Direction only: close the remaining gap to €3.0m; controls evidence available to customers on request | G3 | Review against the ambition, December 2029 |

## Operating model

- **Portfolio decisions:** AI portfolio board, chaired by the COO, monthly; decides intake, gates and kills.
- **Benefit and risk ownership:** the head of the business function whose process changes.
- **Build and run:** the Data and AI team configures bought components on one shared platform; IT runs them. No AI purchase outside the intake.
- **Funding:** released by the CFO gate by gate.
- **Risk oversight:** the Head of Data and AI keeps the inventory and register; owners review quarterly; the board sees a summary twice a year.
- **Strategy review:** every November with the intake; earlier if a gate fails, after a serious incident, or on the General Counsel's advice.

## Budget

€2.4m change budget for 2027, of which €985,000 is for use cases and €1,315,000 builds data, platform, skills and governance that every later use case will use; €100,000 is reserve. Run cost at steady state for the three approved use cases is €334,000 a year, already deducted from the benefits below. Approved net benefits: €902,960 a year graded as estimates, and €420,260 graded as an assumption until the pilot reports.

## Decisions requested

1. Executive team, 16 December 2026: approve the ambition, the three exclusions and the 2027 budget.
2. Executive team, 16 December 2026: decide whether depot managers stop using driver scores in performance conversations until the General Counsel has classified the feature.
3. Board, 21 January 2027: approve the strategy and note that 2028 and 2029 budgets are indicative.

---

# Appendix

## A. Objectives this strategy serves

| Objective | Measure and date | Source |
|---|---|---|
| O1 Reliability | On-time-in-full from 93.1% to 96% by end 2029 | Company strategy 2027 to 2029, page 4 |
| O2 Cost | Cost to serve down 8% by end 2029, from €96.0m in 2026 | Company strategy, page 5; finance |
| O3 Growth | Contract logistics revenue from €148m to €190m by end 2029 | Company strategy, page 6 |

## B. Starting point

| Area | What exists today | Evidence |
|---|---|---|
| Use cases | Two AI features live inside purchased software: arrival-time prediction in the transport management system, and driver scoring in the fleet telematics system. Three use cases approved for 2027, one in preparation, two stopped | AI use case portfolio, 24 November 2026; stated by Helene Vos, Chief Information Officer |
| Data | Shipment events available through an interface. Item dimensions missing for 31% of active items. Rate cards for 40% of carriers exist only as PDF | Data quality report, October 2026; procurement |
| Platform and security | No way to give an AI system its own identity; no central log of AI actions; no test set for output quality | Stated by Helene Vos |
| People | Data and AI team of nine, 1,500 delivery days a year. No one trained to evaluate AI output. No reviewers trained in customer service or customs | Stated by Anders Rehn, Head of Data and AI |
| Governance | Acceptable-use policy for public AI tools issued September 2026. No inventory, no register, no incident path for AI | Policy document; stated by Anders Rehn |
| Suppliers | The status agent and customs extraction would both run on one supplier's service | Supplier quotes, November 2026 |

## C. Capability gaps

| Gap | Blocks | Owner | Closed by (roadmap item) |
|---|---|---|---|
| Item dimensions missing for 31% of active items | Warehouse planning | Sofie Maes, Warehouse Operations Director | Item measurement, phase 1 and 2 |
| Rate cards not digital for 40% of carriers | Invoice audit | Lucas Brandt, Head of Procurement | Rate card digitisation, phase 1 |
| No agent identity, action log or output test set | Customer enquiries | Helene Vos, CIO | Platform work, phase 1 |
| No trained reviewers; managers cannot challenge AI output | Back-office flows, customer enquiries | Emil Hartmann, HR Director | Training for 150 managers and reviewers, phase 1 and 2 |
| No AI system inventory, register or incident path | All focus areas; the second ambition measure | Anders Rehn | Inventory and register, phase 1 |
| Two approved use cases depend on one supplier | Back-office flows, customer enquiries | Anders Rehn | Supplier evaluation and exit terms before G1 |

## D. Use cases on the roadmap

| ID | Use case | Decision from prioritisation | Net yearly benefit (grade) | Phase | Business owner |
|---|---|---|---|---|---|
| UC-01 | Customs document extraction | Fund | €375,200 (E) | 1 | Petra Nowak, Head of Customs |
| UC-02 | Shipment status agent | Pilot | €420,260 (A) | 1, scale in 2 | Jonas Friis, Head of Customer Service |
| UC-06 | Carrier invoice audit | Fund | €527,760 (E) | 2, live in 3 | Lucas Brandt |
| UC-03 | Warehouse slotting optimisation | Prepare | €868,800 (E), not approved | 3 if re-scored | Sofie Maes |

Path to the €3.0m target: €902,960 approved and graded E; €420,260 graded A; €868,800 in preparation. Together €2,192,020. The remaining €807,980 has no use case behind it and must come from the second intake in November 2027.

## E. Gates

| Gate | Date | Evidence required | Decider | If passed | If not |
|---|---|---|---|---|---|
| G1 | 30 June 2027 | Status agent: at least 40% of in-scope enquiries closed without a person, wrong-status replies at or below 1.0%. Inventory lists every AI system including features in purchased software. Rate cards 100% digital | Katrine Lindqvist | €230,000 scale-up; invoice audit build starts | Status agent stops; scale-up money goes to reserve; invoice audit waits for rate cards |
| G2 | 15 December 2027 | Finance-measured benefit of UC-01 and UC-02 against their graded figures; UC-01 kill check of 30 September; UC-03 re-score; second-intake portfolio | Tomasz Wierzba, CFO, on the portfolio board's proposal | 2028 change budget | 2028 budget limited to run cost and committed builds |
| G3 | December 2028 | Run rate against the path to €3.0m; register review | Tomasz Wierzba | 2029 budget | Strategy review brought forward |

## F. Budget detail

| Line | 2027 | 2028 | 2029 | What it buys | Source |
|---|---|---|---|---|---|
| Use cases | €985,000 | Not provided | Not provided | UC-01, UC-02, UC-06, UC-03 fix; €55,000 unallocated | Portfolio capacity check |
| Data foundations | €620,000 | Not provided | Not provided | Rate card digitisation; shared data access for shipment, invoice and item data | CIO budget submission, 2 December 2026 |
| Platform and security | €380,000 | Not provided | Not provided | Agent identity, action log, output test sets | CIO budget submission |
| Skills and adoption | €190,000 | Not provided | Not provided | Training for 150 managers and reviewers | HR quote, 28 November 2026 |
| Governance and assurance | €125,000 | Not provided | Not provided | Inventory and register; external legal advice; one internal audit review | General Counsel and internal audit estimates |
| Reserve | €100,000 | | | | CFO |
| **Total change** | **€2,400,000** | €2.0m indicative | €2.0m indicative | | Approved by the executive team for 2027; 2028 and 2029 are the CFO's planning figure, not approved |
| Run cost at steady state | €334,000 a year for UC-01, UC-02 and UC-06 | | | | Supplier quotes in the intake forms |

Capacity: phase 1 needs 700 of the 750 Data and AI team days available per half year; phase 2 needs 580.

## G. Legal and regulatory points to confirm

| Point | Why it matters to the roadmap | Owner | Due |
|---|---|---|---|
| Classification of the driver-scoring feature under the EU AI regulation | Decision 2; the first exclusion | Marta Engel, General Counsel | 31 January 2027 |
| Customer notice wording for the status agent | Pilot start | Marta Engel | 31 January 2027 |
| Which application dates of the regulation matter for Marlund's systems: confirm with legal | Timing of governance work in phases 1 and 2 | Marta Engel | 28 February 2027 |

## H. Pilot-list test

| # | Test | Result | Evidence |
|---|---|---|---|
| 1 | Traceability | Pass | Each of the three measures names O1, O2 or O3 |
| 2 | Removal | Pass | Removing the status agent would change the platform line, gate G1 and the second measure |
| 3 | Exclusion | Pass | Three exclusions, each proposed by a named executive or team |
| 4 | Lasting capability | Pass | Data and platform lines (€1.0m) serve at least two use cases each |
| 5 | Ownership of scale | Pass | The portfolio board decides at G1; the business owner runs the scaled service |
| 6 | Budget shape | Pass | Use cases are €985,000 of €2.4m |

## Sources and assumptions

- Documents used: company strategy 2027 to 2029; AI use case portfolio of 24 November 2026; data quality report, October 2026; CIO budget submission of 2 December 2026; HR quote of 28 November 2026; supplier quotes in the intake forms.
- Stated in conversation, not documented: platform, people and governance starting points (Helene Vos, Anders Rehn).
- Not provided: the split of the 2028 and 2029 budgets; a contribution target for O1 or O3.
- Not verified by the agent: the €96.0m cost to serve was taken from finance as given.

**Approval:** Katrine Lindqvist, Chief Operating Officer, approves the draft for submission. The executive team approves the ambition, the choices, the gates and the 2027 budget. The board approves the strategy.
