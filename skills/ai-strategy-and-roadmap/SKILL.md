---
name: ai-strategy-and-roadmap
description: Writes a one-page AI strategy with an appendix covering ambition, choices, capability gaps, sequencing, operating model and budget. Use when a leader asks for an AI strategy, an AI roadmap or a multi-year AI plan. To rank the use cases first use ai-use-case-prioritisation; for the business strategy itself use strategy-document.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# AI strategy and roadmap

**Outcome:** an AI strategy on one page, with an appendix: starting point, capability gaps, roadmap with gates, operating model, budget, and the pilot-list test result.
**Done when:** the page fits on one side, every ambition measure traces to a named objective in the organisation's strategy, every roadmap item has an owner and a gate, the budget adds up from the user's figures, and the pilot-list test is recorded as passed or the document is labelled a pilot portfolio.
**Boundaries:** does not write the business strategy (strategy-document), score use cases (ai-use-case-prioritisation), choose suppliers (ai-vendor-evaluation) or state legal duties. It names no products, models or vendors unless the user's material does.
**Decision rights:** the agent drafts, tests and points out what is missing. The user makes the choices: ambition, what is excluded, the operating model, the budget. The executive sponsor approves; the board or owners approve where the organisation's rules say so.

## Before you start

Read `.aicol/leadership-context.md` and follow `references/guardrails.md`. Load `references/method.md`.

## Inputs

| Input | If missing |
|---|---|
| The organisation's strategy: objectives with measures and dates | Stop and ask. An AI strategy with no business strategy behind it has nothing to serve. If none exists, offer strategy-document and, if the user insists, continue with objectives the user states in the conversation, marked "stated by [name], not from an approved strategy" |
| Prioritised use cases with decisions, benefits and effort | Offer ai-use-case-prioritisation. If the user has only an unscored list, tell them in the reply that ai-use-case-prioritisation can score it, continue, list the use cases as "unscored", and do not put benefit figures against them |
| Current state: data, platforms, people, governance, suppliers | Ask the five gap questions in `references/method.md`. Write "not assessed" for any left unanswered; never describe a capability you have no evidence for |
| Budget envelope and period; team capacity | Ask. If not given, leave the budget table with "not provided" and say what decision that blocks |
| Who decides, who builds, who owns benefits today | Ask as part of the operating model round |
| Existing AI risk register or policy | Note as "none supplied" and hand off to ai-risk-register |

## Procedure

1. **Extract the objectives the AI strategy must serve** from the organisation's strategy, with their measures and dates, in the organisation's own words. *Check: at least one and at most five objectives are listed with a measure each.*
2. **Describe the starting point from evidence**: use cases live, in pilot and approved; the five capability areas; what has been tried and stopped. *Check: every statement cites a document or is marked "stated by [name]" or "not assessed".*
3. **Draft the ambition**: one sentence on what will be different by the end of the period, and two to four measures. Each measure is either a share of a business objective's measure or a capability the organisation will have. *Check: each measure names the objective it serves and has a baseline, a target and a date from the user.*
4. **Force the choices.** Put to the user, following `references/interview.md`: where AI effort will concentrate, and what the organisation will not do in this period. An exclusion must be something a reasonable executive might have wanted. *Check: two to four focus areas and at least two real exclusions, each with a reason.*
5. **Derive the capability gaps** from what the focus areas need against the starting point, across the five areas. Each gap gets an owner and the roadmap item that closes it. *Check: every gap is tied to at least one focus area; none is generic.*
6. **Sequence by dependency and gate.** Place capability work before the use cases that need it. Define a gate at the end of each phase: evidence required, who decides, what is released. *Check: no use case starts before a capability it depends on; every phase ends in a gate with a decider.*
7. **Set the operating model**: who decides the portfolio, who owns each benefit, who builds and runs, how money is released, how risk is overseen, how often the strategy is reviewed. *Check: each of the six has one named role and a cadence.*
8. **Build the budget** from the user's figures: change and run, by roadmap line, by year. Benefits are shown only where the prioritisation graded them, with the grade. *Check: lines sum to the totals; the total is within the envelope or the gap is stated as a decision.*
9. **Run the pilot-list test** in `references/method.md` and record each of the six results. If any fails and the user cannot supply what is missing, change the title to "AI pilot portfolio and open strategy questions", say why at the top, and list what would make it a strategy. This is the one hard gate. *Check: the test table is in the appendix with pass or fail on every line.*
10. **Compress to the page.** Ambition, choices, three to five roadmap phases, operating model in one line each, budget total, decisions requested. Everything else goes to the appendix. *Check: the page is under 450 words excluding tables.*

## Output

The strategy on `assets/template.md`: the page first, then the appendix, then "Sources and assumptions", ending with the approver and what they are approving. `examples/worked-example.md` shows a finished one.

## Gotchas

- **A list of pilots with a vision sentence on top.** The most common failure, and the reason for step 9. If deleting any one use case leaves the rest of the document unchanged, there is no strategy in it.
- **Ambition that serves no objective.** "Become an AI-first company" cannot be measured or funded. Tie each measure to an objective or cut it.
- **Exclusions nobody wanted anyway.** "We will not build our own foundation model" from a mid-sized firm is not a choice. Ask what was proposed and turned down.
- **The roadmap is a calendar.** Quarters filled with use case names and no dependencies. Ask of each item: what must be true before it starts, and who says it is?
- **Budget equals the sum of pilots.** Data, platform, skills and oversight are missing, so every pilot rebuilds them. Check the budget has lines that outlast any single use case.
- **Benefits upgraded on the way in.** An assumption-graded benefit from prioritisation appears in the strategy as a commitment. Carry the grade with the figure.
- **Operating model as a committee name.** "The AI council will govern" says nothing. Name who decides what, and how money is released.
- **Technology named as strategy.** Model, tool and vendor choices date within months and belong in supplier evaluation. Keep them out unless the user's material makes one a constraint.
- **Regulatory dates and duties written from memory.** They change. Record "confirm with legal" and the owner.

## Hand-offs

- **ai-use-case-prioritisation** supplies the portfolio table, scale lock and capacity check. Run it first where use cases are unscored.
- **strategy-document** is used first when the organisation has no stated objectives.
- **ai-risk-register** takes the governance gaps and every use case flagged for legal classification.
- **ai-agent-rollout-plan** takes each AI agent on the roadmap before its pilot starts.
- **ai-vendor-evaluation** takes each supplier dependency named in the gaps.
- **board-paper** takes the page and the decisions requested when the board must approve; **okr-and-operating-cadence** takes the ambition measures and gate dates; **change-communication** takes the choices that affect roles.

## Reference files

- `references/method.md`: load at the start. Gap questions, sequencing rules, operating model fields, budget structure, the pilot-list test.
- `references/guardrails.md`: load at the start.
- `references/interview.md`: load before the first question to the user.
- `references/sources.md`: load when writing "Sources and assumptions" or when the user asks what the governance terms refer to.
- `assets/template.md`: load when drafting.
- `examples/worked-example.md`: load when unsure how specific an ambition, exclusion or gate should be.
