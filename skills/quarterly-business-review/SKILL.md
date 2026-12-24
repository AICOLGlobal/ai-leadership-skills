---
name: quarterly-business-review
description: Writes an internal quarterly business review from actual-versus-plan data, with quantified variance explanations, what was learned and next-quarter commitments with owners. Use when a leader asks for a QBR, a quarterly review, or an explanation of results against plan or budget. To set objectives or the meeting rhythm use okr-and-operating-cadence.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# Quarterly business review

**Outcome:** one internal quarterly business review on `assets/template.md`: results against the original plan, each material variance broken into quantified drivers, the status of last quarter's commitments, what was learned, the effect on the full year, and next quarter's commitments with owners.
**Done when:** the figures tie to the source data; every material variance, favourable ones included, is explained by drivers with amounts that sum to it, with any remainder shown as unexplained; no explanation stands without a number unless labelled an unquantified hypothesis with an owner; and each commitment has one owner, a measure and a date.
**Boundaries:** An internal management review. It is not a customer account review, statutory or external financial reporting, a forecast model, or an appraisal of individuals. It explains variances; it does not restate the accounts.
**Decision rights:** The agent computes, decomposes and drafts, and proposes commitments. Managers supply the causes; the agent does not invent them. The finance lead confirms figures and the materiality threshold; owners confirm their commitments; the head of the unit approves the review.

## Before you start

Read `.aicol/leadership-context.md` for the financial year, the plan in force, the review calendar and thresholds for escalation. Follow `references/guardrails.md`.

A quarterly review earns its hour when it changes what happens next quarter. That depends on knowing how much of each variance each cause accounts for. A cause without an amount cannot be ranked, checked next quarter, or acted on in proportion.

## Inputs

| Input | If it is missing |
|---|---|
| Actuals for the quarter and year to date, by line | Stop; there is nothing to review |
| The original plan or budget for the same lines and periods | Do not write the review. Deliver one page: the actuals as supplied, what can and cannot be said from them, and the list of inputs needed, the plan first. A growth ambition ("about 10%") is not a plan, so show no variance against it, not even as a scenario or an illustration: the first number on the page is the one that gets quoted |
| Any reforecast | Proceed against the original plan; say no reforecast was supplied |
| Driver data: volumes, prices, headcount, rates | Decompose as far as the data allows; mark the rest "driver data not provided" |
| Managers' explanations | List each variance with "cause not provided" and a named person to supply it |
| Last quarter's review with its commitments | Say that prior commitments could not be checked; do not skip the section silently |
| Non-financial measures tracked against plan | Review the financial lines only and say so |

## Procedure

1. **Fix the baseline.** Compare with the original plan or budget for the year. Show any reforecast in a separate column. Check: the review states which plan version and date it uses. If asked to measure against the reforecast alone, show both and say why: a baseline that moves each quarter makes every quarter look on plan.
2. **Tie the data.** Recompute totals and subtotals; confirm they match the totals supplied; state the sign convention once (favourable and adverse, with costs above plan adverse). Check: every mismatch is listed with its size, and nothing is silently corrected.
3. **Set materiality.** Use the house threshold from the context file or the finance lead. If there is none, propose one in the interview (this skill's default: 5% of the line and at least 0.5% of planned revenue) and record it as an assumption. Check: the threshold appears in the review, and every line beyond it, favourable or adverse, goes to step 4.
4. **Decompose each material variance** into drivers using `references/method.md`: volume, price, mix, cost rate, efficiency, timing, one-off items, currency, and errors in the plan itself. For each driver give the amount, the evidence, whether it is lasting or timing, and whether management could influence it. Check: drivers plus an explicit "unexplained" line equal the variance exactly.
5. **Apply the number gate.** A manager's explanation with no amount is recorded as an "unquantified hypothesis", with the person who will quantify it and by when. It is never promoted to a cause by writing it more confidently. Check: no sentence explains a variance without an amount or that label.
6. **Test every timing claim.** "It slipped into next quarter" needs evidence (an order, a revised schedule) and the period in which it returns. Check: each timing item becomes a line to verify in the next review; an item that was "timing" last quarter and has not returned is reclassified as lasting.
7. **Report on last quarter's commitments** before writing new ones: met, missed or dropped, each with evidence. Check: every prior commitment has a status.
8. **Carry the variances into the year.** Lasting drivers continue; timing drivers reverse; one-offs stop. Show the arithmetic from plan to the resulting full-year view and label it as an implication of the variances, not a forecast, unless finance supplies one. Check: the full-year view reconciles to the plan and the listed drivers.
9. **Write what was learned.** Each lesson names the plan assumption or working practice that proved wrong and the change that follows. A lesson with no change attached is deleted. Describe causes in terms of decisions, assumptions and processes, not of named people.
10. **Draft next quarter's commitments.** Three to seven. Each has a result, one owner, a measure, a date and what it depends on. Check: owners have confirmed, or the line reads "proposed, owner not confirmed".
11. **List decisions and escalations.** What needs a decision, from whom under the context file's thresholds, and by when.
12. **Write the first page last**: the result in two sentences, the three largest drivers with amounts, the full-year effect, and the decisions needed.

## Output

The review on `assets/template.md`, then "Sources and assumptions": data files and their dates, the plan version, the threshold used, what was not provided, and unquantified hypotheses still open. End with who approves the review and what the owners are committing to.

## Gotchas

- **An explanation without a number.** "Revenue was below plan due to a softer market and project delays." How much is market, how much is delay? Until that is known the sentence is a hypothesis.
- **Drivers that do not add up.** Three causes are named, they total 70% of the variance, and the rest is not mentioned. Show the remainder as unexplained; it is often the most useful line in the review.
- **Favourable variances waved through.** Costs under plan because posts are unfilled or a project has not started usually mean later delivery. Explain them like any other.
- **Volume and price confused.** A revenue shortfall is put down to "volume" when units were on plan and prices were cut. Separate them using units and average prices, not the manager's summary.
- **Mix valued at price.** A shift between products changes profit by the difference in their margins, not their prices. Value mix at planned margin.
- **The plan blamed for everything.** Splitting a variance into a planning part (the plan was wrong) and an operational part (performance against a realistic plan) is legitimate and useful. It is also a known way to move poor performance out of view: the ACCA examiner's article listed in `references/sources.md` warns that the revised figure can be set to leave favourable operational variances. Require evidence that the plan assumption was wrong for reasons outside management's control.
- **Percentages on small bases, and points confused with per cent.** A margin moving from 38.0% to 36.2% has fallen 1.8 points, not 1.8%.
- **Signs on cost lines.** Actual cost above plan is adverse even though the difference is a positive number. State the convention and check each line.
- **Commitments that cannot be missed**: "improve pipeline quality", "focus on delivery", owned by "the sales team".
- **Lessons that restate the result.** "We learned that sales were lower than expected."
- **Causes pinned on a person.** The review explains what happened in the business. Judging individuals belongs to their manager, outside this document.

## Hand-offs

- To `okr-and-operating-cadence`: next quarter's commitments, and plan assumptions that need changing in objectives and key results; that skill owns the review meeting's place in the calendar.
- To `decision-memo`: any decision in step 11 that involves a choice between options.
- To `board-paper`: when the body named in the context file must be informed of a departure from plan; pass the summary page, the variance table and the full-year view.
- To `strategy-document`: lasting variances that contradict an assumption in the strategy.
- To `ai-use-case-prioritisation` and `ai-agent-rollout-plan`: measured results of AI initiatives against their business case, for kill criteria and scale gates.
- From `leadership-setup`: the plan in force, the calendar and escalation thresholds.

## Reference files

- `references/method.md`: load at step 4 for the driver decomposition and its formulas, at step 6 for timing, and at step 8 for the full-year view.
- `references/interview.md`: load before asking the first question.
- `references/guardrails.md`: load at the start.
- `references/sources.md`: load when a user asks where a method comes from.
- `assets/template.md`: load at step 2.
- `examples/worked-example.md`: load before writing, to compare depth and tone.
