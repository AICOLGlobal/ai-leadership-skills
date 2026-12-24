---
name: decision-memo
description: Writes a decision memo for a build, buy or partner choice, or any choice between options, with criteria weighted before scoring, a reversibility test, cost of delay and a dissent section. Use when a leader must choose between options and record why, or asks for an options paper or recommendation memo. For a board audience use board-paper.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# Decision memo

**Outcome:** one decision memo on `assets/template.md`: the decision asked for, the options scored against criteria fixed beforehand, reversibility, cost of delay, dissent, the recommendation and a decision record with a review date.
**Done when:** the criteria and weights carry the date on which they were fixed and it precedes the scoring; every figure traces to the user's material; each option has a reversibility class; cost of delay is a number or "not quantified" with what is missing; the dissent section stands unrebutted; and the decider and review date are named. The short form (see Output) carries no weights or scores, so the first test does not apply to it.
**Boundaries:** The memo prepares a decision; it does not take it. It does not run a vendor due diligence (`ai-vendor-evaluation`), write the board's paper (`board-paper`) or give legal, tax or accounting advice.
**Decision rights:** The agent proposes criteria, weights, scores and a recommendation. The decider or sponsor confirms criteria and weights before scoring. The decider named in the context file takes the decision; the agent never records a decision as taken unless the user says it was.

## Before you start

Read `.aicol/leadership-context.md`, above all its decision rights and thresholds, and follow `references/guardrails.md`.

A memo persuades by its order of work. If the criteria are written after the favourite is known, they describe the favourite, and the scoring proves nothing. Most of this procedure exists to keep that order honest and visible.

## Inputs

| Input | If it is missing |
|---|---|
| The decision in the user's words, and why it arises now | Ask; this cannot be assumed |
| The options under consideration, including any already ruled out | Draft the option set in step 4 and confirm it |
| Cost, time and risk evidence for each option (quotes, estimates, plans) | Write "not provided" in the cell and name who could supply it; do not estimate |
| What the organisation is trying to achieve (strategy, the need behind the decision) | Ask what the decision must achieve; the criteria come from this |
| Views of people who disagree | Ask who disagrees and whether their view may be quoted by role |
| Output of `ai-use-case-prioritisation` or `ai-vendor-evaluation`, if this decision follows from one | Proceed without; note that no prior scoring was supplied |

## Procedure

1. **State the decision in one sentence**: a choice between named options, the decider's role and the date by which it is needed. Check: the sentence could be answered with the name of one option. If every option could be undone within a quarter at a cost the decider can approve alone, use the short form described under Output.
2. **Establish decision rights.** From the context file's thresholds, on the full commitment over its life: who decides, who must agree first, and whether a board must approve. Check: the decider is a role in the context file. If the commitment exceeds the decider's authority, say so now and plan the hand-off to `board-paper`.
3. **Fix the criteria and weights before any scoring.** Derive four to seven criteria from what the decision must achieve, never from the options' features. Separate must-haves (pass or fail) from weighted criteria. Weights sum to 100. Write what a score of 1, 3 and 5 means for each criterion. Ask the decider or sponsor to confirm, and record who confirmed and when. Check: this record exists before step 6 begins. If the user already has a preferred option, say plainly that the memo will test it, fix the criteria anyway, and record in the memo that a preference existed before the criteria were set.
4. **Set out the options.** At least three, described on the same dimensions, always including "do nothing or defer" with its real cost. Options that fail a must-have are listed with the reason and left unscored. Check: for each option, someone sensible in the organisation would argue for it; an option nobody would choose is padding.
5. **Gather the evidence on one basis.** The same time horizon for every option, cash cost including internal people at the rate finance supplies, time to first value, and the main risks. Check: every cell holds a sourced figure or "not provided", and all options share a horizon.
6. **Score, then test the result.** One line of evidence for each score. Compute weighted totals, then find the smallest change in a weight or a score that changes the ranking. Check: the arithmetic has been recomputed once, and the sensitivity is stated. If the two leading options are within 5% of the maximum total, write that the scoring does not separate them and let steps 7 and 8 decide.
7. **Test reversibility.** For each option, describe what undoing it after twelve months would take: money, time, and what cannot be recovered (contract terms, hires and departures, migrated data, shared intellectual property, promises to customers, public statements). Class each as reversible cheaply, reversible at a stated cost, or effectively irreversible, using `references/method.md`. Check: each class has a reason. The class sets the weight of the process: a cheaply reversible choice gets a two-page memo and a fast decision at the lowest level the thresholds allow; an irreversible one gets the full memo and step 9 in full.
8. **Put a number on delay.** What each month without a decision costs, in the organisation's own figures: margin deferred, the running cost of the present arrangement, quotes or options that lapse, work waiting on this decision. Name any date after which an option disappears. Check: a monthly figure with its source, or "not quantified" with the figure needed and who holds it.
9. **Collect the dissent.** Ask who disagrees and why. Write their case at full strength, attributed by role with their consent, and leave it unanswered in that section. If nobody dissents, construct the strongest case against the recommendation and label it "constructed; no dissent recorded". For an irreversible option, also run the failure exercise in `references/method.md`. Check: someone holding the dissenting view would accept the section as fair.
10. **Recommend.** The option, the conditions attached, the answer to the dissent, and what evidence would change the recommendation. Check: the recommendation is in the memo's first paragraph and within the decider's authority, or the route to the approving body is stated.
11. **Write the decision record.** Decision (left open until taken), decider, date, review date and review triggers. Set the review date before the point at which leaving becomes more expensive, such as a renewal notice date. Check: the triggers are observable events or measured values.

## Output

The memo on `assets/template.md`: two pages for a cheaply reversible decision, up to six plus appendices otherwise.

**Short form, for a cheaply reversible decision**, about 600 words including tables: the recommendation; the sentence "This decision is reversible cheaply, so this memo is short"; one line naming the must-haves and the two or three criteria, placed before the table; one comparison table on those criteria, in words and figures, without weights or scores; one paragraph each for what undoing it takes, the strongest case against, and what would change the answer; the decider and a review date, which the agent proposes as a calendar date and marks as proposed. List everything not provided once, at the end. Do not add the scoring tables, the sensitivity test or the decision record table.

Then "Sources and assumptions": where each figure came from, what was not provided, and every assumed answer from the interview. End with the person who must approve it and what they are approving.

## Gotchas

- **Criteria that describe the favourite.** "Native integration with our current platform" or "keeps the existing team" are one option's features written as criteria. Rewrite each as the outcome it serves, such as time to first customer or delivery risk.
- **Flat weights.** Six criteria at 15 to 20 each make no choice. If the decider will not rank them, the real criterion has not been named yet; ask what they would give up first.
- **One cost counted three times** as "cost", "budget fit" and "return". Each criterion measures one thing.
- **"Do nothing" costed at zero.** The present arrangement has a running cost and usually a cost of delay. Leaving the row empty makes every active option look expensive.
- **Options on different bases.** Licence fees over three years against a build cost for year one only; internal engineers treated as free. Use one horizon and one cost basis.
- **A narrow gap read as a verdict.** A difference of ten points on a 500-point scale is inside the noise of the scores. Say so.
- **"Partner" treated as the safe middle.** Shared intellectual property, exclusivity and revenue shares often make partnering the hardest option to undo. Test it like the others.
- **Dissent as a straw man**, stated weakly and answered in the next sentence. The answer belongs in the recommendation.
- **A review date with no trigger**, or one that falls after the contract's notice date.
- **Commitment sliced to fit a threshold.** Three one-year terms that will in practice be renewed are a three-year commitment. Use the full expected commitment and show the board route if it crosses the threshold.
- **A memo that scores people.** Where options differ by who would lead them, describe the capability needed, not the merits of named individuals.

## Hand-offs

- From `ai-use-case-prioritisation`: the chosen use case with its value and feasibility scores, risk tier and kill criteria. These frame the decision sentence and feed the criteria.
- From `ai-vendor-evaluation`: the scored vendor comparison, which supplies the evidence for a "buy" option.
- To `board-paper`, when a board must approve: the decision sentence, the options with reasons for rejection, the financial effect by year, the main risks, the dissent, the recommendation and the date of the executive body's resolution.
- To `strategy-document`: a decision that changes what the organisation will and will not do.
- To `ai-agent-rollout-plan`: a decision to deploy an AI agent, with its conditions and review triggers.
- To `change-communication`: a decision that affects people's roles, with the date it becomes final.
- To `ai-risk-register`: the risks accepted with the decision, each with its owner.

## Reference files

- `references/method.md`: load at step 3 for criteria and scales, at step 7 for the reversibility classes, at step 8 for cost of delay and at step 9 for the failure exercise.
- `references/interview.md`: load before asking the first question.
- `references/guardrails.md`: load at the start.
- `references/sources.md`: load when a user asks where a method comes from.
- `assets/template.md`: load at step 1.
- `examples/worked-example.md`: load before writing, to compare depth and tone.
