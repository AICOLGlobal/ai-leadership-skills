# Method: AI strategy and roadmap

This method is AICOL's own. Where it uses the terms of the NIST AI Risk Management Framework for the oversight line of the operating model, `sources.md` gives the reference.

## 1. What goes on the page

| Block | Content | Limit |
|---|---|---|
| Ambition | One sentence, and two to four measures tied to business objectives | 70 words |
| Choices | Two to four focus areas; at least two exclusions with reasons | 110 words |
| Roadmap | Three to five phases, each with what is delivered, the capability it depends on, and the gate | A table |
| Operating model | Six one-line answers | 100 words |
| Budget | Total change and run for the period, the split by the five budget lines, benefits with grades | 60 words or a small table |
| Decisions requested | What the approver is asked to decide, by when | 60 words |

## 2. Ambition measures

A measure is acceptable in one of two forms.

- **Share of a business measure**: "AI contributes X of the Y the strategy targets for objective N by date." X and Y come from the user. If the user has no X, write "contribution target: not set" and list it under decisions requested.
- **Capability held**: a thing the organisation will be able to do, stated so that someone could check it. "Any AI system in customer-facing work runs under a rollout plan and has entries in the risk register" is checkable. "Mature AI governance" is not.

## 3. The five capability areas and their gap questions

Ask these when the starting point is not documented. Each answer needs evidence or is recorded as "stated by [name]".

| Area | Gap question |
|---|---|
| Data | For each focus area: does the data exist, who owns it, and what known defect would stop a use case? |
| Platform and security | Can an AI system be given its own identity, limited permissions and a log of what it did? Can its output be tested before and after release? |
| People | Who can build, who can evaluate output, who can review as part of their job, and how many days do they have? What must leaders and staff be able to do that they cannot do now? |
| Governance | Is there a list of AI systems in use, including features inside purchased software? Who approves a new one? Is there a risk register and an incident path? |
| Suppliers | Which suppliers do the focus areas depend on, and what happens if one changes terms or stops? |

A gap is written as: what is missing, which focus area it blocks, owner, and the roadmap item that closes it.

## 4. Sequencing rules

1. Capability before the use case that needs it. If a use case's data score in the prioritisation was 2 or lower, its build does not appear before the data fix.
2. Proven before scaled. A use case with an assumption-graded benefit appears first as a pilot with its kill criteria, and its scale-up sits after a gate.
3. One gate per phase. A gate has: date, evidence required, decider, what is released if passed, what happens if not.
4. Capacity is finite. The scarce team's days per phase must not exceed what the user gave.
5. Beyond the first year, show direction and gates, not dated use cases. A third-year delivery date for a named use case is false precision.

## 5. Operating model: six questions

| Question | Acceptable answer |
|---|---|
| Who decides what enters and leaves the portfolio? | One forum, its chair, its cadence |
| Who owns each benefit? | The business owner of the process, by role, who also owns the risk |
| Who builds and runs? | Central team, business units, suppliers, or a stated mix, with who decides which |
| How is money released? | By stage against gates, not once a year in full |
| How is risk overseen? | Who keeps the AI system inventory and risk register, how often it is reviewed, how the board sees it |
| How is the strategy reviewed? | Cadence, and what triggers an early review |

"Oversight" here covers what the NIST AI RMF groups under its GOVERN function: accountability, roles, policies and risk tolerance. The framework is voluntary and does not prescribe a tolerance level, so the organisation sets its own.

## 6. Budget structure

Five change lines, so that spending which outlasts a single use case is visible:

1. Use cases (from the prioritisation capacity check)
2. Data foundations
3. Platform and security
4. Skills and adoption
5. Governance and assurance

Plus a reserve if the user sets one, and yearly run cost at steady state for what goes live. Benefits appear beside the budget only with their evidence grade, and assumption-graded benefits are shown separately from the rest.

Every figure is the user's. Where a line has no figure, write "not provided" and count it as zero in the sum, saying so.

## 7. The pilot-list test

Run all six. Record pass or fail with one line of evidence each.

| # | Test | Fails when |
|---|---|---|
| 1 | Traceability | An ambition measure cannot be traced to a named objective in the organisation's strategy |
| 2 | Removal | Any single use case can be deleted and no other sentence in the document needs to change |
| 3 | Exclusion | The document names nothing the organisation will not do, or only things nobody proposed |
| 4 | Lasting capability | No budget line or roadmap item builds something more than one use case will use |
| 5 | Ownership of scale | No named role owns moving a use case from pilot to operation, and no gate governs it |
| 6 | Budget shape | The budget is the sum of use case costs and nothing else |

If any test fails and the user cannot supply the missing content, the document is not presented as a strategy. Retitle it "AI pilot portfolio and open strategy questions", state at the top which tests failed, and list under decisions requested what would have to be decided to pass each one. A leader is better served by an honest portfolio than by a strategy in name.
