# Method

Sources are listed in [sources.md](sources.md). Scales, grades, caps and tests not attributed to a source are AICOL's own working rules; an organisation may replace them in its context file.

## Requirements

**Knock-outs** are conditions a vendor must meet to be considered at all. Keep them few, and write each so that it can be tested: what evidence shows a pass. Typical subjects: where data is processed, whether customer data trains shared models, languages, a human approval step, an accepted security attestation.

**Weighted criteria**, six to ten, drawn from these families:

| Family | What it asks | Best evidence |
|---|---|---|
| Fit to the task | Does it do our task on our data to our threshold? | Proof of value |
| Data handling | What happens to inputs, outputs and logs; who can see them; where | Contract clause, data-flow document, sub-processor list |
| Security | Controls around the product | Independent attestation in scope and in date |
| AI governance | Model origin, version and change policy, evaluation, known limits, logging, oversight controls, incident handling | Vendor documents, observed in test |
| Integration and exit | How it connects; how we leave with our data | Observed in test, export documentation |
| Cost | Total over the term at our volumes | Written quotes |
| Vendor viability and support | Will they be there, and do they answer | References, accounts where available |
| Regulatory documentation | Can the vendor supply what we need to meet our own duties | Vendor's written statements and documents, for legal to assess |

**Anchors.** For each criterion write what earns 0, 1, 2, 3 and 4 before reading any answer. For measured criteria the anchors are thresholds from the user.

**Freeze.** Record knock-outs, weights (total 100), anchors, date, approver, and whether anyone had already seen a demo or a price. A later change is logged with its reason and every vendor is rescored.

## Evidence grades and caps

| Grade | What it is | Highest score it supports |
|---|---|---|
| E0 | No answer, or an answer that avoids the question | 0 |
| E1 | The vendor's statement, with nothing behind it | 1 |
| E2 | The vendor's own document specific to this product: policy, architecture, draft clause, test report | 3 |
| E3 | Independent and checkable: an attestation or certificate whose scope covers this product and whose dates are current, or a referee's first-hand account | 4 |
| E4 | Observed by the organisation in its own test | 4 |

An attestation that is expired, or whose scope does not name the product or service being bought, is E1. Record for each: issuer, scope statement, period, and the page read.

Two standards often come up. ISO/IEC 42001:2023 specifies requirements for an AI management system and applies to organisations that provide or use products or services using AI; a certificate tells you a management system was audited, within a stated scope, and nothing by itself about this product's performance. The NIST AI Risk Management Framework is voluntary and self-applied, with four functions (Govern, Map, Measure, Manage); a vendor that says it "follows" it has made a statement, so ask for the artefacts. Its Govern function includes having policies for AI risks from third parties and contingency processes for failures in third-party data or AI systems (GOVERN 6.1 and 6.2), which is a useful prompt for the organisation's own side of the relationship.

## Question bank

Each question is asked with "please attach or show". Drop what the use case does not need.

**Product and model**
- Which models does the product use, and who provides each? Which parts are your own?
- How are model versions identified? Can we stay on a version, and for how long? How much notice do we get of a change?
- What evaluation have you run for a task like ours, on what data, with what result? What are the known limits and failure modes?
- What does the product do when it is unsure or wrong? How would we know?

**Data**
- Trace one input from our user to every system and company that receives it. Where is each located?
- Are inputs, outputs or logs used to train or improve any model, yours or a sub-processor's? Under which contract clause? Is that the default or an option?
- Who at your company or a sub-processor can read our content, and when?
- How long is each kind of data kept, and how is deletion shown?
- List sub-processors. How are we told of a change, and can we object?

**Security**
- Which independent attestations cover this product? Attach the scope statement and the current report or certificate.
- How are tenants separated? How is access by your staff controlled and logged?
- Describe your last security incident that affected customers and how they were told.

**Oversight and logging**
- What controls let a person review, correct or stop an output before it takes effect?
- Which logs can we export, in what format, for how long?
- How do you notify customers of an AI-related incident or a material drop in quality?

**Integration and exit**
- Show the integration with our system working, or name who builds it and at what cost.
- On leaving: what do we get back, in what format, within what time, and what do you delete?

**Commercial**
- A written quote for our volumes and term, with every charge that can vary and what makes it vary.
- Price at renewal: what limits apply?

**Regulatory documentation** (answers go to legal, unassessed)
- What role do you consider you hold under the EU AI Act for this product, and what role do you consider we hold?
- What is the product's stated intended purpose? Attach the instructions for use if you issue them.
- Have you assessed whether the system is high-risk? Attach the written assessment.
- Which of your sub-suppliers provide general-purpose AI models, and what documentation do they give you?

## Reference-call script

The user makes the call. Twenty minutes.

1. What do you use it for, at what volume, and since when? Who chose you as a referee?
2. What did you test before buying, and did production match the test?
3. What went wrong in the first three months? How did the vendor respond, and how fast?
4. Has the model or behaviour changed without warning? What happened?
5. What does it cost you now compared with the quote?
6. What did your security, data-protection or legal team push back on, and what did the vendor concede?
7. If you were buying again, what would you do differently? Would you buy again?
8. Who else should we talk to, including someone who left?

Record answers as given. A referee's account is E3 for what they experienced first-hand and E1 for what they repeat from the vendor.

## Proof of value

| Field | Content |
|---|---|
| Question | The one thing the test must show, tied to the heaviest criterion |
| Data | The organisation's own, with the data-protection owner's clearance and its date |
| Test set | Fixed and stored before the first run; how it was sampled; size chosen by the user or their analyst |
| Baseline | The current process measured on the same set, or on a stated comparable sample |
| Measures and thresholds | Set by the user before the first run, with the date |
| Judging | Who rates outputs; blind to vendor where people judge; two raters where judgement varies |
| Conditions | Same data, time and support for every vendor; what a vendor may configure; the version tested |
| Failure review | Every failure put in a category, with the worst examples kept |
| Cost and effort observed | Set-up time, staff time, charges incurred |
| Exit | What happens to the data at each vendor after the test, with confirmation |

A threshold set after the results are seen is not a threshold. If none was set, report the results as descriptive and say so.

## Scoring

1. Knock-outs. Any fail removes the vendor from scoring; report why, with the evidence.
2. Score each criterion 0 to 4 against its anchor, not above the cap of its evidence grade. Show score, grade and reference.
3. Weighted total = sum of score x weight / 100.
4. List every zero that is a zero for lack of evidence, with what would change it.

## Sensitivity check

For each of the two heaviest criteria (and any criterion tied with the second), raise its weight by ten points and lower it by ten, scaling the other weights in proportion so that the total stays 100, and recompute. If the top-ranked vendor changes in any swing, the scores do not separate the vendors: say so, and name the differences in kind (for example task performance against evidence of data handling) for the approver to weigh. The ten points are a default; use the user's figure if they give one.

Where one vendor prices per seat and another per use, compute cost at the user's volume and at the volume range the user gives, and show whether the cost ranking changes.

## Questions for legal review

List each with the vendor's answer and document so far. No assessment.

- Use of our data: training, improvement, human review; does the commitment bind sub-processors?
- Sub-processors: list, change notice, right to object.
- Location and transfer of data.
- Retention, deletion and return at exit; format and time.
- Model change: notice, version pinning, right to test before a change, right to leave if quality falls.
- Performance commitments and remedies.
- Ownership of outputs; claims by third parties over outputs or training data, and who bears them.
- Liability limits, and what sits outside them.
- Incident notification: what, to whom, how fast.
- Audit and information rights.
- Renewal pricing and termination rights, including for regulatory change.
- Allocation of duties under AI regulation, and the vendor's duty to cooperate and supply documents.

Facts to give legal for classification, which is theirs to decide. They follow the structure of the EU AI Act (Regulation (EU) 2024/1689, consolidated text of 27 July 2026):

- The intended purpose as the vendor states it, and the use the organisation plans. The Act distinguishes a provider, who develops a system or has it developed and places it on the market or puts it into service under its own name, from a deployer, who uses it under its authority (Article 3(3) and (4)).
- Whether the planned use touches the high-risk classification in Article 6 and Annex III, and the vendor's own written assessment if it considers the system not high-risk (Article 6(4)).
- Whether the organisation plans to put its own name on the system, modify it substantially, or use it for a purpose other than the stated one. Article 25(1) lists these as circumstances in which a deployer or other third party is treated as a provider of a high-risk system.
- Whether instructions for use exist. For high-risk systems Article 13 requires providers to supply them to deployers, and Article 26 requires deployers to use the system in line with them, assign human oversight, monitor operation and keep logs under their control.
- Whether the system will be used at work on employees. Article 26(7) requires employer-deployers of high-risk systems to inform workers' representatives and affected workers beforehand.
- Whether the system interacts directly with people or generates content, which Article 50 addresses.
- Whether the product is built on another company's general-purpose AI model. Article 53(1)(b) requires providers of such models to make information and documentation available to providers of AI systems that integrate them.
- Which staff will operate it. Article 4 asks providers and deployers to take measures to support the AI literacy of staff dealing with AI systems.
- Dates. As amended by Regulation (EU) 2026/1744, Article 113 applies the high-risk requirements from 2 December 2027 for systems classified through Annex III and from 2 August 2028 for those classified through Annex I. These dates have already changed once; legal confirms the current position.

Outside the EU, ask legal which rules apply. The skill names none.
