# Method: AI risk register

The register structure and tests are AICOL's own. The mapping uses the NIST AI Risk Management Framework and its Generative AI Profile as published by NIST, and refers to ISO/IEC 42001 and the EU AI Act only as far as `sources.md` records.

## 1. Inventory questions

Ask all four. The last two find what most registers miss.

1. Which AI systems has the organisation built, bought or approved, and at what stage is each?
2. Which are planned for the next twelve months?
3. Which software already in use has AI features switched on (scoring, prediction, ranking, drafting, assistants), whether or not anyone bought it for that?
4. Which public or personal AI tools do staff use for work, with or without approval?

For each system record: name, purpose, stage (planned, pilot, live, vendor-embedded, staff use), business owner, supplier, users, data used, what it can do without a person approving, and whether its output is used in decisions about individuals, reaches customers, or sits in a regulated or safety-relevant process.

## 2. Scale and tolerance

Use the organisation's enterprise risk scale so that AI risks can be compared with its other risks. Record the likelihood anchors, the impact anchors and the tolerance threshold with their source.

If there is no scale, propose an interim 5 × 5: likelihood from 1 (not expected in the period) to 5 (expected several times in the period), impact from 1 to 5 with anchors the user fills in for money, customers, people, legal exposure and operations. Rating = likelihood × impact. The user sets the tolerance threshold. The NIST framework does not prescribe a risk tolerance, and neither does this skill.

## 3. Six entry tests

| # | Test | Passes when |
|---|---|---|
| 1 | Statement | Written as cause, event, consequence, and the event could be observed |
| 2 | Owner | One named person with authority over the process or budget; not a team |
| 3 | Rating | Inherent, current and target present; current reflects only controls with evidence of operation |
| 4 | Treatment | Reduce, avoid, transfer or accept; actions have an owner and a date; an acceptance has an acceptor with authority, a date and an expiry |
| 5 | Review | Review date set from the current rating and in the future |
| 6 | Mapping | One primary AI RMF function; legal classification status present where the system touches individuals, safety or a regulated process |

Statement pattern: "Because [cause], [event] could happen, leading to [consequence for the organisation or for people]."

## 4. Prompt list for identifying risks

Work through these for each system. They are prompts, not a taxonomy; drop any that does not apply.

**By AI RMF function** (the question each function raises):

| Function | What the function concerns (our paraphrase of NIST) | Ask |
|---|---|---|
| GOVERN | A culture of risk management; policies, roles and accountability | Is anyone accountable? Is there a policy and an approval route? Does anyone have authority to stop it? |
| MAP | Context and the identification of risks | Do we know who is affected, what the system is used for in practice, and what it was not designed for? |
| MEASURE | Assessing, analysing and tracking identified risks | Is output quality tested before release and monitored after? Would we notice if it got worse? |
| MANAGE | Prioritising and acting on risks; response and recovery | Is there a treatment, an incident path, a way to switch it off, a fallback? |

GOVERN is described by NIST as cross-cutting. Tag an entry Govern only when the gap is accountability, policy or authority, not as a default.

**For generative AI systems**, the twelve risk areas named in NIST AI 600-1 are a useful second pass. Titles as NIST gives them: CBRN Information or Capabilities; Confabulation; Dangerous, Violent, or Hateful Content; Data Privacy; Environmental Impacts; Harmful Bias or Homogenization; Human-AI Configuration; Information Integrity; Information Security; Intellectual Property; Obscene, Degrading, and/or Abusive Content; Value Chain and Component Integration. For most business systems four to six will apply. Record the title in the entry when one fits.

**Organisation-level prompts** that belong to no one system: no inventory owner; no approval route for new AI features; staff use of unapproved tools; reviewers not trained; dependence on one supplier across several systems; no classification owner.

## 5. Rating rules

- **Inherent**: with no controls.
- **Current**: with the controls that operate today. Evidence of operation is a log, a report, a test result or a named person who does the check, not a policy that says it should happen.
- **Target**: after the treatment actions are complete.
- For a system not yet live, rate as it would be at go-live with today's controls, and mark the stage. A pre-deployment entry at or above tolerance is a go-live condition, not a breach.
- A change in rating needs a reason in the entry.

## 6. Treatment

| Treatment | Means | Needs |
|---|---|---|
| Reduce | Add or strengthen controls | Actions, action owner, due date |
| Avoid | Stop or do not start the activity, or remove the feature | Decision by the business owner; date |
| Transfer | Move the financial consequence by contract or insurance | The contract or policy reference; note what stays with the organisation |
| Accept | Carry the risk as it is | Named acceptor with authority at that rating, date, reason, expiry no later than the next review |

## 7. Review cadence

Use the organisation's. Default if none: at or above tolerance, monthly until below; in the band below tolerance, quarterly; low, twice a year. Also review on an incident, a material change to the system or its supplier, or new legal advice.

## 8. Framework mapping

- **NIST AI RMF 1.0**: tag the primary function per entry (section 4). Subcategory identifiers may be added only by someone working from the published document.
- **ISO/IEC 42001:2023**: the publishers' public pages describe a standard that specifies requirements and gives guidance for establishing, implementing, maintaining and continually improving an AI management system. The text is sold, not public. The register keeps a column for the organisation's own clause and control references, filled only from its licensed copy. A register is one input to such a management system; having one is not conformity.
- **EU AI Act**: status log only. See section 9.

## 9. Legal classification log

For each system that touches individuals, safety or a regulated process, or that anyone suspects is in scope:

| Status | Meaning |
|---|---|
| Not assessed | Nobody has looked. Add a due date |
| Classification needed | The legal owner has been asked. Record owner and due date |
| Classified by legal | Record the result in the legal owner's words, the date and the document reference |

The register never states a category, an article or an application date on its own authority. If the user asks what the Act says, give the references in `sources.md` and refer the question to the legal owner. While classification is open on a live system that affects individuals, raise the question of suspending that use as a decision for the business owner.

## 10. Coverage check

Count entries by function, by owner and by system.

- A function with no entries: say so. No Measure entries usually means nothing is being measured.
- One owner with more than a third of entries: ownership has probably defaulted to them.
- A live system with no entries: either it was not examined or the reason is stated.

## 11. Board summary rules

One page. In this order:

1. **Position**: number of systems by stage; number of risks; number at or above tolerance, split live and pre-deployment.
2. **Movement** since the last review: new, closed, rating changes. On a first register say "first register".
3. **At or above tolerance**: each in one line with owner, treatment and date.
4. **Overdue actions**.
5. **Acceptances** in force, with acceptor and expiry.
6. **Legal classification**: systems with open status, owner, due date.
7. **Decisions requested**.

Use the register's numbers and words. Do not rank or grade the owners.
