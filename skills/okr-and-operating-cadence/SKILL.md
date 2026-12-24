---
name: okr-and-operating-cadence
description: Writes an OKR set scored against a key-result rubric, with the weekly, monthly and quarterly meetings that run it. Use when a leader asks to draft, check or fix OKRs or key results, or to design a meeting rhythm, operating cadence or management calendar. To review a finished quarter use quarterly-business-review.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# OKRs and operating cadence

**Outcome**: one document, "OKR set and operating cadence": objectives, key results scored against the rubric, and a weekly, monthly and quarterly meeting system in which each meeting has a decision, inputs, outputs and an owner.
**Done when**: every key result has a rubric verdict of Accept, or is listed as an exception with the approver's reason; every key result is read in a named meeting; every meeting names the decision it exists to make; the approver is named.
**Boundaries**: does not write the strategy (strategy-document) or review a finished quarter (quarterly-business-review). Does not tie key results to pay or to performance ratings, and does not score people: a key result's grade describes the result.
**Decision rights**: the agent may reword, score and reject key results and propose the meeting design. It asks for priorities, baselines, targets, owners and which objectives are committed. The leader accountable for the plan approves.

## Before you start

Read the organisation's context file (`.aicol/leadership-context.md`) and follow [the guardrails](references/guardrails.md). Take the planning period, the grading convention and any limit on the number of objectives from it.

## Inputs

| Input | If it is missing |
|---|---|
| Strategy or priorities for the period | Ask for the few results that must be true by period end. If there is no strategy to trace to, say so and offer strategy-document |
| Draft OKRs, if any | Draft from the strategy |
| Current value of each metric, with date and source | Write "baseline not provided" and ask. Never estimate one |
| The last two to four periods of the same metrics, and past OKR grades | Mark the calibration test "cannot tell: no history" |
| Owners, by role | Ask. A key result without one owner fails |
| The existing recurring meetings: name, length, attendees, frequency | Design the cadence fresh and say that collisions were not checked |
| Level (company, unit or team) and period | Ask |

## Procedure

Questions to the user follow [the interview rules](references/interview.md).

1. **Fix the conventions.** Record level, period, the grading scale, and what "committed" and "aspirational" mean here, from the context file or the user. Check: all four are written at the top of the document.
2. **Trace objectives to the strategy.** Each objective cites the strategy line it serves. Work that only keeps the business running goes on a short health-metrics list, where it is watched but takes none of the period's attention. Check: every objective has a source line, and the count is within the organisation's limit.
3. **Score every key result** with the six tests in [method.md](references/method.md), draft or supplied. Show the score table. Rewrite each failure, or ask the one question that would let you. Check: each key result has a verdict; no Accept has a zero on any test.
4. **Run the calibration test on targets.** Compare each target with the trend in the user's history and with the owner's stated confidence. A target the trend reaches unaided is described as "at or below trend", with the figures. Check: every target has a calibration line, or "cannot tell: no history".
5. **Test the set.** For each objective ask: if every key result is hit, is the objective achieved? Then: which key results depend on a team that has no matching commitment? Check: both answers are written under each objective.
6. **List the recurring decisions** before any meeting. Typical ones: what to change this week to keep a result on track; whether to move people, money or a target within the period; how to grade the period and what to commit next. Check: each decision has a decider by role.
7. **Give each decision a meeting**, using the meeting record in [method.md](references/method.md): decision, owner, attendees by role, inputs with producer and deadline, outputs with destination, length, and what is deliberately left out. A gathering with no decision becomes a written update. Check: the four meeting tests in method.md pass for each meeting.
8. **Wire results to meetings.** Each key result is read weekly with a value and a confidence, and the trigger that escalates it is set now by the owner. Targets change only in the monthly meeting, and the original is kept beside the new one. Check: every key result appears in the cadence table with a trigger.
9. **Reconcile with the existing calendar.** Say which current meetings are replaced, kept or ended, and compute person-hours before and after from the user's own figures. Check: no attendee is asked for more meeting time without the document saying so.
10. **Assemble** on [the template](assets/template.md). Check: Done-when holds line by line.

## Output

The document built on [the template](assets/template.md), then "Sources and assumptions": where each baseline came from, every assumed answer, and what was not supplied. It ends with the approver and what they approve.

## Gotchas

- A number does not make an outcome. "Publish 12 articles" and "run 5 workshops" are counts of activity. Ask whether the key result could be fully met while the objective stays where it is.
- "Launch X by 31 March" passes the measure test and fails the outcome test. Keep a milestone only with acceptance evidence that shows use, for example a stated share of real transactions through the new system for a stated number of weeks.
- "Increase by 20%" with no baseline cannot be graded. Do not back-fill a baseline from a typical value; the first key result may be to establish it by a date.
- A percentage needs its denominator. A win rate on three bids, or a satisfaction score on a falling response rate, moves without anything improving. Add a minimum count.
- Calibration is about targets, not people. Write "the last four quarters already reach this figure", never that a team is sandbagging.
- A set that is entirely aspirational gives other teams nothing to rely on. Dependencies need committed results.
- If the user asks to link grades to bonus or appraisal, or to rank people by OKR score, say that it invites low targets, note that the practice's own stewards keep the two apart, and leave the decision with the user and their HR lead. Deliver team-level OKRs and the cadence; leave out per-person key results, weights, score formulas and ranking tables, including blank ones.
- A weekly meeting that reads status aloud is the written update done slowly. Status arrives before the meeting; the meeting takes only the exceptions.
- A monthly meeting that repeats the weekly agenda with more people decides nothing new. Its questions are resources, scope and targets.
- Grading and setting in one sitting fails when grades arrive in the room. Grades are a pre-read.

## Hand-offs

- **strategy-document**: when objectives cannot be traced to a strategy. Pass the priorities gathered so far.
- **quarterly-business-review**: at period end. Pass the OKR set, the weekly values and the log of target changes.
- **decision-memo**: when the monthly meeting escalates a choice between options. Pass the decision, the decider and the deadline.
- **org-design**: when the dependency check shows that no role can own a result.
- **leadership-setup**: when the context file is missing or has no grading convention.

## Reference files

| File | Load it when |
|---|---|
| [method.md](references/method.md) | Scoring key results, testing targets, building meeting records |
| [sources.md](references/sources.md) | Citing where a convention comes from |
| [guardrails.md](references/guardrails.md) | Before any substantive work |
| [interview.md](references/interview.md) | Before asking the user anything |
| [template.md](assets/template.md) | Writing the document |
| [worked-example.md](examples/worked-example.md) | Checking the expected depth |
