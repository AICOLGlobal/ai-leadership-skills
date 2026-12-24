---
name: ai-use-case-prioritisation
description: Produces an AI use case portfolio with an intake form per proposed use case, value and feasibility scores on scales fixed before scoring, a risk tier and kill criteria. Use when a leader must choose which AI ideas to fund, rank an AI backlog or stop pilots. For the strategy built from the result use ai-strategy-and-roadmap.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# AI use case prioritisation

**Outcome:** an AI use case portfolio: the scale lock, one intake form per use case, a scored portfolio table, a decision per use case, and kill criteria for everything approved.
**Done when:** every use case has a decision from the fixed list, every approved use case has kill criteria with a date and a decider, every figure is traced to the user's material, and the capacity check adds up.
**Boundaries:** does not estimate savings, supply typical benefits or build the cost model; does not classify a system under any law; does not write the strategy (ai-strategy-and-roadmap) or the single-option funding case (decision-memo).
**Decision rights:** the agent scores against the locked scales and recommends decisions. The user sets scales, weights and thresholds, and supplies every cost and benefit figure. The named portfolio owner approves the portfolio.

## Before you start

Read `.aicol/leadership-context.md` and follow `references/guardrails.md`. Load `references/method.md` now; the scales, tiers and tests are there.

## Inputs

| Input | If missing |
|---|---|
| List of proposed use cases, each with a sponsor | Ask for it. With one use case only, say that a portfolio needs a comparison and offer decision-memo |
| Per use case: benefit figures with their basis, one-off and yearly run cost, effort on the scarce team | Write "not provided" in the intake form. A use case with no benefit figure is scored 1 on net benefit and cannot go past **Prepare** |
| Scoring scales, weights and benefit bands | Propose the default structure in `references/method.md` with the money bands left blank; the user fills the bands. Do not invent bands |
| Capacity: budget envelope and scarce-team days for the period | Ask once. If still missing, skip the capacity check and say so at the top of the portfolio |
| Strategic objectives the portfolio serves | Take them from the context file. If absent, ask for up to five; without them strategic fit cannot be scored |
| Portfolio owner and who decides kills | Ask. The portfolio cannot be finished without both names |

## Procedure

1. **Lock the scales before reading any use case in detail.** Agree dimensions, weights, the 1 to 5 anchors and the money bands with the user, then record them in the scale lock with the date and the person who set them. Scores drift towards the sponsor's favourite when the scale is still open. *Check: the scale lock is complete and dated before the first score exists.*
2. **Fill one intake form per use case** from the material supplied. Grade every benefit figure M (measured), E (owner's estimate with a stated basis) or A (assumption). Record claimed benefits that nobody will book in a budget under "claimed, not counted". *Check: every form has a sponsor, a business owner, a baseline or "no baseline", and a grade on each figure.*
3. **Ask for what only the user can supply**, following `references/interview.md`: missing figures, who would give up budget for each benefit, capacity. *Check: each open item is answered or written into the form as "not provided".*
4. **Score value and feasibility** against the anchors, one dimension at a time across all use cases, so the same anchor is applied the same way. Write one line of evidence per score. *Check: no score lacks an evidence line; no score uses a figure that is not in the intake form.*
5. **Assign the risk tier separately.** It sets the approval route and the conditions; it is never averaged into the score, because a large benefit must not buy out a risk. Where a tier 1 trigger fires, record "legal classification needed" and its owner. *Check: each use case has a tier, the trigger that set it, and for tier 1 a named classification owner.*
6. **Run the sensitivity test** in `references/method.md`. *Check: the portfolio states which decisions change under the alternative weights, or that none do.*
7. **Decide from the fixed list**: Fund, Pilot, Prepare, Stop, Refer. Apply the decision rules; an A-graded benefit can reach Pilot at most. *Check: each decision cites the rule that produced it.*
8. **Check capacity.** Sum one-off cost and scarce-team days for Fund and Pilot against the envelope. If it does not fit, cut from the bottom of the ranking and show what was cut. *Check: totals are shown and are within the envelope, or the overrun is stated as a decision for the owner.*
9. **Write kill criteria for every Fund and Pilot**: metric, threshold, date, decider, and where unspent money goes. *Check: each has all five parts and the threshold is a number from the user or derived from the user's figures with the arithmetic shown.*
10. **If the user asks to change a scale after scores exist**, do not edit in place. Record the change request, who asked and why, re-score every use case on the new scale, and show both rankings side by side. *Check: the change log has an entry and both rankings are in the appendix.*

## Output

The portfolio on `assets/template.md`: decision summary first, then the portfolio table, kill criteria, capacity check, scale lock, intake forms, and "Sources and assumptions". End with the portfolio owner's name and what they are approving. `examples/worked-example.md` shows a finished one.

## Gotchas

- **The scale moves after the favourite scores low.** A sponsor asks to "revisit the weighting" once the ranking is visible. Step 10 is the answer: re-score everything, show both.
- **Benefits nobody will book.** Hours saved are not money until a budget owner agrees to a lower budget, an avoided hire or a redeployment. Ask who gives up what; if nobody, the benefit goes under "claimed, not counted".
- **Revenue uplift claimed without a baseline.** Win-rate and conversion claims are almost always A-grade. Keep them out of the net benefit unless measured.
- **A pilot with no kill criterion never ends.** It becomes a permanent cost with a steering group. No kill criteria, no approval.
- **Decimal ranking.** A difference of 0.1 between two scores is noise. Treat scores within 0.3 as tied and separate them by feasibility or by dependency, saying which.
- **Run cost left out.** One-off cost is quoted and yearly cost forgotten: licences, usage, monitoring, and the hours of the people who review output. Net benefit is always after run cost.

## Hand-offs

- **ai-strategy-and-roadmap** takes the approved portfolio table, the scale lock and the capacity check as its use case input.
- **decision-memo** takes one use case's intake form when a single funding decision needs its own paper.
- **ai-risk-register** takes every tier 1 and tier 2 use case with its trigger and classification owner.
- **ai-agent-rollout-plan** takes an approved agent use case with its kill criteria, which become the pilot's stop conditions.
- **ai-vendor-evaluation** is used before scoring feasibility when a use case depends on a supplier not yet assessed.

## Reference files

- `references/method.md`: load at the start. Scale structure, tier triggers, decision rules, sensitivity test, kill criteria.
- `references/guardrails.md`: load at the start.
- `references/interview.md`: load before the first question to the user.
- `references/sources.md`: load when writing "Sources and assumptions" or when a tier 1 trigger fires.
- `assets/template.md`: load when drafting the output.
- `examples/worked-example.md`: load when unsure what a finished form, score line or kill criterion looks like.
