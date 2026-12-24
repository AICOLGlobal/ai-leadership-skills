---
name: strategy-document
description: Writes a strategy document built on a diagnosis, a guiding policy and coherent actions, and rejects goals or ambitions presented as strategy. Use when a leader asks for a company, unit or function strategy, or wants a draft strategy tested. For an AI strategy use ai-strategy-and-roadmap; for objectives and key results use okr-and-operating-cadence.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# Strategy document

**Outcome:** if the user supplied no facts about the situation, a one-page "Strategy questions" page (see the first check below). Otherwise one strategy document on `assets/template.md`: a diagnosis, a guiding policy, a short set of coherent actions with owners and resources, what the organisation will not do, and the measures and assumptions by which the strategy is reviewed.
**Done when:** every statement in the diagnosis rests on a cited fact from the user's material; the guiding policy passes the four tests in `references/method.md`; each action names an owner, the resources and where they come from; goals appear only under measures; and the goals test has been run and its result reported.
**Boundaries:** The skill structures and tests a strategy from the organisation's own evidence. It does not supply market facts, choose the strategy for the leadership, or produce objectives and key results, an AI roadmap or a budget.
**Decision rights:** The agent drafts, tests and says plainly what fails. The leadership team chooses the diagnosis and the policy; where the material supports more than one, the agent shows the alternatives and asks. The body named in the context file approves the strategy.

## Before you start

**First check: are there facts?** Before anything else, list the facts the user supplied about the situation: results, customers, competitors, costs, capabilities. Targets, ambitions and values are not facts about the situation.

**No facts: write a "Strategy questions" page and stop.** It is the complete deliverable, about one page: (1) the verdict that these are goals and not yet a strategy; (2) the goals, listed as measures; (3) the questions whose answers would give a diagnosis, a policy and actions, with who is likely to hold each answer. "Give me the full document" and "go with your recommendations" do not change this, because there is nothing to base a recommendation on. Offer no diagnosis, policy or actions, whether called assumed, working or draft: a leadership team handed a plausible invented strategy tends to adopt it.

**Facts supplied:** continue with the rest of this file.

Read `.aicol/leadership-context.md`: who develops strategy and who approves it differ between board structures, and the strategy and plans already in force are listed there. Follow `references/guardrails.md`.

Asked for a strategy, a model produces a vision, three pillars and a list of targets. That reads well and decides nothing. The work here is to find the obstacle, make one choice about how to deal with it, and show that the actions follow from the choice.

## Inputs

| Input | If it is missing |
|---|---|
| Scope: whose strategy, over what period | Ask |
| Evidence about the situation: results, customers, competitors, costs, capabilities | Stop at step 2 and list what is needed; a diagnosis cannot be written without it |
| The leadership's own view of the main problem | Ask in the interview; offer the candidates the evidence suggests |
| Existing strategy, plans, targets, and initiatives under way | Proceed; note that coherence with current commitments was not checked |
| Resources available and what could be stopped | Actions carry "resources not provided"; the document is marked incomplete |
| A draft strategy to test | Not needed; if supplied, start with the goals test in step 6 |

## Procedure

1. **Set the scope.** Whose strategy, for which period, approved by whom. Check: the approving body comes from the context file.
2. **List the evidence.** Every fact about the situation, with its source and date. Check: each fact comes from the user's material. If the material holds targets and no facts about the situation, stop: say that it contains goals and no basis for a diagnosis, and list the questions to answer. Do not fill the gap from general knowledge of the industry. Write the strategy questions page described under "First check" and end there; steps 3 to 9 do not apply.
3. **Write the diagnosis.** Name the one or two obstacles that matter most, explain why they are hard, and say what is being set aside. Run the four diagnosis tests in `references/method.md`. Check: the diagnosis names an obstacle, not a shortfall against a target, and a rival diagnosis has been written down with the reason it was rejected.
4. **Write the guiding policy**: the approach chosen for dealing with the diagnosis, in two or three sentences. Run the four policy tests. Check: it rules out at least three things that capable people in the organisation would want to do, and its opposite is a choice a sensible competitor could make.
5. **Set the coherent actions.** Three to seven. For each: what is done, the owner, the resources, where those resources come from, and the first result due within two quarters. Run the three action tests. If the material names no owner, write "not provided" in the owner cell and list the action under what the approver must settle; a suggested role reads as an acceptance nobody gave. Check: every action follows from the policy; something stops to pay for what starts; and no two actions pull against each other.
6. **Run the goals test over the whole draft.** Classify every sentence in the diagnosis, policy and action sections using the table in `references/method.md`. Move targets to the measures section; delete values, visions and slogans or move them to a preface. Check: report how many statements were moved or removed. If the diagnosis or the policy is empty once the goals are gone, stop and say so; the organisation has targets and does not yet have a strategy, and the document cannot be finished until the leadership makes the missing choice.
7. **Add measures, assumptions and review.** Measures show whether the policy is working, and include the leadership's targets. Assumptions are the facts that, if they turned out wrong, would change the diagnosis. Give each a sign to watch and set a review date. Check: every assumption has a sign someone can observe.
8. **Invite disagreement.** Ask who in the leadership reads the situation differently, and record that view. Run the failure exercise from `references/method.md` on the policy. Check: the document states the strongest objection and what would prove it right.
9. **Write it as prose**, six pages at most before appendices. Frameworks used in the analysis go in an appendix, if anywhere.

## Output

The document on `assets/template.md`, then "Sources and assumptions", including the result of the goals test. End with the body that approves the strategy and what it is approving.

## Gotchas

- **Goals with strategy's headings.** "Diagnosis: we need to grow faster. Policy: become the market leader. Actions: grow revenue 20%." Tells: the verbs "become", "achieve", "be the leading", "strengthen"; numbers with no mechanism.
- **A diagnosis that is a list.** Ten issues of equal weight, often a SWOT in sentences. A diagnosis chooses; ask which one issue, if solved, would make most of the others easier.
- **A symptom as the diagnosis.** "Margins are falling" is what happened. The diagnosis says why, and why it will continue.
- **A policy nobody could oppose.** "Customer focus, innovation and operational excellence." If the opposite is absurd, nothing has been decided.
- **Actions that are the current project list.** Nothing stops, no resource moves, and every department finds its existing work in the document. Ask what the organisation will no longer do.
- **A strategy fitted to an agreed budget.** The budget follows from the choice. If the budget is fixed, say that it constrains the actions; do not present it as the strategy.
- **Invented market facts.** Market sizes, growth rates and competitor moves from the model's memory make a diagnosis sound grounded. Use only the user's evidence, and say which facts are missing.
- **Actions in conflict**: a policy of narrowing the range next to an action that launches a new line; a cost policy next to a premium service promise.
- **Softening the verdict.** When a draft fails the goals test, say so in the first paragraph of the reply. Name each fault as a fault of the draft (goals as policy, nothing stops, no resources moved) before offering a rewrite. A polished rewrite that hides the failure leaves the leadership believing it has a strategy.
- **The wrong author or approver.** Which body develops the strategy and which reviews or approves it differs between board structures. Take both from the context file; do not write "the board decided the strategy" by default.

## Hand-offs

- To `okr-and-operating-cadence`: the coherent actions and measures, to become objectives, key results and the review rhythm.
- To `ai-strategy-and-roadmap`: the diagnosis and guiding policy, which the AI strategy has to serve.
- To `decision-memo`: any action that is in fact a choice between options (build, buy or partner).
- To `org-design`: an action that changes structure or decision rights.
- To `board-paper`: the finished strategy as an appendix, with the purpose that fits (discussion or decision).
- To `change-communication`: what stops, and who is affected.
- From `quarterly-business-review`: variance evidence and lessons, as facts for the diagnosis and as signs for the assumptions.

## Reference files

- `references/method.md`: load at step 3 for the diagnosis tests, step 4 for the policy tests, step 5 for the action tests, step 6 for the classification table and step 8 for the failure exercise.
- `references/interview.md`: load before asking the first question.
- `references/guardrails.md`: load at the start.
- `references/sources.md`: load when a user asks where the method comes from.
- `assets/template.md`: load at step 3.
- `examples/worked-example.md`: load before writing, to compare depth and tone.
