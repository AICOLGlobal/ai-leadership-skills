# Worked example: AI risk register

> **Fictional.** Marlund Freight Group, its people, its systems, its risk scale and its figures are invented for this example. Nothing here is a benchmark or a statement about any real company or product, and nothing here is a legal classification.

# AI risk register: Marlund Freight Group

Register date 15 December 2026. Register owner Anders Rehn, Head of Data and AI. Status: draft for approval.

This is a management register. It is not a legal classification of any system and not an audit against any standard.

## Board summary

**Position.** 6 AI systems: 2 vendor-embedded and live, 3 planned, 1 staff use. 12 risks, of which 3 at or above tolerance (1 on a live system, 2 pre-deployment).

**Movement since last review.** First register.

**At or above tolerance**

| ID | Risk in one line | Stage | Current | Owner | Treatment and date |
|---|---|---|---|---|---|
| R-08 | Driver scores from the telematics system are used in performance conversations with no assessment of the effect on drivers | Live | 16 | Ruben Dekker, Fleet Director | Avoid: suspend that use until legal classification is recorded. Decision requested 16 December 2026 |
| R-05 | Customs clerks stop checking extracted data once it is usually right | Pre-deployment | 16 | Petra Nowak, Head of Customs | Reduce: seeded errors and sample re-checks in place before go-live in May 2027 |
| R-04 | Extraction misreads a commodity code or customs value and a wrong declaration is filed | Pre-deployment | 15 | Petra Nowak | Reduce: clerk check of every declaration, field-level test before go-live in May 2027 |

**Overdue actions.** None; first register.

**Acceptances in force.** None.

**Legal classification.** Open for three systems. Driver scoring and the shipment status agent: classification needed, Marta Engel, General Counsel, due 31 January 2027. Customs document extraction: not assessed, due 28 February 2027.

**Decisions requested.**
1. Executive team, 16 December 2026: decide whether depot managers stop using driver scores in performance conversations until classification is recorded. The risk owner recommends suspension.
2. Executive team, 16 December 2026: confirm Katrine Lindqvist, Chief Operating Officer, as owner of the AI system inventory and the approval route for new AI features (R-11).
3. Board, 21 January 2027: note that customs document extraction does not go live while R-04 or R-05 is at or above tolerance, unless the executive team records an acceptance.

## 1. Scale and tolerance

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Likelihood | Not expected within three years | Once in three years | Once a year | Several times a year | Monthly or more |
| Impact | Under €25,000; no customer effect | €25,000 to €100,000; one escalated customer complaint | €100,000 to €500,000; a key customer affected; a reportable data incident | €500,000 to €2m; a key customer lost; a regulator investigates; serious effect on employees' rights | Over €2m; loss of an authorisation needed to operate |

Rating = likelihood × impact. Tolerance: 15 or above needs an executive team decision. Review cadence: 15 or above monthly; 10 to 14 quarterly; under 10 twice a year. Source: Marlund enterprise risk policy, 2025 edition.

## 2. AI system inventory

| System | Purpose | Stage | Business owner | Supplier | Data | Acts without approval? | Touches individuals, customers, regulated or safety process? |
|---|---|---|---|---|---|---|---|
| S1 Shipment status agent | Answers customers' status enquiries by email | Planned; pilot from February 2027 | Jonas Friis, Head of Customer Service | Supplier A | Shipment events, customer contacts | From the limited-autonomy stage: sends replies | Customers |
| S2 Customs document extraction | Extracts declaration fields from trade documents | Planned; live May 2027 | Petra Nowak | Supplier A | Commercial invoices, packing lists | No; a clerk files | Regulated process |
| S3 Carrier invoice audit | Lists suspected carrier overbilling | Planned; build from July 2027 | Lucas Brandt, Head of Procurement | Supplier B | Carrier invoices, rate cards | No; the audit team raises claims | No |
| S4 Arrival-time prediction | Predicts arrival times shown to planners and customers | Vendor-embedded, live since 2024 | Nils Carlsen, Head of Transport Planning | Transport management system supplier | Shipment and traffic data | Yes; times are shown to customers | Customers |
| S5 Driver scoring | Scores driving behaviour per driver | Vendor-embedded, live since March 2025 | Ruben Dekker | Telematics supplier | Vehicle telemetry linked to named drivers | Produces scores; depot managers use them | Individuals (employees) |
| S6 Staff use of public generative AI tools | Drafting, summarising, translating | Staff use; an approved assistant has been available since September 2026 | Helene Vos, Chief Information Officer | Various | Whatever staff paste in | n/a | Customers' and employees' data may be entered |

## 3. Register

| ID | System | Risk statement (cause, event, consequence) | AI RMF function | Generative AI risk area | ISO/IEC 42001 ref. (from your copy) | Inherent L×I | Controls operating today (evidence) | Current L×I | Treatment and actions (action owner, due) | Target L×I | Risk owner | Review date | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | S1 | Because the agent composes replies from shipment events that can be late or ambiguous, it could tell a customer a wrong status, leading to wasted collections, claims and loss of trust. | Measure | Confabulation | | 4×3=12 | None; not live | 4×3=12 | Reduce: reviewed sample at every pilot stage, wrong-status threshold as a gate (Jonas Friis, per rollout plan) | 2×3=6 | Jonas Friis | 31 March 2027 | Prioritisation, tier 2 |
| R-02 | S1 | Because the agent replies to the sender of an email, it could send shipment details to someone who is not a registered contact, leading to a confidentiality breach and a reportable data incident. | Manage | Data Privacy | | 3×4=12 | None; not live | 3×4=12 | Reduce: reply only to contacts registered on the account; incident path with a stop (Jonas Friis, before pilot start) | 2×4=8 | Jonas Friis | 31 March 2027 | Prioritisation, tier 2 |
| R-03 | S1 | Because permissions are granted for a pilot and nobody is tasked with removing them, the agent could keep or gain write access beyond its scope, leading to actions in systems that nobody approved. | Govern | | | 3×3=9 | None | 3×3=9 | Reduce: permissions with expiry dates; review at every gate (Helene Vos, 30 June 2027) | 1×3=3 | Helene Vos | 30 June 2027 | Rollout planning |
| R-04 | S2 | Because scanned documents vary in layout and quality, extraction could misread a commodity code or customs value, leading to a wrong declaration, penalties and risk to Marlund's customs authorisation. | Measure | Confabulation | | 3×5=15 | None; not live | 3×5=15 | Reduce: clerk checks every declaration; field-level accuracy test on 2026 declarations before go-live (Petra Nowak, 30 April 2027) | 2×5=10 | Petra Nowak | 15 January 2027 | Prioritisation, tier 2 |
| R-05 | S2 | Because extraction will usually be right, clerks could stop checking it, leading to errors passing unreviewed into filed declarations. | Manage | Human-AI Configuration | | 4×4=16 | None; not live | 4×4=16 | Reduce: seeded errors each week; second-clerk re-check of a sample; results to the Head of Customs monthly (Petra Nowak, 30 April 2027) | 2×4=8 | Petra Nowak | 15 January 2027 | Workshop, 9 December 2026 |
| R-06 | S3 | Because rate cards are complex and some are digitised from PDF, the tool could flag correct invoices as overbilled, leading to wrong claims and disputes with carriers. | Measure | | | 3×2=6 | None; not live | 3×2=6 | Reduce: audit team confirms every claim; precision measured on the first 200 flags (Lucas Brandt, 31 January 2028) | 2×2=4 | Lucas Brandt | 30 June 2027 | Prioritisation |
| R-07 | S4 | Because nobody at Marlund monitors prediction accuracy, predictions could get worse on new lanes without anyone noticing, leading to wrong arrival times given to customers and service penalties. | Measure | | | 4×3=12 | None. The supplier reports no accuracy figures (stated by Nils Carlsen) | 4×3=12 | Reduce: monthly predicted-against-actual report by lane; alert threshold set by transport planning (Nils Carlsen, 31 March 2027) | 2×3=6 | Nils Carlsen | 31 March 2027 | Inventory question 3 |
| R-08 | S5 | Because driver scores were switched on as a product feature and depot managers began using them in performance conversations, decisions affecting individual drivers could rest on scores whose basis and effect were never assessed, leading to employment disputes, works council conflict and regulatory exposure. | Map | | | 4×4=16 | None. No assessment, no consultation record, no guidance to managers | 4×4=16 | Avoid: suspend use in performance conversations until classification is recorded and the works council consulted (Ruben Dekker; decision 16 December 2026) | 1×4=4 | Ruben Dekker | 15 January 2027 | Inventory question 3 |
| R-09 | S6 | Because staff use public AI tools for convenience, customer contracts or personal data could be pasted into a tool outside Marlund's control, leading to a confidentiality breach. | Govern | Data Privacy | | 4×3=12 | Acceptable-use policy of September 2026; e-learning completed by 1,140 of 2,350 staff (learning system report, 30 November 2026); approved assistant available | 3×3=9 | Reduce: complete e-learning; block listed tools on managed devices (Helene Vos, 31 March 2027) | 2×3=6 | Helene Vos | 30 June 2027 | Inventory question 4 |
| R-10 | Organisation | Because S1 and S2 both run on Supplier A's service, an outage or a change of terms could stop customer replies and customs keying support at once, leading to backlog and unplanned cost. | Manage | Value Chain and Component Integration | | 3×3=9 | Manual processes still staffed | 3×3=9 | Reduce: exit and notice terms in both contracts; manual fallback kept staffed to an agreed date (Anders Rehn, 28 February 2027) | 2×3=6 | Anders Rehn | 30 June 2027 | Vendor evaluation of Supplier A, 9 December 2026 |
| R-11 | Organisation | Because nobody owns the AI system inventory or approves new AI features, features could be switched on in purchased software without review, as happened with S5, leading to unmanaged risks found late. | Govern | | | 4×3=12 | None | 4×3=12 | Reduce: name the owner; approval route through the AI portfolio board; inventory question added to software renewals (Katrine Lindqvist, 31 January 2027) | 2×3=6 | Katrine Lindqvist | 31 March 2027 | Inventory work |
| R-12 | Organisation | Because reviewers and managers have not been trained to challenge AI output, oversight roles in S1 and S2 could be filled by people unable to perform them, leading to the errors in R-01 and R-04 going unnoticed. | Govern | Human-AI Configuration | | 3×3=9 | None | 3×3=9 | Reduce: training for 150 managers and reviewers before each system's go-live (Emil Hartmann, HR Director, 30 April 2027 for S2) | 2×3=6 | Emil Hartmann | 30 June 2027 | Strategy capability gaps |

The ISO/IEC 42001 column is blank because Marlund has not supplied a copy of the standard.

## 4. Acceptances

None.

## 5. Legal classification log

| System | Why it is on this log | Status | Legal owner | Due or completed | Result as recorded by the legal owner (document reference) |
|---|---|---|---|---|---|
| S5 Driver scoring | Scores relate to individual employees and are used in performance conversations | Classification needed | Marta Engel, General Counsel | 31 January 2027 | |
| S1 Shipment status agent | Customers will correspond with an AI system; raised by Jonas Friis | Classification needed | Marta Engel | 31 January 2027 | |
| S2 Customs document extraction | Sits in a regulated process | Not assessed | Marta Engel | 28 February 2027 | |

## 6. Coverage check

| By function | Govern | Map | Measure | Manage |
|---|---|---|---|---|
| Entries | 4 | 1 | 4 | 3 |

By owner: Jonas Friis 2; Helene Vos 2; Petra Nowak 2; Lucas Brandt 1; Nils Carlsen 1; Ruben Dekker 1; Anders Rehn 1; Katrine Lindqvist 1; Emil Hartmann 1. By system: S1 3; S2 2; S3 1; S4 1; S5 1; S6 1; organisation 3.

Findings: only one Map entry. For the three planned systems, who is affected and how was covered in the intake forms; for S4 it has not been examined, and the owner is asked to do so by 31 March 2027. No owner holds more than a third of the entries. Every system has at least one entry.

## Sources and assumptions

- Material used: AI use case portfolio of 24 November 2026; vendor evaluation of Supplier A, 9 December 2026; inventory interviews with the six business owners, 1 to 9 December 2026; risk workshop of 9 December 2026; learning system report of 30 November 2026; enterprise risk policy, 2025 edition.
- Not supplied: an incident log (none is kept for AI); the text of ISO/IEC 42001; the telematics supplier's description of how driver scores are calculated.
- Controls taken as operating on the user's statement, without evidence seen: "manual processes still staffed" in R-10.
- All ratings were proposed by the agent on Marlund's scale and confirmed by the risk owners on 11 and 12 December 2026.

**Approval:** Anders Rehn, Head of Data and AI, approves the register. Katrine Lindqvist, Chief Operating Officer, approves the board summary and takes the decisions requested to the executive team and the board. Legal classification is recorded only by Marta Engel, General Counsel.
