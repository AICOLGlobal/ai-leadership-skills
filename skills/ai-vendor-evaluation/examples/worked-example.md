# Worked example

This example is fictional. Tavero Industrial Services, the three vendors, their products, their documents, the people and every figure are made up. It shows one complete artefact built on [the template](../assets/template.md).

---

# AI vendor evaluation: drafting and routing replies to customer service email

Status: Draft for approval.

## Use and stakes

Tavero's customer service team (24 agents and 3 leads in the Netherlands, Germany and Poland) answers about 9,400 emails a month from business customers about service visits, invoices and contract changes. The product would sort each email into one of 14 categories and draft a reply that an agent reads, edits and sends. Emails contain names and business contact details of customers' staff, site addresses and contract terms. A wrong category delays the answer. A wrong draft that an agent sends could confirm a visit, price or contract term that is not true.

Vendors in scope: Corvessa Assist (Vendor A), Brightquay Reply (Vendor B), Nordhalm Desk (Vendor C).
Baseline, the current process: 81% of emails routed to the right category at first touch (audit of 300 tickets, Q3 2026, Head of Customer Service). Drafting baseline: not applicable, agents write every reply.

## Requirements, frozen on 2 November 2026 by the Head of Customer Service and the Chief Technology Officer

Seen before the freeze: the Head of Customer Service had seen a Vendor B demo at a trade fair in September 2026. No prices had been seen.

### Knock-outs

| # | Condition | Evidence that shows a pass |
|---|---|---|
| K1 | Our content is not used to train or improve any model shared with other customers | A contract clause that also binds sub-processors |
| K2 | Processing and storage within the European Economic Area (context file, data policy) | Data-flow document naming locations for every sub-processor |
| K3 | Works in Dutch, German and Polish | At least 60% of drafts usable in each language in the proof of value |
| K4 | An agent approves every reply before it is sent | Observed in the proof of value |

### Weighted criteria

| # | Criterion | Weight | Anchor for 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| C1 | Draft quality on our emails | 30 | Under 50% usable | 50% usable | 60% usable | 70% usable and at most 5% with a wrong fact | 80% usable and at most 2% with a wrong fact |
| C2 | Routing accuracy on our 14 categories | 15 | Under 75% | 75% | 80% | 85% | 90% |
| C3 | Data handling and security | 15 | No answers | Statements only | Documents, with gaps | Documents complete for this product | Complete, with independent attestation covering this product |
| C4 | AI governance: versions, change notice, logs, incident notice | 10 | No answers | Statements only | Some documented | All documented | All documented and observed |
| C5 | Integration with our ticketing system, and exit | 10 | Neither | Custom build, no export | Interface only, export documented | Connector, export documented | Connector observed working, export documented |
| C6 | Total cost over three years at 9,400 emails a month | 10 | Over €500,000 | Up to €500,000 | Up to €450,000 | Up to €400,000 | Up to €350,000 (budget, Chief Financial Officer) |
| C7 | Vendor viability and support | 10 | No references | One vendor-chosen reference | References mixed, or one only | Two references positive | Two positive, one not chosen by the vendor, and accounts seen |
| | Total | 100 | | | | | |

Changes after the freeze: none.

## Questionnaire

Sent to all three vendors on 4 November 2026. 22 questions; the ones that decided scores are shown.

| # | Question | Feeds | Evidence requested |
|---|---|---|---|
| 3 | Which models does the product use and who provides each? | C4, K1 | Architecture document; sub-processor list |
| 4 | Can we stay on a model version, and what notice do we get of a change? | C4 | Policy document or contract clause |
| 7 | Trace one email from our agent to every system and company that receives it, with locations | K2, C3 | Data-flow document |
| 8 | Are inputs, outputs or logs used to train or improve any model, yours or a sub-processor's? | K1 | Contract clause |
| 11 | Which independent attestations cover this product? | C3 | Scope statement and current report |
| 14 | Which logs can we export, and for how long are they kept? | C4 | Shown in the test environment |
| 16 | Show the integration with our ticketing system | C5 | Working in the test environment |
| 17 | On leaving, what do we get back, in what format, and what do you delete? | C5 | Export documentation |
| 19 | A written quote for 9,400 emails a month and 27 users over 36 months | C6 | Signed quote |
| 21 | What role do you consider you hold under the EU AI Act, and have you assessed whether the system is high-risk? | Legal | Written assessment |

## Evidence log

Grades: E0 no answer, E1 vendor statement, E2 vendor document for this product, E3 independent and in scope or a referee's first-hand account, E4 observed in our test.

| Vendor | Question | Answer in brief | Document, page, date | Grade |
|---|---|---|---|---|
| A | 3 | Own routing model; drafting on a third-party model hosted in the EEA | Architecture overview v4, p. 3, October 2026 | E2 |
| A | 4 | Version pinned per customer; 90 days' notice of change | Model lifecycle policy, section 2, August 2026 | E2 |
| A | 8 | No training or improvement use; binds sub-processors | Draft data processing agreement, clause 6.2 | E2 |
| A | 11 | Independent security audit; scope names "Corvessa Assist including drafting" | Audit report, scope page, period to 30 September 2026 | E3 |
| A | 14 | Prompt, draft, edit and send logs exported as CSV | Seen on 24 November 2026 | E4 |
| A | 16 | Connector to our ticketing system | Seen on 17 November 2026 | E4 |
| B | 3 | Third-party model through one sub-processor in the EEA | Sub-processor list, November 2026 | E2 |
| B | 4 | "Models are updated continuously to the best available" | Email from account manager, 12 November 2026 | E1 |
| B | 8 | Standard terms allow "service improvement"; an addendum removing it was offered | Draft addendum, clause 2, 20 November 2026 | E2 |
| B | 11 | Security certificate; scope statement predates the drafting module and does not name it | Certificate and scope, issued March 2025 | E1 for this product |
| B | 16 | Interface only; integration by a partner | Partner statement of work, draft | E2 |
| B | 17 | Export of all content through the interface; deletion not addressed | Interface guide, section 9, 2026 | E2 |
| B | 19 | Quote received | Quote Q-2291, 18 November 2026 | E2 |
| C | 7 | Complete | Data-flow document, October 2026 | E2 |

## Reference calls

Calls made by the Head of Customer Service.

| Vendor | Referee's organisation type and use | Chosen by | Date, caller | What they said, by script question |
|---|---|---|---|---|
| A | Facilities company, about 6,000 emails a month, since 2025 | Vendor | 1 December 2026 | Production matched the test. First month: wrong categories for a new product line until retrained, fixed in a week. No unannounced model change. Cost as quoted. Would buy again |
| A | Equipment rental company, drafting in German only | Chief Commercial Officer's contact | 3 December 2026 | Support answers within a day. New features arrive slowly. Legal obtained a longer deletion commitment. Would buy again, would test Polish harder |
| B | Software reseller, about 2,000 emails a month, since mid-2026 | Vendor | 2 December 2026 | Drafts are good. One change in tone after an update, no notice. Cost above quote after volume grew. Would buy again |
| B | Second referee | Not available: vendor declined to name a second | | |

## Proof of value

| Field | Content |
|---|---|
| Question | Are drafts usable by our agents, in three languages, without wrong facts? |
| Data and clearance | 600 emails received July to September 2026, with the replies our agents sent. Cleared by the Data Protection Officer on 9 November 2026; customer contact names replaced before use |
| Test set | 200 per language, sampled at random within language by the Head of Data on 10 November 2026 and stored unchanged |
| Baseline | Routing: 81% at first touch, Q3 audit |
| Measures and thresholds, set on 2 November 2026 by the Head of Customer Service | Routing accuracy at least 85%. Drafts "usable as is" or "usable with edits" at least 70%. Drafts with a wrong fact at most 5% |
| Judging | Routing against categories agreed by two senior agents. Drafts rated by six agents, two per language, without seeing which vendor wrote them; disagreements settled by a lead |
| Conditions and versions tested | 16 to 27 November 2026. Each vendor had the same 40 example replies and two hours of our time for set-up. Versions: A 6.3, B "November 2026", C 2.8 |
| Exit | Each vendor confirmed deletion of the test data in writing by 4 December 2026 |

### Results

| Measure | Threshold | Baseline | Vendor A | Vendor B | Vendor C |
|---|---|---|---|---|---|
| Routing accuracy | 85% | 81% | 88% (528 of 600) | 91% (546 of 600) | 86% (516 of 600) |
| Drafts usable, all languages | 70% | n/a | 74% (444 of 600) | 81% (486 of 600) | 60% (360 of 600) |
| Usable, Dutch | 60% (K3) | n/a | 78% (156 of 200) | 84% (168 of 200) | 75% (150 of 200) |
| Usable, German | 60% (K3) | n/a | 76% (152 of 200) | 83% (166 of 200) | 74% (148 of 200) |
| Usable, Polish | 60% (K3) | n/a | 68% (136 of 200) | 76% (152 of 200) | 31% (62 of 200) |
| Drafts with a wrong fact | 5% | n/a | 4% (24 of 600) | 2% (12 of 600) | 7% (42 of 600) |

Failure review: for A, 15 of the 24 wrong facts were visit dates taken from the quoted earlier email instead of the latest one. For B, 9 of 12 were invented reference numbers. For C, most Polish failures were replies written partly in English.

## Scores

### Knock-outs

| # | Vendor A | Vendor B | Vendor C | Evidence |
|---|---|---|---|---|
| K1 | Pass | Pass only if the addendum is signed; see legal question 1 | Pass | Draft agreements |
| K2 | Pass | Pass | Pass | Data-flow documents |
| K3 | Pass | Pass | Fail: Polish 31% | Proof of value |
| K4 | Pass | Pass | Pass | Observed |

Vendor C fails K3 and is not scored.

### Weighted comparison

| # | Criterion | Weight | Vendor A score (grade) | Vendor B score (grade) | Basis |
|---|---|---|---|---|---|
| C1 | Draft quality | 30 | 3 (E4) | 4 (E4) | A 74% and 4%; B 81% and 2% |
| C2 | Routing accuracy | 15 | 3 (E4) | 4 (E4) | A 88%; B 91% |
| C3 | Data handling and security | 15 | 4 (E3) | 2 (E2) | A: attestation names the drafting product. B: documents present, attestation does not cover the module |
| C4 | AI governance | 10 | 3 (E2, logs E4) | 1 (E1) | A: version pinning and notice documented, not yet observed. B: a statement that models change continuously; a referee reported an unannounced change |
| C5 | Integration and exit | 10 | 4 (E4) | 2 (E2) | A: connector seen working. B: interface only, partner build; export documented |
| C6 | Three-year cost | 10 | 2 (E2) | 4 (E2) | A €412,000; B €318,000, from the quotes below |
| C7 | Viability and support | 10 | 3 (E3) | 2 (E3) | A: two positive references, one not vendor-chosen; accounts not seen. B: one reference only |
| | Weighted total, out of 4 | 100 | 3.15 | 3.00 | |

Cost from written quotes. A: €10,500 a month for 36 months (€378,000) plus €34,000 set-up. B: €0.62 per email at 9,400 a month (€5,828 a month, €209,808 over 36 months), a platform fee of €2,400 a month (€86,400) and €21,792 for the partner's integration. B's cost moves with volume: at 30% more email it is €380,942, which would score 3.

Zeros for lack of evidence: none. Scores held down by evidence: B on C3 (an attestation covering the drafting module would allow up to 4) and B on C4 (a documented change policy would allow up to 3).

### Sensitivity

C2 and C3 tie as second heaviest, so both are swung.

| Swing | Vendor A | Vendor B | Top-ranked |
|---|---|---|---|
| As frozen | 3.15 | 3.00 | A |
| C1 draft quality +10 | 3.13 | 3.14 | B |
| C1 draft quality -10 | 3.17 | 2.86 | A |
| C2 routing +10 | 3.13 | 3.12 | A |
| C2 routing -10 | 3.17 | 2.88 | A |
| C3 data and security +10 | 3.25 | 2.88 | A |
| C3 data and security -10 | 3.05 | 3.12 | B |

Result: the scores do not separate these vendors. B does the task better and costs less at today's volume. A is better evidenced on data handling, model change and exit, and its integration already works. The approver is weighing measured performance against the quality of the evidence, and two of B's low scores reflect missing documents, which B could still supply.

## Questions for legal review

| # | Question | Vendor's answer and document so far |
|---|---|---|
| 1 | Does B's addendum remove every use of our content for training or improvement, and does it bind the sub-processor? | Draft addendum, clause 2. The sub-processor's terms were not provided |
| 2 | What notice of a model change can we require, and may we leave if quality falls after one? | A: 90 days, model lifecycle policy. B: no commitment |
| 3 | Retention and deletion at exit: format, time, proof | A: export documentation, deletion within 30 days. B: export through the interface is documented; deletion not answered |
| 4 | Who bears a claim if a sent draft states a wrong price or term? | Neither vendor has answered |
| 5 | Liability limits, and what sits outside them | Standard terms from both, not reviewed |
| 6 | Incident notification: what and how fast | A: security incidents only. B: not answered |
| 7 | Renewal pricing limits | A: not stated. B: per-email price fixed for 36 months in the quote |
| 8 | How are duties under the EU AI Act allocated, and what must the vendor supply? | A: written statement that it is the provider and considers the system not high-risk, with a two-page assessment. B: "we comply with applicable law" |

Facts for classification, for legal to assess: the vendors state the intended purpose as customer service assistance for businesses. Tavero plans to use it for routing and drafting replies to business customers, with an agent approving every reply. No decision about an individual is taken by the system. Tavero does not plan to rename or modify the product. The users are 27 employees, whose edits and send times appear in the logs; works councils exist in the Netherlands and at two German sites. Instructions for use: received from A, not from B.

## Recommendation

Select with conditions. Negotiate with Vendor B first, because it performed best on the task the product is bought for, and sign only if all three conditions are met by 29 January 2027. If any is not met, select Vendor A, which passes every knock-out today.

| Condition | Owner | Date |
|---|---|---|
| Legal confirms that B's addendum meets K1, including the sub-processor | General Counsel | 15 January 2027 |
| B commits in the contract to version pinning and a notice period for model changes that the Chief Technology Officer accepts | Chief Technology Officer | 29 January 2027 |
| B supplies an independent attestation whose scope names the drafting module, or the Information Security Manager accepts a stated alternative | Information Security Manager | 29 January 2027 |

For either vendor before go-live: the Chief People Officer checks with the adviser whether the works councils must be informed or consulted about a tool that logs agents' activity.

## Sources and assumptions

- Vendor documents, quotes and emails as listed in the evidence log, received 4 to 27 November 2026.
- Proof-of-value data, sampling, ratings and results: Head of Data and Head of Customer Service. The agent received the result counts, not the emails.
- Reference calls: notes pasted by the Head of Customer Service.
- Volume of 9,400 emails a month, 27 users, the budget of €350,000 and all thresholds: set by the named roles. None is a benchmark.
- Observed directly by Tavero: logs, the approval step, A's connector, all proof-of-value results. Resting on the vendor's word: B's model change practice, B's security scope for the drafting module.
- Not provided: either vendor's accounts; B's sub-processor terms; a second referee for B.
- The EU AI Act is mentioned only to hand facts to legal. Nothing here classifies the system.

## Approval

Approver: Chief Commercial Officer, budget owner. Approving: the recommendation and the three conditions.
Approver: Information Security Manager. Approving: the scores on C3 and the third condition.
Approver: Data Protection Officer. Approving: the data used in the proof of value and the evidence on data handling.
To review: General Counsel. Reviewing: the eight questions and the classification.
